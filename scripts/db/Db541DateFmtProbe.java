import java.sql.*;

/** 单541 考据: 标题年月两族形对 '202611' 实测(只读) — to_date(aae002,'YYYY-MM') vs substr(AAE002,1,4)
 *  凭据 env 必填 fail fast(凭据不入仓恒守)
 */
public class Db541DateFmtProbe {
    public static void main(String[] a) throws Exception {
        String u = System.getenv("ORA_USER"), p = System.getenv("ORA_PASS");
        if (u == null || p == null) throw new IllegalStateException("ORA_USER/ORA_PASS env 必填(凭据不入仓)");
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl", u, p);
        String[] qs = {
            "-- 族B(生育/失业/工伤标题): to_date('202611','YYYY-MM') add_months",
            "SELECT TO_CHAR(add_months(to_date('202611','YYYY-MM'),1),'YYYY') || '年' || TO_CHAR(add_months(to_date('202611','YYYY-MM'),1),'MM') FROM dual",
            "-- 族B': 同式传 '2026-11' 形",
            "SELECT TO_CHAR(add_months(to_date('2026-11','YYYY-MM'),1),'YYYY') || '年' || TO_CHAR(add_months(to_date('2026-11','YYYY-MM'),1),'MM') FROM dual",
            "-- 族A(养老/公积金标题): substr('202611',1,4) 1-based",
            "SELECT '社保' || TO_CHAR(substr('202611',1,4)) || '年' || TO_CHAR(substr('202611',5,2)) || '月转款明细' FROM dual",
            "-- TC93 里 AAE001 形(#33 ds2 表头 substr(AAE001,0,4) 0起点 quirk)",
            "SELECT substr('202611',0,4), substr('202611',5,6) FROM dual"
        };
        for (String q : qs) {
            if (q.startsWith("--")) { System.out.println(q); continue; }
            try (Statement s = c.createStatement(); ResultSet r = s.executeQuery(q)) {
                while (r.next()) {
                    StringBuilder sb = new StringBuilder();
                    for (int i = 1; i <= r.getMetaData().getColumnCount(); i++) sb.append(r.getString(i)).append(" | ");
                    System.out.println("  => " + sb);
                }
            } catch (Exception e) { System.out.println("  ERR " + e.getMessage().split("\n")[0]); }
        }
        c.close();
    }
}
