import java.sql.*;
/** 单479 考据: .60 旧库 aa95 全表实拍(只读). */
public class DbAa95Probe {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection(
            "jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"),
            System.getenv("ORA_PASS"));
        ResultSet r = c.createStatement().executeQuery(
            "SELECT aaa100, aaa951, aaa952, aaa953 FROM aa95 ORDER BY aaa100");
        int n = 0;
        while (r.next()) {
            System.out.println(r.getString(1) + "\t" + r.getString(2) + "\t" + r.getString(3) + "\t" + r.getString(4));
            n++;
        }
        System.out.println("rows=" + n);
        ResultSet r2 = c.createStatement().executeQuery(
            "SELECT count(*) FROM aa95 WHERE aaa952='1'");
        r2.next();
        System.out.println("aaa952_1_count=" + r2.getString(1));
        ResultSet r3 = c.createStatement().executeQuery(
            "SELECT object_type, status, last_ddl_time FROM user_objects WHERE object_name='AA95'");
        while (r3.next())
            System.out.println("AA95\t" + r3.getString(1) + "\t" + r3.getString(2) + "\t" + r3.getString(3));
    }
}
