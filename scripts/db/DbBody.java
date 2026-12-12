import java.sql.*;
/** 384: 整包体 user_source 落地(只读) 用法: DbBody <包名> > 文件 */
public class DbBody {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER","ccrcpq"), System.getenv("ORA_PASS"));
        PreparedStatement p = c.prepareStatement(
            "SELECT line,text FROM user_source WHERE name=? AND type='PACKAGE BODY' ORDER BY line");
        p.setString(1,a[0]);
        ResultSet r=p.executeQuery();
        while(r.next()) System.out.println(r.getInt(1)+"\t"+r.getString(2));
        c.close();
    }
}
