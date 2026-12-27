import java.sql.*;

/** 单541 考据: atj000 数据来源码值(lemis_codelist_atj000→SYS_CODELIST aaa100='atj000')
 *  旧侧落刀底稿(数据来源下拉选项 verbatim 依据·铁律10 回源实拍)。
 *  凭据 env 必填 fail fast(凭据不入仓恒守·78af2f3 形)。 */
public class Db541CodeProbe {
    public static void main(String[] a) throws Exception {
        String u = System.getenv("ORA_USER"), p = System.getenv("ORA_PASS");
        if (u == null || p == null) throw new IllegalStateException("ORA_USER/ORA_PASS env 必填(凭据不入仓)");
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl", u, p);
        String[] qs = {
            "select aaa102, aaa103 from SYS_CODELIST where aaa100='atj000' order by aaa102",
            "-- tab4/tab5 年月域预置值(页面 init set 考据辅助): aa03 户头样例",
            "select aaa030, aaa031 from aa03 where rownum<=4 order by aaa030"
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
                System.out.println(q);
                System.out.println("  => " + sb);
            } catch (Exception e) { System.out.println("  ERR " + e.getMessage().split("\n")[0]); }
        }
        c.close();
    }
}
