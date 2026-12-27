import java.sql.*;

/** 单541 考据: #33 审核门(checkIsHave atc93p='1')按用例组正反两拍 + 弹窗表报辅助数据域(只读)
 *  凭据 env 必填 fail fast(凭据不入仓恒守)
 */
public class Db541GateProbe {
    public static void main(String[] a) throws Exception {
        String u = System.getenv("ORA_USER"), p = System.getenv("ORA_PASS");
        if (u == null || p == null) throw new IllegalStateException("ORA_USER/ORA_PASS env 必填(凭据不入仓)");
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl", u, p);
        String[] qs = {
            "-- 用例A组(41100/202609/1) 门计数 atc93p='1' (checkIsHave verbatim atc937 带引号)",
            "select count(*) from tc93 where atc93p='1' and atc931=202609 and atc937='1' and atb930=41100",
            "-- 用例A组全行数",
            "select count(*) from tc93 where atc931=202609 and atc937='1' and atb930=41100",
            "-- 找 atc93p='1'=0 的大组(过门用例)",
            "select * from (select atb930, atc931, atc937, count(*) cnt, sum(case when atc93p='1' then 1 else 0 end) gate from tc93 group by atb930, atc931, atc937 having count(*)>300 order by gate asc, cnt desc) where rownum<=4",
            "-- 用例A组 ds8 TC93_BZ 备注",
            "select count(*) from tc93_bz where atb930=41100",
            "-- 用例A组 ds4/ds5 AA04 说明(type 1/2)",
            "select type, count(*) from aa04 where atb930=41100 and aae001=202609 group by type",
            "-- 用例A组 ds9 TB96",
            "select count(*) from tb96 where aae002=202609 and atc937='1' and atb930=41100",
            "-- 用例A组 ds7 ATB90AE 码表 join",
            "select count(*) from AA10 a, TB93 b WHERE a.aaa100='ATB90AE' AND a.aaa102=b.atb90ae AND b.atb930=41100",
            "-- 41100 户头名(tc93 grid 展示域·实拍对照)",
            "select aaa031 from aa03 where aaa030=41100"
        };
        for (String q : qs) {
            if (q.startsWith("--")) { System.out.println(q); continue; }
            try (Statement s = c.createStatement(); ResultSet r = s.executeQuery(q)) {
                ResultSetMetaData m = r.getMetaData();
                StringBuilder sb = new StringBuilder();
                while (r.next()) {
                    for (int i = 1; i <= m.getColumnCount(); i++) sb.append(r.getString(i)).append(i < m.getColumnCount() ? "\t" : "");
                    sb.append("  |  ");
                }
                System.out.println(q.substring(0, Math.min(56, q.length())) + (q.length() > 56 ? "…" : ""));
                System.out.println("  => " + sb);
            } catch (Exception e) { System.out.println("  ERR " + e.getMessage().split("\n")[0]); }
        }
        c.close();
    }
}
