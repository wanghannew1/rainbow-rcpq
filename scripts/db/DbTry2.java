import java.sql.*;
/** 管道表函数触发: java DbTry2 <which>  (1=FUN工资表 2=FUN管理费) */
public class DbTry2 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv("ORA_PASS"));
        int w = Integer.parseInt(a[1]);
        String q = w == 1
            ? "SELECT COUNT(*) FROM TABLE(PKG_RCPQ_TJ.FUN_工资表('38973','202611'))"
            : "SELECT COUNT(*) FROM TABLE(PKG_RCPQ_TJ.FUN_管理费分项明细汇总('202611'))";
        try {
            ResultSet r = c.createStatement().executeQuery(q);
            r.next();
            System.out.println("OK rows=" + r.getLong(1));
        } catch (SQLException e) {
            System.out.println("FAIL [" + e.getErrorCode() + "] " + String.valueOf(e.getMessage()).trim());
        }
        c.close();
    }
}
