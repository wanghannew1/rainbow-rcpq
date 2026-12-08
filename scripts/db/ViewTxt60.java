import java.sql.*;
import java.io.*;

/** 桥单【员工查询可见性】: .60 user_views 里 V_TC90/V_TC90_TB91/V_AC10_TC90 的权威定义 */
public class ViewTxt60 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection(
            "jdbc:oracle:thin:@172.16.0.60:1521:orcl", "ccrcpq", "ccrc");
        PrintStream out = new PrintStream(System.out, true, "UTF-8");
        Statement s = c.createStatement();
        ResultSet r = s.executeQuery(
            "SELECT view_name, text_length, text FROM user_views " +
            "WHERE view_name IN ('V_TC90','V_TC90_TB91','V_AC10_TC90') ORDER BY view_name");
        while (r.next()) {
            out.println("===== " + r.getString(1) + " (len=" + r.getInt(2) + ") =====");
            out.println(r.getString(3));
        }
        c.close();
    }
}
