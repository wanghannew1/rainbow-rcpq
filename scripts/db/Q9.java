import java.sql.*;
public class Q9 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER","rcpq_test"), System.getenv("ORA_PASS"));
        for (String q : new String[]{
            "SELECT MAX(atb9a0) FROM tb9a", "SELECT MAX(atb980) FROM tb98",
            "SELECT MAX(atb960) FROM tb96", "SELECT MAX(atb970) FROM tb97"}) {
            ResultSet r = c.createStatement().executeQuery(q);
            r.next(); System.out.println(q + " -> " + r.getString(1));
        }
        c.close();
    }
}
