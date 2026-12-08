import java.sql.*;
import java.io.*;
public class Q3 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER","rcpq_test"), System.getenv("ORA_PASS"));
        PreparedStatement ps = c.prepareStatement(
            "SELECT text FROM user_source WHERE name=? AND type='PACKAGE BODY' AND line BETWEEN ? AND ? ORDER BY line");
        ps.setString(1, a[0]); ps.setInt(2, Integer.parseInt(a[1])); ps.setInt(3, Integer.parseInt(a[2]));
        ResultSet r = ps.executeQuery();
        PrintWriter out = new PrintWriter(new OutputStreamWriter(new FileOutputStream(a[3]), "UTF-8"));
        int i = Integer.parseInt(a[1]);
        while (r.next()) { out.println((i++) + "\t" + r.getString(1).replaceAll("\r","")); }
        out.close(); r.close(); ps.close(); c.close();
    }
}
