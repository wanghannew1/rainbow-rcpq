import java.sql.*;
/** 540 考据: 列结构+定义行探针(只读) */
public class Db540ReportProbe {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv().getOrDefault("ORA_PASS", "ccrc"));
        ResultSet m = c.createStatement().executeQuery(
            "SELECT column_name, data_type FROM all_tab_columns WHERE owner='CCRCPQU33' AND table_name='UNIEAP_REPORT_DEFINE' ORDER BY column_id");
        while (m.next()) System.out.println("col: "+m.getString(1)+" "+m.getString(2));
        ResultSet r = c.createStatement().executeQuery(
            "SELECT PKID, REPORT_NAME, DBMS_LOBS.GETLENGTH(DEFINE) FROM CCRCPQU33.UNIEAP_REPORT_DEFINE WHERE PKID='68bcefbd-cd26-4e71-ae65-095904877ed1'");
        while (r.next()) System.out.println("ROW: "+r.getString(1)+" | "+r.getString(2)+" | define_len="+r.getString(3));
        c.close();
    }
}
