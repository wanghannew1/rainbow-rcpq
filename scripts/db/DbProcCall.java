import java.sql.CallableStatement;
import java.sql.Connection;
import java.sql.DriverManager;
import java.sql.SQLException;

/** 二波考据探针: 对 .60 库直调不存在过程, 捕获编译错实文(零副作用: 解析即败, 无会话状态变更).
 *  用法: java DbProcCall <proCall> <nParams>  例: DbProcCall "PKG_保险人员增减.PRC_医保过月撤销" 1 */
public class DbProcCall {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER","ccrcpq"), System.getenv("ORA_PASS"));
        int n = Integer.parseInt(a[1]);
        c.setAutoCommit(false); // 探针零副作用: 即便过程真存在也回滚
        StringBuilder ph = new StringBuilder();
        for (int i = 0; i < n; i++) { if (i > 0) ph.append(','); ph.append('?'); }
        String sql = "{call " + a[0] + "(" + ph + ")}";
        System.out.println("CALL: " + sql);
        try {
            CallableStatement cs = c.prepareCall(sql);
            for (int i = 1; i <= n; i++) cs.setString(i, "1");
            cs.execute(); // prepareCall 延迟解析——不 execute 不发解析轮(前版假阳性课)
            System.out.println("EXEC_RC=0 (意外: 过程存在且执行成功·已回滚)");
            cs.close();
            c.rollback();
        } catch (SQLException e) {
            System.out.println("SQLERR:" + e.getMessage().replace("\n", "\\n"));
            System.out.println("SQLSTATE:" + e.getSQLState() + " VENDOR:" + e.getErrorCode());
            try { c.rollback(); } catch (Exception ignore) { }
        }
        c.close();
    }
}
