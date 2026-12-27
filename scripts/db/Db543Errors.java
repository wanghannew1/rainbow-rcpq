import java.io.*;
import java.sql.*;

/** 单543 铁律1 补腿: USER_ERRORS 定谳 INVALID 包体残骸范围(只读)
 *  凭据 env 必填 fail fast。用法: ORA_USER=xxx ORA_PASS=xxx java -cp scripts/db:ojdbc14 Db543Errors
 */
public class Db543Errors {
    public static void main(String[] a) throws Exception {
        String u = System.getenv("ORA_USER"), p = System.getenv("ORA_PASS");
        if (u == null || p == null) throw new IllegalStateException("ORA_USER/ORA_PASS env 必填(凭据不入仓)");
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl", u, p);
        PreparedStatement ps = c.prepareStatement(
            "SELECT NAME, TYPE, SEQUENCE, LINE, POSITION, TEXT FROM USER_ERRORS WHERE NAME IN (?, ?) ORDER BY NAME, SEQUENCE");
        ps.setString(1, "PKG_费用结算"); ps.setString(2, "PKG_RCPQ_FZ");
        ResultSet r = ps.executeQuery();
        int n = 0;
        while (r.next()) {
            System.out.printf("%s %s seq=%s line=%d pos=%d | %s",
                r.getString(1), r.getString(2), r.getString(3), r.getInt(4), r.getInt(5), r.getString(6));
            n++;
        }
        System.out.println("== USER_ERRORS rows=" + n);
        // 依赖对象状态: 费用结算链引用的表在 .60 是否在
        PreparedStatement t = c.prepareStatement(
            "SELECT TABLE_NAME FROM USER_TABLES WHERE TABLE_NAME IN ('TC93','TC8V','AA04','TC93_PJGZ')");
        ResultSet tr = t.executeQuery();
        while (tr.next()) System.out.println("TABLE " + tr.getString(1) + " 存在");
        tr.close(); t.close();
        r.close(); ps.close(); c.close();
    }
}
