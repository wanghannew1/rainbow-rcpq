import java.sql.*;
/** 380 对比实测: 对象状态+视图编译错. 用法: java DbObj <NAME> */
public class DbObj {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv("ORA_PASS"));
        PreparedStatement p = c.prepareStatement(
            "SELECT object_type, status, last_ddl_time FROM user_objects WHERE object_name=? ORDER BY object_type, last_ddl_time");
        p.setString(1, a[0].toUpperCase());
        ResultSet r = p.executeQuery();
        while (r.next())
            System.out.println(r.getString(1) + "|" + r.getString(2) + "|" + r.getString(3));
        PreparedStatement e = c.prepareStatement(
            "SELECT line, position, text FROM user_errors WHERE name=? ORDER BY sequence");
        e.setString(1, a[0].toUpperCase());
        ResultSet re = e.executeQuery();
        int n = 0;
        while (re.next() && n < 4) {
            System.out.println("  ERR L" + re.getInt(1) + ":" + re.getInt(2) + "|" + re.getString(3).trim());
            n++;
        }
        c.close();
    }
}
