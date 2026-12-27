import java.sql.*;

/** 单541 考据: TJ0A-F 转款汇总+TC93 费用清单数据域分布(只读) — 定 8091 实拍用例
 *  凭据 env 必填 fail fast(凭据不入仓恒守)
 */
public class Db541DataProbe {
    public static void main(String[] a) throws Exception {
        String u = System.getenv("ORA_USER"), p = System.getenv("ORA_PASS");
        if (u == null || p == null) throw new IllegalStateException("ORA_USER/ORA_PASS env 必填(凭据不入仓)");
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl", u, p);
        String[] qs = {
            "-- TJ0A 养老 top5 (atj000='1' 同 #27 域)",
            "select * from (select aae002, aaa020, aaa030, count(*) cnt from tj0a where atj000='1' group by aae002, aaa020, aaa030 order by cnt desc) where rownum<=5",
            "-- TJ0B 生育 top5 (含 atj000 分布)",
            "select * from (select aae002, aaa020, aaa030, atj000, count(*) cnt from tj0b group by aae002, aaa020, aaa030, atj000 order by cnt desc) where rownum<=5",
            "-- TJ0C 失业 top5",
            "select * from (select aae002, aaa020, aaa030, atj000, count(*) cnt from tj0c group by aae002, aaa020, aaa030, atj000 order by cnt desc) where rownum<=5",
            "-- TJ0D 省公积金 top5",
            "select * from (select aae002, aaa020, aaa030, atj000, count(*) cnt from tj0d group by aae002, aaa020, aaa030, atj000 order by cnt desc) where rownum<=5",
            "-- TJ0E 市公积金 top5",
            "select * from (select aae002, aaa020, aaa030, atj000, count(*) cnt from tj0e group by aae002, aaa020, aaa030, atj000 order by cnt desc) where rownum<=5",
            "-- TJ0F 工伤 top5",
            "select * from (select aae002, aaa020, aaa030, atj000, count(*) cnt from tj0f group by aae002, aaa020, aaa030, atj000 order by cnt desc) where rownum<=5",
            "-- TC93 费用清单域 top5 (atb930,atc931,atc937,atc932)",
            "select * from (select atb930, atc931, atc937, atc932, count(*) cnt from tc93 group by atb930, atc931, atc937, atc932 order by cnt desc) where rownum<=5",
            "-- TC93 未审核通关计数门域 (atc93p='1')",
            "select count(*) from tc93 where atc93p='1'"
        };
        for (String q : qs) {
            if (q.startsWith("--")) { System.out.println(q); continue; }
            try (Statement s = c.createStatement(); ResultSet r = s.executeQuery(q)) {
                ResultSetMetaData m = r.getMetaData();
                StringBuilder sb = new StringBuilder();
                int n = 0;
                while (r.next()) {
                    for (int i = 1; i <= m.getColumnCount(); i++) sb.append(r.getString(i)).append(i < m.getColumnCount() ? "\t" : "");
                    sb.append("  |  ");
                    if (++n > 6) break;
                }
                System.out.println(q.substring(0, Math.min(56, q.length())) + (q.length() > 56 ? "…" : ""));
                System.out.println("  => " + sb);
            } catch (Exception e) { System.out.println("  ERR " + e.getMessage().split("\n")[0]); }
        }
        c.close();
    }
}
