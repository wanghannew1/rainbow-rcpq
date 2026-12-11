import java.sql.*;
/** 管道函数输出列名: java DbMeta <FN> <args csv> */
public class DbMeta {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv("ORA_PASS"));
        String[] args = a[1].split(",");
        StringBuilder q = new StringBuilder("SELECT * FROM TABLE(PKG_RCPQ_TJ." + a[0] + "(");
        for (int i = 0; i < args.length; i++) { if (i>0) q.append(','); q.append('\'').append(args[i]).append('\''); }
        q.append(")) WHERE ROWNUM <= 1");
        ResultSet r = c.createStatement().executeQuery(q.toString());
        ResultSetMetaData md = r.getMetaData();
        StringBuilder sb = new StringBuilder();
        for (int i = 1; i <= md.getColumnCount(); i++) sb.append(md.getColumnName(i)).append(' ');
        System.out.println(sb.toString().trim());
        c.close();
    }
}
