import java.sql.*;
import java.io.*;

/** 单575 第3轮: role→menu 真链发现(UP_ORG_RESOURCE_AUTHORITY/UP_RES_PAGE/UP_RIA_MENU/
 *  UP_ORG_ROLE_UNIT/UP_ORG_ROLE_ROLE)。只读 SELECT。 */
public class Db575AuthProbe3 {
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
        out.println("== Db575AuthProbe3 @" + new Timestamp(System.currentTimeMillis()) + " ==");
        for (String t : new String[]{"UP_ORG_RESOURCE_AUTHORITY","UP_RES_PAGE","UP_RIA_MENU","UP_ORG_ROLE_UNIT","UP_ORG_ROLE_ROLE"}) {
            out.println("\n== " + t + " ==");
            q(out, "SELECT column_name, data_type FROM all_tab_columns WHERE owner='CCRCPQU33TEST' AND table_name='" + t + "' ORDER BY column_id");
            q(out, "SELECT count(*) n FROM " + t.toLowerCase());
        }
        out.println("\n== UP_ORG_RESOURCE_AUTHORITY 全量 ==");
        q(out, "SELECT * FROM up_org_resource_authority");
        out.println("\n== UP_RES_PAGE 样例 40 ==");
        q(out, "SELECT * FROM up_res_page");
        out.close();
    }
}
