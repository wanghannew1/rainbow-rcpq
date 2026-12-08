import java.sql.*;
import java.io.*;
public class Menu60 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection(
            "jdbc:oracle:thin:@172.16.0.60:1521:orcl", "ccrcpq", "ccrc");
        PrintStream out = new PrintStream(System.out, true, "UTF-8");
        ResultSet t = c.createStatement().executeQuery(
            "SELECT table_name FROM user_tables WHERE table_name LIKE '%MENU%' OR table_name LIKE '%AZ08%'");
        while (t.next()) out.println("TABLE: " + t.getString(1));
        c.close();
    }
}
