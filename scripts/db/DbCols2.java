import java.sql.*;
public class DbCols2 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv("ORA_PASS"));
        PreparedStatement p = c.prepareStatement("SELECT column_name FROM user_tab_columns WHERE table_name='AA97' ORDER BY column_id");
        ResultSet r = p.executeQuery();
        StringBuilder sb = new StringBuilder();
        while (r.next()) sb.append(r.getString(1)).append(' ');
        System.out.println(sb.toString().trim());
        c.close();
    }
}
