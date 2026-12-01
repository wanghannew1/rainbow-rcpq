import java.sql.*;
public class Q5 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER","rcpq_test"), System.getenv("ORA_PASS"));
        ResultSet r = c.createStatement().executeQuery(
            "SELECT procedure_name FROM user_procedures WHERE object_name='PKG_RCPQ' AND procedure_name LIKE '%AA97%'");
        while (r.next()) System.out.println("proc: " + r.getString(1));
        PreparedStatement ps = c.prepareStatement(
            "SELECT MAX(line) FROM user_source WHERE name='PKG_RCPQ' AND type='PACKAGE BODY'");
        ps.execute();
        ResultSet r2 = ps.executeQuery(); r2.next();
        System.out.println("body max line: " + r2.getInt(1));
        ResultSet r3 = c.createStatement().executeQuery(
            "SELECT line, text FROM user_source WHERE name='PKG_RCPQ' AND type='PACKAGE BODY' AND text LIKE '%AA97%' AND ROWNUM<=10");
        while (r3.next()) System.out.println("L" + r3.getInt(1) + ": " + r3.getString(2).trim().substring(0, Math.min(120, r3.getString(2).trim().length())));
        c.close();
    }
}
