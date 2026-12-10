import java.sql.*;
public class DbColsUserUnit {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv("ORA_PASS"));
        ResultSet r = c.createStatement().executeQuery(
            "SELECT column_name, data_type FROM user_tab_columns WHERE table_name='SYS_ORG_USER_UNIT' ORDER BY column_id");
        while (r.next()) System.out.println(r.getString(1) + "\t" + r.getString(2));
        System.out.println("-- sample rows --");
        ResultSet s = c.createStatement().executeQuery(
            "SELECT aae011, atb930, atc90x FROM SYS_ORG_USER_UNIT WHERE atb930 IS NOT NULL AND ROWNUM <= 5");
        while (s.next()) System.out.println(s.getString(1) + "|" + s.getString(2) + "|" + s.getString(3));
    }
}
