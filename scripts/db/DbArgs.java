import java.sql.*;
/** 380 对比实测前置: user_arguments 回源签名(禁猜). 用法: java DbArgs <OBJECT_NAME> */
public class DbArgs {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv("ORA_PASS"));
        PreparedStatement p = c.prepareStatement(
            "SELECT object_name, argument_name, position, data_type, in_out " +
            "FROM user_arguments WHERE object_name=? ORDER BY position");
        p.setString(1, a[0].toUpperCase());
        ResultSet r = p.executeQuery();
        while (r.next())
            System.out.println(r.getString(1) + "|" + r.getString(2) + "|" + r.getInt(3)
                + "|" + r.getString(4) + "|" + r.getString(5));
        c.close();
    }
}
