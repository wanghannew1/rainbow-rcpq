import java.sql.*;
import java.io.*;

/** 单575 只读考据探针: 口令形态(UP_ORG_USER.PASSWORD) + 角色面(UP_ORG_BUSIROLE 系) +
 *  UP_LEMIS_MENU 计数 + rcpq_test 同义词可见性。
 *  红线: 全程只读 SELECT, 零 DDL/零 DML。
 *  用法: cd scripts/db && /usr/lib/jvm/java-8-openjdk-amd64/bin/javac -encoding UTF-8 Db575AuthProbe.java &&
 *        /usr/lib/jvm/java-8-openjdk-amd64/bin/java -cp .:/home/ubuntu/github/rainbowpq/src/main/webapp/WEB-INF/lib/ojdbc14.jar Db575AuthProbe */
public class Db575AuthProbe {
    static Connection c;

    static void q(PrintWriter out, String sql) throws SQLException {
        out.println("SQL> " + sql.replaceAll("\\s+", " "));
        try (ResultSet r = c.createStatement().executeQuery(sql)) {
            ResultSetMetaData m = r.getMetaData();
            StringBuilder h = new StringBuilder();
            for (int i = 1; i <= m.getColumnCount(); i++) h.append(m.getColumnName(i)).append("\t");
            out.println(h);
            int n = 0;
            while (r.next()) {
                StringBuilder b = new StringBuilder();
                for (int i = 1; i <= m.getColumnCount(); i++)
                    b.append(r.getString(i) == null ? "NULL" : r.getString(i)).append("\t");
                out.println(b); n++;
                if (n >= 100) { out.println("...(truncated 100)"); break; }
            }
            out.println("-- rows=" + n);
        } catch (SQLException e) { out.println("!! SQLERR: " + e.getMessage()); }
    }

    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        c = DriverManager.getConnection(
            "jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_TEST_USER", "rcpq_test"),
            System.getenv("ORA_TEST_PW") != null ? System.getenv("ORA_TEST_PW") : "rcpq_test_2026");
        PrintWriter out = new PrintWriter(new OutputStreamWriter(System.out, "UTF-8"), true);
        out.println("== Db575AuthProbe 只读考据 @" + new Timestamp(System.currentTimeMillis()) + " ==");
        // 1. UP_% 表可见性(直表+同义词)
        out.println("\n== 1. UP_% visibility ==");
        q(out, "SELECT table_name FROM user_tables WHERE table_name LIKE 'UP_%' ORDER BY 1");
        q(out, "SELECT synonym_name, table_owner, table_name FROM user_synonyms WHERE synonym_name LIKE 'UP_%' ORDER BY 1");
        // 2. UP_ORG_USER 结构(克隆表列走 all_tab_columns, owner=CCRCPQU33TEST)
        out.println("\n== 2. UP_ORG_USER columns ==");
        q(out, "SELECT column_name, data_type, data_length FROM all_tab_columns WHERE owner='CCRCPQU33TEST' AND table_name='UP_ORG_USER' ORDER BY column_id");
        // 3. 口令形态: 长度分布/字符类/掩码样例(前4+后4, 中段不出=凭据纪律)
        out.println("\n== 3. password form (masked) ==");
        q(out, "SELECT length(user_password) len, count(*) n FROM up_org_user GROUP BY length(user_password) ORDER BY length(user_password)");
        q(out, "SELECT CASE WHEN regexp_like(user_password,'^[0-9a-fA-F]+$') THEN 'hex' " +
            "WHEN regexp_like(user_password,'^[0-9a-zA-Z+/=]+$') THEN 'base64ish' ELSE 'other' END cls, " +
            "count(*) n FROM up_org_user GROUP BY CASE WHEN regexp_like(user_password,'^[0-9a-fA-F]+$') THEN 'hex' " +
            "WHEN regexp_like(user_password,'^[0-9a-zA-Z+/=]+$') THEN 'base64ish' ELSE 'other' END ORDER BY 1");
        q(out, "SELECT count(DISTINCT user_password) distinct_pw, count(*) total FROM up_org_user");
        q(out, "SELECT user_account, user_fullname, length(user_password) pwlen, substr(user_password,1,4) || '...' || substr(user_password,-4) pw_masked, " +
            "user_account_enabled en, user_account_locked lk FROM up_org_user ORDER BY user_account");
        // 4b. 用户-角色绑定全量(账→角色名) — role→menu 真值链第三证
        out.println("\n== 4b. UP_ORG_USER_BUSIROLE joined ==");
        q(out, "SELECT u.user_account, r.role_name FROM up_org_user_busirole b " +
            "JOIN up_org_user u ON u.user_id=b.user_id JOIN up_org_businessrole r ON r.role_id=b.role_id " +
            "ORDER BY u.user_account, r.role_name");
        // 5b. UP_LEMIS_MENU 全量(title/menupath/roles/chief/orderid) — role→menu 真值链
        out.println("\n== 5b. UP_LEMIS_MENU rows ==");
        q(out, "SELECT title, menupath, roles, chief, orderid, location FROM up_lemis_menu ORDER BY orderid");
        // 5c. UP_LOGIN_USERLIST/ACCOUNTLIST 结构(登录侧表发现)
        out.println("\n== 5c. login-side tables ==");
        q(out, "SELECT column_name, data_type FROM all_tab_columns WHERE owner='CCRCPQU33TEST' AND table_name='UP_LOGIN_USERLIST' ORDER BY column_id");
        q(out, "SELECT count(*) n FROM up_login_userlist");
        q(out, "SELECT column_name, data_type FROM all_tab_columns WHERE owner='CCRCPQU33TEST' AND table_name='UP_LOGIN_ACCOUNTLIST' ORDER BY column_id");
        q(out, "SELECT count(*) n FROM up_login_accountlist");
        // 4. 角色面: UP_ORG_BUSIROLE 结构全量 + 用户-角色绑定
        out.println("\n== 4. UP_ORG_BUSIROLE + bindings ==");
        q(out, "SELECT column_name, data_type FROM all_tab_columns WHERE owner='CCRCPQU33TEST' AND table_name='UP_ORG_BUSINESSROLE' ORDER BY column_id");
        q(out, "SELECT * FROM up_org_businessrole ORDER BY 1");
        q(out, "SELECT column_name, data_type FROM all_tab_columns WHERE owner='CCRCPQU33TEST' AND table_name='UP_ORG_USER_BUSIROLE' ORDER BY column_id");
        q(out, "SELECT column_name, data_type FROM all_tab_columns WHERE owner='CCRCPQU33TEST' AND table_name='UP_ORG_BUSIROLE_UNIT' ORDER BY column_id");
        q(out, "SELECT column_name, data_type FROM all_tab_columns WHERE owner='CCRCPQU33TEST' AND table_name='UP_ORG_PAGEAUTHORITYLIST' ORDER BY column_id");
        // 5. UP_LEMIS_MENU
        out.println("\n== 5. UP_LEMIS_MENU ==");
        q(out, "SELECT count(*) n FROM up_lemis_menu");
        q(out, "SELECT column_name, data_type FROM all_tab_columns WHERE owner='CCRCPQU33TEST' AND table_name='UP_LEMIS_MENU' ORDER BY column_id");
        out.close();
    }
}
