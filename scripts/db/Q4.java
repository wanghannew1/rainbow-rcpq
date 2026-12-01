import java.sql.*;
public class Q4 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER","rcpq_test"), System.getenv("ORA_PASS"));
        PreparedStatement ps = c.prepareStatement(
            "SELECT column_name, data_type FROM user_tab_columns WHERE table_name=? ORDER BY column_id");
        ps.setString(1, a[0]);
        ResultSet r = ps.executeQuery();
        StringBuilder sb = new StringBuilder();
        while (r.next()) sb.append(r.getString(1).toLowerCase()).append(':').append(r.getString(2)).append(' ');
        System.out.println(a[0] + ": " + sb);
        r.close(); ps.close(); c.close();
    }
}
