import java.sql.*;
/** 单479: aa95 列集+全表实拍(只读). */
public class DbAa95Cols {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection(
            "jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"),
            System.getenv("ORA_PASS"));
        ResultSet cols = c.createStatement().executeQuery(
            "SELECT column_name, data_type FROM user_tab_columns WHERE table_name='AA95' ORDER BY column_id");
        StringBuilder sb = new StringBuilder();
        while (cols.next()) sb.append(cols.getString(1)).append("(").append(cols.getString(2)).append(") ");
        System.out.println("cols: " + sb);
        ResultSet r = c.createStatement().executeQuery("SELECT * FROM aa95 ORDER BY aaa100");
        ResultSetMetaData md = r.getMetaData();
        int n = 0;
        while (r.next()) {
            StringBuilder row = new StringBuilder();
            for (int i = 1; i <= md.getColumnCount(); i++)
                row.append(md.getColumnLabel(i)).append("=").append(r.getString(i)).append(" | ");
            System.out.println(row);
            n++;
        }
        System.out.println("rows=" + n);
        ResultSet r2 = c.createStatement().executeQuery("SELECT count(*) FROM aa95 WHERE aaa952='1'");
        r2.next();
        System.out.println("aaa952_1_count=" + r2.getString(1));
        ResultSet r3 = c.createStatement().executeQuery(
            "SELECT object_type, status, last_ddl_time FROM user_objects WHERE object_name='AA95'");
        while (r3.next())
            System.out.println("AA95\t" + r3.getString(1) + "\t" + r3.getString(2) + "\t" + r3.getString(3));
    }
}
