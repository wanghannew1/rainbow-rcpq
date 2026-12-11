import java.sql.*;
/** 380 对比实测: user_errors 回源 INVALID 根因. 用法: java DbErrors <NAME> */
public class DbErrors {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv("ORA_PASS"));
        PreparedStatement p = c.prepareStatement(
            "SELECT name, type, line, position, text FROM user_errors WHERE name=? ORDER BY sequence");
        p.setString(1, a[0].toUpperCase());
        ResultSet r = p.executeQuery();
        int n = 0;
        while (r.next() && n < 6) {
            System.out.println(r.getString(1) + "|" + r.getString(2) + "|L" + r.getInt(3)
                + ":" + r.getInt(4) + "|" + r.getString(5).trim());
            n++;
        }
        if (n == 0) System.out.println("(no rows in user_errors for " + a[0] + ")");
        c.close();
    }
}
