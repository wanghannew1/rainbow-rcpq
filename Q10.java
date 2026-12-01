import java.sql.*;
public class Q10 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER","rcpq_test"), System.getenv("ORA_PASS"));
        ResultSet r = c.createStatement().executeQuery(
            "SELECT table_name, trigger_name, triggering_event, status FROM user_triggers WHERE table_name IN ('TC06','TC90','TC08','TC9W') ORDER BY table_name");
        while (r.next()) System.out.println(r.getString(1) + " " + r.getString(2) + " " + r.getString(3) + " " + r.getString(4));
        c.close();
    }
}
