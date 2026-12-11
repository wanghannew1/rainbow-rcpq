import java.sql.*;
/** user_source 行域抽取: java DbRange <NAME> <起> <止> */
public class DbRange {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv("ORA_PASS"));
        PreparedStatement p = c.prepareStatement(
            "SELECT line, text FROM user_source WHERE name=? AND type='PACKAGE BODY' AND line BETWEEN ? AND ? ORDER BY line");
        p.setString(1, a[0].toUpperCase());
        p.setInt(2, Integer.parseInt(a[1]));
        p.setInt(3, Integer.parseInt(a[2]));
        ResultSet r = p.executeQuery();
        while (r.next()) System.out.println("L" + r.getInt(1) + "| " + r.getString(2));
        c.close();
    }
}
