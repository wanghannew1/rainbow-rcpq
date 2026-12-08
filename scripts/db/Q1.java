import java.sql.*;
public class Q1 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER","ccrcpq"), System.getenv("ORA_PASS"));
        PreparedStatement ps = c.prepareStatement(
            "SELECT name, type, line, position, text FROM user_errors WHERE name IN (?,?,?) ORDER BY name, line, position");
        for (int i=1;i<=3;i++) ps.setString(i, a[i-1]);
        ResultSet r = ps.executeQuery();
        while (r.next()) System.out.println(r.getString(1)+" "+r.getString(2)+" L"+r.getInt(3)+":"+r.getInt(4)+" "+r.getString(5).trim());
    }
}
