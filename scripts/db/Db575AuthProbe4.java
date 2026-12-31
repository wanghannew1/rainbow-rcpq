import java.sql.*;
import java.io.*;

/** 单575 第4轮: role→menu join 验证 + 逐角色叶菜单计数(对拍角色测试用户交付在册数) +
 *  逐角色叶菜单 title 清单。只读 SELECT。 */
public class Db575AuthProbe4 {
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
        out.println("== Db575AuthProbe4 @" + new Timestamp(System.currentTimeMillis()) + " ==");
        out.println("\n== A. join 可达性验证 ==");
        q(out, "SELECT count(*) joinable FROM up_org_resource_authority ra " +
            "WHERE ra.resource_type='menu' AND EXISTS (SELECT 1 FROM up_lemis_menu m WHERE 'lemis:'||m.name=ra.resource_id)");
        q(out, "SELECT count(*) menu_auth, count(DISTINCT role_id) roles FROM up_org_resource_authority WHERE resource_type='menu'");
        q(out, "SELECT resource_id, count(*) n FROM up_org_resource_authority WHERE resource_type='menu' " +
            "AND NOT EXISTS (SELECT 1 FROM up_lemis_menu m WHERE 'lemis:'||m.name=resource_id) GROUP BY resource_id ORDER BY count(*) DESC");
        out.println("\n== B. 逐角色叶菜单计数(location 非空=叶) ==");
        q(out, "SELECT r.role_name, count(*) leaves FROM up_org_resource_authority ra " +
            "JOIN up_org_businessrole br ON br.role_id=ra.role_id " +
            "JOIN up_lemis_menu m ON 'lemis:'||m.name=ra.resource_id AND m.location IS NOT NULL " +
            "WHERE ra.resource_type='menu' GROUP BY r.role_name ORDER BY leaves DESC");
        // 用 r.role_name 修正别名
        q(out, "SELECT br.role_name, count(*) leaves FROM up_org_resource_authority ra " +
            "JOIN up_org_businessrole br ON br.role_id=ra.role_id " +
            "JOIN up_lemis_menu m ON 'lemis:'||m.name=ra.resource_id AND m.location IS NOT NULL " +
            "WHERE ra.resource_type='menu' GROUP BY br.role_name ORDER BY leaves DESC");
        out.println("\n== C. adminRole 系计数 ==");
        q(out, "SELECT ra.role_id, count(*) leaves FROM up_org_resource_authority ra " +
            "JOIN up_lemis_menu m ON 'lemis:'||m.name=ra.resource_id AND m.location IS NOT NULL " +
            "WHERE ra.resource_type='menu' AND ra.role_id NOT IN (SELECT role_id FROM up_org_businessrole) " +
            "GROUP BY ra.role_id ORDER BY leaves DESC");
        out.println("\n== D. UP_LEMIS_MENU name 形态样例 ==");
        q(out, "SELECT name, title, location, orderid FROM up_lemis_menu WHERE location IS NOT NULL ORDER BY orderid");
        out.close();
    }
}
