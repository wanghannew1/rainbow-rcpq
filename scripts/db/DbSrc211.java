import java.sql.*;
/** 271 件⑤考据: PRC_SALARYCOMPUTE_SH 独立过程源(user_source)+AAE211 写点定位(秒级只读) */
public class DbSrc211 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        String[] cr = Cred.ref();
        Connection c = DriverManager.getConnection(cr[0], cr[1], cr[2]);
        PreparedStatement p = c.prepareStatement(
            "SELECT line, text FROM user_source WHERE name=? AND type='PROCEDURE' ORDER BY line");
        p.setString(1, "PRC_SALARYCOMPUTE_SH");
        ResultSet r = p.executeQuery();
        boolean any = false;
        while (r.next()) { any = true; System.out.print(r.getInt(1) + "\t" + r.getString(2)); }
        if (!any) System.out.println("(PRC_SALARYCOMPUTE_SH 无独立过程源——查包体/INVALID)");
        PreparedStatement p2 = c.prepareStatement(
            "SELECT name, type, max(line) FROM user_source WHERE UPPER(text) LIKE '%AAE211%' "
            + "GROUP BY name, type ORDER BY name");
        ResultSet r2 = p2.executeQuery();
        System.out.println("== user_source 含 AAE211 的对象 ==");
        while (r2.next()) System.out.println("  " + r2.getString(2) + " " + r2.getString(1) + " maxline=" + r2.getInt(3));
        c.close();
    }
}
