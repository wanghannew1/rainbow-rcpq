import java.sql.*;
/** 281 批考据: PKG_财务.PRC_工资提交_批量 user_source 亲读双证(铁律1: PKG_财务 INVALID 在册·dump 行号仅线索勿引)
 *  输出: 包体 user_source 逐行(PKG_财务 BODY)·定位 PRC_工资提交_批量 段+spec 行。 */
public class DbCaiwu281 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        String[] cr = Cred.ref();
        Connection c = DriverManager.getConnection(cr[0], cr[1], cr[2]);
        PreparedStatement p = c.prepareStatement(
            "SELECT line, text FROM user_source WHERE name='PKG_财务' AND type='PACKAGE BODY' " +
            "AND line BETWEEN ? AND ? ORDER BY line");
        p.setInt(1, Integer.parseInt(a[0]));
        p.setInt(2, Integer.parseInt(a[1]));
        ResultSet r = p.executeQuery();
        while (r.next()) System.out.print(r.getInt(1) + "\t" + r.getString(2));
        p = c.prepareStatement(
            "SELECT line, text FROM user_source WHERE name='PKG_财务' AND type='PACKAGE' " +
            "AND line BETWEEN ? AND ? ORDER BY line");
        p.setInt(1, Integer.parseInt(a[2]));
        p.setInt(2, Integer.parseInt(a[3]));
        r = p.executeQuery();
        System.out.println("== SPEC ==");
        while (r.next()) System.out.print(r.getInt(1) + "\t" + r.getString(2));
        // 状态核
        p = c.prepareStatement("SELECT object_name, object_type, status FROM user_objects WHERE object_name='PKG_财务'");
        r = p.executeQuery();
        System.out.println("== STATUS ==");
        while (r.next()) System.out.println(r.getString(1) + " " + r.getString(2) + " " + r.getString(3));
        c.close();
    }
}
