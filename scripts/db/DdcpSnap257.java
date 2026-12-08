import java.sql.*;
import java.io.PrintWriter;
import java.io.BufferedWriter;
import java.io.FileWriter;
import java.math.BigDecimal;
import java.text.SimpleDateFormat;

/** 257 对拍器·Oracle 侧全列 TSV 快照(只读) — 零字面凭据(Cred.v() env 优先+解析兜底)
 *  用法: java -cp .:ojdbc14.jar DdcpSnap257 <TABLE> <WHERE|-全表> <outfile>
 *  格式: 首行小写列名 \t 分隔; BigDecimal=toPlainString; Timestamp=yyyy-MM-dd HH:mm:ss;
 *        Date=yyyy-MM-dd; NULL=空串; 值内 \t \r \n 消毒为空格(保 TSV 行界, 记档面)。 */
public class DdcpSnap257 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        String[] cred = Cred.v();
        Connection c = DriverManager.getConnection(cred[0], cred[1], cred[2]);
        String tbl = a[0];
        String where = a[1].equals("-") ? "" : " WHERE " + a[1];
        PrintWriter out = new PrintWriter(new BufferedWriter(new FileWriter(a[2])), true);
        PreparedStatement q = c.prepareStatement("SELECT * FROM " + tbl + where);
        ResultSet r = q.executeQuery();
        ResultSetMetaData m = r.getMetaData();
        int n = m.getColumnCount();
        StringBuilder h = new StringBuilder();
        for (int i = 1; i <= n; i++) {
            if (i > 1) h.append('\t');
            h.append(m.getColumnName(i).toLowerCase());
        }
        out.println(h);
        SimpleDateFormat tsf = new SimpleDateFormat("yyyy-MM-dd HH:mm:ss");
        SimpleDateFormat df = new SimpleDateFormat("yyyy-MM-dd");
        int rows = 0;
        while (r.next()) {
            StringBuilder sb = new StringBuilder();
            for (int i = 1; i <= n; i++) {
                if (i > 1) sb.append('\t');
                Object v = r.getObject(i);
                if (v == null) continue;
                if (v instanceof BigDecimal) sb.append(((BigDecimal) v).toPlainString());
                else if (v instanceof java.sql.Timestamp) sb.append(tsf.format(v));
                else if (v instanceof java.sql.Date) sb.append(df.format(v));
                else sb.append(r.getString(i).replace("\t", " ").replace("\r", " ").replace("\n", " "));
            }
            out.println(sb);
            rows++;
        }
        out.println("# rows=" + rows);
        out.close();
        c.close();
        System.out.println("snapped " + tbl + " rows=" + rows + " -> " + a[2]);
    }
}
