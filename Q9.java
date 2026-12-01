import java.sql.*;
public class Q9 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER","rcpq_test"), System.getenv("ORA_PASS"));
        ResultSet r = c.createStatement().executeQuery(
            "SELECT column_name, data_default FROM user_tab_columns WHERE table_name='TC90' AND data_default IS NOT NULL AND ROWNUM<=20");
        while (r.next()) System.out.println(r.getString(1) + " DEFAULT " + r.getString(2).trim());
        c.close();
    }
}
