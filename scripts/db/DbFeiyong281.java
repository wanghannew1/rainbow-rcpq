import java.sql.*;
/** 281 批考据: PKG_费用结算 user_source 亲读(PRC_生成可结算单元/PRC_更新工资发放年月 双 proc
 *  ·铁律1: 先查 user_objects.status·dump 行号仅线索勿引)
 *  用法: java DbFeiyong281 [起始行] [结束行]  (缺省=全 BODY+SPEC+STATUS) */
public class DbFeiyong281 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        String[] cr = Cred.ref();
        Connection c = DriverManager.getConnection(cr[0], cr[1], cr[2]);
        PreparedStatement p = c.prepareStatement(
            "SELECT object_name, object_type, status FROM user_objects WHERE object_name='PKG_费用结算'");
        ResultSet r = p.executeQuery();
        System.out.println("== STATUS ==");
        while (r.next()) System.out.println(r.getString(1) + " " + r.getString(2) + " " + r.getString(3));
        p = c.prepareStatement("SELECT MAX(line) FROM user_source WHERE name='PKG_费用结算' AND type='PACKAGE BODY'");
        r = p.executeQuery(); r.next();
        int maxLine = r.getInt(1);
        System.out.println("== BODY total lines: " + maxLine + " ==");
        int from = a.length >= 2 ? Integer.parseInt(a[0]) : 1;
        int to = a.length >= 2 ? Integer.parseInt(a[1]) : maxLine;
        p = c.prepareStatement(
            "SELECT line, text FROM user_source WHERE name='PKG_费用结算' AND type='PACKAGE BODY' " +
            "AND line BETWEEN ? AND ? ORDER BY line");
        p.setInt(1, from); p.setInt(2, to);
        r = p.executeQuery();
        while (r.next()) System.out.print(r.getInt(1) + "\t" + r.getString(2));
        if (a.length < 2) {
            p = c.prepareStatement("SELECT line, text FROM user_source WHERE name='PKG_费用结算' AND type='PACKAGE' ORDER BY line");
            r = p.executeQuery();
            System.out.println("== SPEC ==");
            while (r.next()) System.out.print(r.getInt(1) + "\t" + r.getString(2));
        }
        c.close();
    }
}
