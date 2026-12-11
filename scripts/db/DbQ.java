import java.sql.*;
/** 任意只读查询行打印: java DbQ "select ..." [maxrows] */
public class DbQ {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv("ORA_PASS"));
        ResultSet r = c.createStatement().executeQuery(a[0]);
        int max = a.length > 1 ? Integer.parseInt(a[1]) : 20;
        int n = 0;
        ResultSetMetaData md = r.getMetaData();
        while (r.next() && n < max) {
            StringBuilder sb = new StringBuilder();
            for (int i = 1; i <= md.getColumnCount(); i++) {
                if (i > 1) sb.append('|');
                Object v = r.getObject(i);
                sb.append(v == null ? "null" : v.toString());
            }
            System.out.println(sb.toString());
            n++;
        }
        System.out.println("(" + n + " rows)");
        c.close();
    }
}
