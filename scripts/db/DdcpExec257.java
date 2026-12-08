import java.sql.*;
import java.io.PrintWriter;
import java.io.StringWriter;

/** 257 对拍·Oracle 侧数据行 DML 助手(仅测试数据行写删——边界澄清 2026-12-08 放行面;
 *  禁 DDL; 禁业务值匹配清场, 只准发号域谓词) — 零字面凭据(Cred.v())
 *  用法: java -cp .:ojdbc14.jar DdcpExec257 "<SQL 单语句>"
 *  输出: OK rows=N 或 ERROR <msg> */
public class DdcpExec257 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        String[] cred = Cred.v();
        try (Connection c = DriverManager.getConnection(cred[0], cred[1], cred[2])) {
            if (a[0].trim().toLowerCase().startsWith("select")) {
                ResultSet r = c.createStatement().executeQuery(a[0]);
                ResultSetMetaData m = r.getMetaData();
                StringBuilder sb = new StringBuilder();
                while (r.next()) {
                    for (int i = 1; i <= m.getColumnCount(); i++) {
                        if (i > 1) sb.append('\t');
                        Object v = r.getObject(i);
                        sb.append(v == null ? "" : String.valueOf(v));
                    }
                    sb.append('\n');
                }
                System.out.print(sb);
                System.out.println("OK query");
            } else {
                int n = c.createStatement().executeUpdate(a[0]);
                c.commit();
                System.out.println("OK rows=" + n);
            }
        } catch (Exception e) {
            System.out.println("ERROR " + e.getMessage());
            System.exit(1);
        }
    }
}
