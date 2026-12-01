import java.sql.*;
public class QF {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER","rcpq_test"), System.getenv("ORA_PASS"));
        PreparedStatement ps = c.prepareStatement("SELECT object_type, status FROM user_objects WHERE object_name=?");
        ps.setString(1, "F");
        ResultSet r = ps.executeQuery();
        while (r.next()) System.out.println("F\t"+r.getString(1)+"\t"+r.getString(2));
        ResultSet r2 = c.createStatement().executeQuery(
            "SELECT F.F_GET_MONEY(1234.56,1)||'/'||F.F_GET_MONEY(1234.56,5)||'/'||F.F_GET_MONEY(1234.56,7)||'/'||F.F_GET_MONEY(1234.56,8)||'/'||F.F_GET_MONEY(NULL,1)||'/'||F.F_GET_MONEY(0,1) FROM dual");
        r2.next(); System.out.println("money: "+r2.getString(1));
        ResultSet r3 = c.createStatement().executeQuery(
            "SELECT F.F_GET_CHDATE('2026-12-01','y')||'/'||F.F_GET_CHDATE('2026-12-01','m')||'/'||F.F_GET_CHDATE('2026-12-01','d')||'/'||F.F_GET_CHDATE('2026-12-01',NULL)||'/'||F.F_GET_CHDATE('2026-12-01','x')||'/'||F.F_GET_CHDATE('20261201','y')||'/'||F.F_GET_CHDATE(NULL,'y')||'/'||F.F_GET_CHDATE('2026-1a-01','y') FROM dual");
        r3.next(); System.out.println("chdate: "+r3.getString(1));
        c.close();
    }
}
