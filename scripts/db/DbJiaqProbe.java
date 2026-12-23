import java.sql.*;
/** 单490/追查腿(2026-12-23): .60 CCRCPQU33TEST.UP_ORG_USER jiaq 禁用位同窗疑点(只读).
 *  输出: ①列清单 ②jiaq 行全列+SCN_TO_TIMESTAMP(ora_rowscn)=最近行改时间(SCN 映射, 保留期内)
 *  ③audit 视图可用性探测。用法: javac(JDK8)+java -cp .:ojdbc8.jar DbJiaqProbe  (ORA_PASS env) */
public class DbJiaqProbe {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv("ORA_PASS"));
        System.out.println("== columns ==");
        ResultSet r = c.createStatement().executeQuery(
            "SELECT column_name, data_type FROM all_tab_columns"
            + " WHERE owner='CCRCPQU33TEST' AND table_name='UP_ORG_USER' ORDER BY column_id");
        java.util.List<String> cols = new java.util.ArrayList<>();
        while (r.next()) { System.out.println(r.getString(1) + "\t" + r.getString(2)); cols.add(r.getString(1)); }
        String[] cand = {"user_account", "account", "aae011", "login_name", "user_name", "account_name"};
        String keyCol = null;
        for (String k : cand) if (cols.contains(k.toUpperCase())) { keyCol = k; break; }
        System.out.println("keyCol=" + keyCol);
        if (keyCol != null) {
            PreparedStatement p = c.prepareStatement(
                "SELECT t.*, ora_rowscn rcn FROM CCRCPQU33TEST.UP_ORG_USER t WHERE " + keyCol + "=?");
            p.setString(1, "jiaq");
            ResultSet s = p.executeQuery();
            ResultSetMetaData m = s.getMetaData();
            int n = 0;
            while (s.next()) {
                n++;
                System.out.println("-- jiaq row --");
                for (int i = 1; i <= m.getColumnCount(); i++)
                    System.out.println(m.getColumnName(i) + "=" + s.getString(i));
            }
            System.out.println("jiaq_rows=" + n);
        }
        try {
            ResultSet q = c.createStatement().executeQuery(
                "SELECT (SELECT current_scn FROM v$database) cur, (SELECT max(scn) FROM sys.smon_scn_time) mx,"
                + " (SELECT min(scn) FROM sys.smon_scn_time) mn FROM dual");
            q.next(); System.out.println("scn_map: cur=" + q.getString(1) + " map_min=" + q.getString(3) + " map_max=" + q.getString(2));
            ResultSet t = c.createStatement().executeQuery(
                "SELECT min(time_dp), max(time_dp) FROM sys.smon_scn_time");
            t.next(); System.out.println("scn_map_time: " + t.getString(1) + " ~ " + t.getString(2));
        } catch (Exception e) { System.out.println("scn_map: " + e.getMessage().substring(0, Math.min(60, e.getMessage().length()))); }
        c.close();
    }
}
