import java.sql.*;
public class Q7 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            a.length > 1 && a[1].equals("prod") ? "ccrcpq" : "rcpq_test", System.getenv("ORA_PASS"));
        ResultSet r = c.createStatement().executeQuery(
            "SELECT i.table_name, i.index_name, i.uniqueness, c.column_name FROM user_indexes i " +
            "JOIN user_ind_columns c ON i.index_name=c.index_name " +
            "WHERE i.table_name IN ('TC9W','TC9W1','TC9W2','TC9W3','TC9U') ORDER BY i.table_name, i.index_name, c.column_position");
        while (r.next()) System.out.println(r.getString(1)+" "+r.getString(2)+" "+r.getString(3)+" "+r.getString(4));
        c.close();
    }
}
