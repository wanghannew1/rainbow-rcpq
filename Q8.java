import java.sql.*;
public class Q8 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER","rcpq_test"), System.getenv("ORA_PASS"));
        ResultSet r = c.createStatement().executeQuery(
            "SELECT 'tc90' t, COUNT(1) FROM tc90 WHERE atc900 BETWEEN 20991301 AND 20991320 " +
            "UNION ALL SELECT 'tc08', COUNT(1) FROM tc08 WHERE atc900 BETWEEN 20991301 AND 20991320 " +
            "UNION ALL SELECT 'tc9w', COUNT(1) FROM tc9w WHERE aaa030=999063");
        while (r.next()) System.out.println(r.getString(1) + "=" + r.getString(2));
        ResultSet r2 = c.createStatement().executeQuery(
            "SELECT atc900, atc905, aaa301 FROM tc90 WHERE atc900 BETWEEN 20991301 AND 20991320 AND ROWNUM<=8");
        while (r2.next()) System.out.println("tc90 " + r2.getString(1) + " atc905=" + r2.getString(2) + " aaa301=" + r2.getString(3));
        c.close();
    }
}
