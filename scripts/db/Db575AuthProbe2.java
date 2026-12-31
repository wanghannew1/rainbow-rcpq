import java.sql.*;
import java.io.*;

/** 单575 只读考据探针第2轮: UP_ORG_PAGEAUTHORITYLIST(role→URL 真映射)全量 +
 *  UP_ORG_USER_BUSIROLE 全量(不截断) + UP_LEMIS_MENU 余量/ROLES 非空计数 +
 *  UP_ORG_BUSIROLE_UNIT 全量。红线: 全程只读 SELECT。 */
public class Db575AuthProbe2 {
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
        out.println("== Db575AuthProbe2 @" + new Timestamp(System.currentTimeMillis()) + " ==");
        out.println("\n== A. UP_ORG_PAGEAUTHORITYLIST 全量 ==");
        q(out, "SELECT count(*) n FROM up_org_pageauthoritylist");
        q(out, "SELECT pageauthority_id, url, security_id, app_name, menu_name, input_type FROM up_org_pageauthoritylist ORDER BY menu_name, url");
        out.println("\n== B. UP_ORG_USER_BUSIROLE 全量(账+角色) ==");
        q(out, "SELECT count(*) n FROM up_org_user_busirole");
        q(out, "SELECT u.user_account, r.role_name FROM up_org_user_busirole b " +
            "JOIN up_org_user u ON u.user_id=b.user_id JOIN up_org_businessrole r ON r.role_id=b.role_id " +
            "ORDER BY u.user_account, r.role_name");
        out.println("\n== C. UP_LEMIS_MENU 补遗 ==");
        q(out, "SELECT count(*) n, count(roles) roles_notnull FROM up_lemis_menu");
        q(out, "SELECT title, menupath, orderid FROM up_lemis_menu WHERE orderid > 96 ORDER BY orderid");
        out.println("\n== D. UP_ORG_BUSIROLE_UNIT 全量 ==");
        q(out, "SELECT count(*) n FROM up_org_busirole_unit");
        q(out, "SELECT r.role_name, bu.unit_id FROM up_org_busirole_unit bu JOIN up_org_businessrole r ON r.role_id=bu.role_id ORDER BY 1");
        out.println("\n== E. admin 角色系(管理角色) ==");
        q(out, "SELECT column_name, data_type FROM all_tab_columns WHERE owner='CCRCPQU33TEST' AND table_name='UP_ORG_ADMINROLE' ORDER BY column_id");
        q(out, "SELECT count(*) n FROM up_org_adminrole");
        q(out, "SELECT column_name, data_type FROM all_tab_columns WHERE owner='CCRCPQU33TEST' AND table_name='UP_ORG_USER_ADMINROLE' ORDER BY column_id");
        q(out, "SELECT count(*) n FROM up_org_user_adminrole");
        out.close();
    }
}
