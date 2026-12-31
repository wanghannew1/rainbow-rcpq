import java.sql.*;
import java.io.*;

/** 单575 第5轮: role→menu title 全量清单(真值表底稿) + UP_ORG_ROLE_ROLE/UNIT 全量 +
 *  UP_LEMIS_MENU 余量(orderid>96)。只读 SELECT。 */
public class Db575AuthProbe5 {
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
        out.println("== Db575AuthProbe5 @" + new Timestamp(System.currentTimeMillis()) + " ==");
        out.println("\n== A. role→叶菜单 title 全量 ==");
        q(out, "SELECT br.role_name, m.title, m.menupath, m.location, m.orderid " +
            "FROM up_org_resource_authority ra JOIN up_org_businessrole br ON br.role_id=ra.role_id " +
            "JOIN up_lemis_menu m ON 'lemis:'||m.name=ra.resource_id AND m.location IS NOT NULL " +
            "WHERE ra.resource_type='menu' ORDER BY br.role_name, m.orderid");
        out.println("\n== B. UP_LEMIS_MENU orderid>96 余量 ==");
        q(out, "SELECT title, menupath, location, orderid FROM up_lemis_menu WHERE orderid>96 ORDER BY orderid");
        out.println("\n== C. UP_ORG_ROLE_ROLE(管理角色授予) + ROLE_UNIT ==");
        q(out, "SELECT r.role_name, br.role_name busi FROM up_org_role_role rr " +
            "JOIN up_org_adminrole r ON r.role_id=rr.admin_role_id " +
            "JOIN up_org_businessrole br ON br.role_id=rr.business_role_id");
        q(out, "SELECT br.role_name, bu.unit_id FROM up_org_role_unit bu JOIN up_org_businessrole br ON br.role_id=bu.role_id ORDER BY 1");
        out.println("\n== D. 基础版/孤儿角色的叶清单核对 ==");
        q(out, "SELECT ra.role_id, count(*) n FROM up_org_resource_authority ra WHERE ra.resource_type='menu' " +
            "AND ra.role_id NOT IN (SELECT role_id FROM up_org_businessrole) GROUP BY ra.role_id");
        out.close();
    }
}
