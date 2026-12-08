import java.sql.*;
import java.io.*;
public class Dzh60 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection(
            "jdbc:oracle:thin:@172.16.0.60:1521:orcl", "ccrcpq", "ccrc");
        PrintStream out = new PrintStream(System.out, true, "UTF-8");
        Statement s = c.createStatement();
        ResultSet r = s.executeQuery("SELECT count(*) FROM ac01 WHERE aac002='210323198912198678'");
        r.next(); out.println(".60 ac01=" + r.getInt(1));
        r = s.executeQuery("SELECT atc900||' atb90r='||atb90r||' '||aac003 FROM tc90 WHERE aac002='210323198912198678'");
        while (r.next()) out.println(".60 tc90: " + r.getString(1));
        r = s.executeQuery("SELECT count(*) FROM v_tc90_dzh2 WHERE aac002='210323198912198678'");
        r.next(); out.println(".60 v_tc90_dzh2=" + r.getInt(1));
        c.close();
    }
}
