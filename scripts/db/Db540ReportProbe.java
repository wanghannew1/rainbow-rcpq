import java.sql.*;
/** 540 考据: 列结构+定义行探针(只读) */
public class Db540ReportProbe {
    public static void main(String[] a) throws Exception {
        // 凭据 env 必填 fail fast(回执598 整改令: 默认值出仓·凭据不入仓恒守·先于驱动加载)
        String u = System.getenv("ORA_USER"), p = System.getenv("ORA_PASS");
        if (u == null || p == null) throw new IllegalStateException("ORA_USER/ORA_PASS env 必填(凭据不入仓)");
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl", u, p);
        ResultSet m = c.createStatement().executeQuery(
            "SELECT column_name, data_type FROM all_tab_columns WHERE owner='CCRCPQU33' AND table_name='UNIEAP_REPORT_DEFINE' ORDER BY column_id");
        while (m.next()) System.out.println("col: "+m.getString(1)+" "+m.getString(2));
        ResultSet r = c.createStatement().executeQuery(
            "SELECT PKID, REPORT_NAME, DBMS_LOBS.GETLENGTH(DEFINE) FROM CCRCPQU33.UNIEAP_REPORT_DEFINE WHERE PKID='68bcefbd-cd26-4e71-ae65-095904877ed1'");
        while (r.next()) System.out.println("ROW: "+r.getString(1)+" | "+r.getString(2)+" | define_len="+r.getString(3));
        c.close();
    }
}
