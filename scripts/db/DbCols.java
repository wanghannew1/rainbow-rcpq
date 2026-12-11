import java.sql.*;
/** 列存在性+最近DDL: java DbCols <TABLE> [COLUMN] */
public class DbCols {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv("ORA_PASS"));
        boolean has = false;
        PreparedStatement p = c.prepareStatement(
            "SELECT column_name, data_type, data_length FROM user_tab_columns WHERE table_name=? ORDER BY column_id");
        p.setString(1, a[0].toUpperCase());
        ResultSet r = p.executeQuery();
        while (r.next()) {
            if (a.length > 1 && r.getString(1).equalsIgnoreCase(a[1])) {
                has = true;
                System.out.println("FOUND " + r.getString(1) + " " + r.getString(2) + "(" + r.getInt(3) + ")");
            }
        }
        if (a.length > 1 && !has) System.out.println("MISSING " + a[1].toUpperCase() + " in " + a[0].toUpperCase());
        c.close();
    }
}
