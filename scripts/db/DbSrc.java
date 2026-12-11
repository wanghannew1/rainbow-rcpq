import java.sql.*;
/** user_source 行抽取: java DbSrc <NAME> <grep子串> [上下文行数] */
public class DbSrc {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv("ORA_PASS"));
        PreparedStatement p = c.prepareStatement(
            "SELECT line, text FROM user_source WHERE name=? AND type='PACKAGE BODY' AND UPPER(text) LIKE ? ORDER BY line");
        p.setString(1, a[0].toUpperCase());
        p.setString(2, "%" + a[1].toUpperCase() + "%");
        ResultSet r = p.executeQuery();
        int n = 0;
        while (r.next() && n < 30)
            System.out.println("L" + r.getInt(1) + "| " + r.getString(2).trim());
        c.close();
    }
}
