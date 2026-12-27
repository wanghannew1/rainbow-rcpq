import java.sql.*;
public class Db540Count {
    public static void main(String[] a) throws Exception {
        // 凭据 env 必填 fail fast(回执598 整改令: 默认值出仓·凭据不入仓恒守·先于驱动加载)
        String u = System.getenv("ORA_USER"), p = System.getenv("ORA_PASS");
        if (u == null || p == null) throw new IllegalStateException("ORA_USER/ORA_PASS env 必填(凭据不入仓)");
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl", u, p);
        String[] qs = {
            "-- #8 export3 域: bp01 省级 202609 户头1",
            "select count(*) from tc9u_bp01 where substr(aaa100,3,2)='99' and aae002=202609 and aaa030=1",
            "-- #9 export4 域: bp01 市级 202612 户头1",
            "select count(*) from tc9u_bp01 where aaa100='220100000000' and aae002=202612 and aaa030=1",
            "-- #13 export6 域: tc0a atc90w=0 aae114=1 全分布",
            "select aae002, aaa020, count(*) from tc0a where atc90w='0' and aae114='1' group by aae002, aaa020 order by aae002 desc",
            "-- #11 knbj 域: tc08 aaa000='3' 202201 市级 户头1",
            "select count(*) from tc08 where aaa000='3' and aaa030=1 and aaa020='220100000000' and aae002=202201",
            "-- #12 query_tab4 域: bp02 ace10a='1' 202610 市级 户头1",
            "select count(*) from tc9u_bp02 where ace10a='1' and aaa100='220100000000' and aae002=202610 and aaa030=1",
            "-- bp01 省级全月份分布(备选数据域)",
            "select aae002, count(*) from tc9u_bp01 where substr(aaa100,3,2)='99' group by aae002 order by aae002 desc fetch first 6 rows only"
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
                System.out.println(q.substring(0, 60) + (q.length() > 60 ? "…" : ""));
                System.out.println("  => " + sb);
            } catch (Exception e) { System.out.println("  ERR " + e.getMessage()); }
        }
        c.close();
    }
}
