import java.sql.*;
import java.io.*;
public class Q6 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER","rcpq_test"), System.getenv("ORA_PASS"));
        PreparedStatement ps = c.prepareStatement(
            "SELECT line, text FROM user_source WHERE name=? AND type='PACKAGE BODY' AND line BETWEEN ? AND ? ORDER BY line");
        ps.setString(1, a[0]); ps.setInt(2, Integer.parseInt(a[1])); ps.setInt(3, Integer.parseInt(a[2]));
        ResultSet r = ps.executeQuery();
        PrintWriter out = new PrintWriter(new OutputStreamWriter(new FileOutputStream(a[3]), "UTF-8"));
        java.util.Map<Integer,StringBuilder> d = new java.util.TreeMap<>();
        while (r.next()) { int ln = (int) r.getLong(1); d.computeIfAbsent(ln, k -> new StringBuilder()).append(r.getString(2)); }
        for (java.util.Map.Entry<Integer,StringBuilder> e : d.entrySet()) out.println(e.getKey() + "\t" + e.getValue().toString().replaceAll("\r",""));
        out.close(); r.close(); ps.close(); c.close();
    }
}
