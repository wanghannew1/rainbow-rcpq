import java.sql.*;
public class Q2 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER","rcpq_test"), System.getenv("ORA_PASS"));
        for (String n : a) {
            PreparedStatement ps = c.prepareStatement("SELECT object_type, status FROM user_objects WHERE object_name=?");
            ps.setString(1, n);
            ResultSet r = ps.executeQuery();
            while (r.next()) System.out.println(n+"\t"+r.getString(1)+"\t"+r.getString(2));
            r.close(); ps.close();
        }
        c.close();
    }
}
