import java.sql.*;
/** 285 批取证: UniEAP 报表定义存储定位(只读) — bdeb761c/efe54027 定义行 */
public class DbReportDef {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv("ORA_PASS"));
        // 1. 找报表相关表
        System.out.println("== tables like %REPORT% ==");
        ResultSet r = c.createStatement().executeQuery(
            "SELECT table_name, num_rows FROM user_tables WHERE table_name LIKE '%REPORT%' ORDER BY table_name");
        while (r.next()) System.out.println(r.getString(1) + " rows=" + r.getString(2));
        // 2. 各候选表找 bdeb761c
        String[] tabs = {"R_REPORT","REPORT","UNIEAP_REPORT","R_REPORT_DEFINE","REPORT_DEFINE",
            "R_REPORT_INFO","REPORT_INFO","R_REPORT_LIST","REPORT_TEMPLATE"};
        for (String t : tabs) {
            try {
                ResultSet rs = c.createStatement().executeQuery(
                    "SELECT * FROM " + t + " WHERE ROWNUM<=1");
                ResultSetMetaData m = rs.getMetaData();
                StringBuilder cols = new StringBuilder();
                for (int i = 1; i <= m.getColumnCount(); i++) cols.append(m.getColumnName(i)).append(" ");
                System.out.println("TABLE " + t + " cols: " + cols);
            } catch (SQLException e) { /* 不存在静默 */ }
        }
        c.close();
    }
}
