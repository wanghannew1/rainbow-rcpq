import java.sql.*;
import java.io.*;
public class ViewZz60 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection(
            "jdbc:oracle:thin:@172.16.0.60:1521:orcl", "ccrcpq", "ccrc");
        PrintStream out = new PrintStream(System.out, true, "UTF-8");
        ResultSet r = c.createStatement().executeQuery(
            "SELECT text FROM user_views WHERE view_name='V_TC90_ZZ'");
        r.next(); out.println(r.getString(1));
        c.close();
    }
}
