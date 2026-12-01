import java.sql.*;
import java.io.*;
public class SupMin {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl", "rcpq_test", System.getenv("ORA_PASS"));
        c.setAutoCommit(false);
        PrintWriter out = new PrintWriter(new OutputStreamWriter(new FileOutputStream("work/supmin.txt"), "UTF-8"));
        try {
            String USER = "yangww";
            st(c, "INSERT INTO aa03 (aaa030, aaa031) VALUES (999063, 'x')");
            st(c, "INSERT INTO ab01 (aab001, aaa030, aaa031, aab004) VALUES (20991201, 999063, 'x', 'y')");
            st(c, "INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20991211, '22018319990101211', '社保甲')");
            st(c, "INSERT INTO tc90 (atc900, atb900, atb90r, atc90g, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa100, aaa401, aac008, aac006) VALUES (20991301, 20991251, '3', '1', 20991202, 20991211, '社保甲', '22018319990101211', '1', 209901, 20991201, 'y', TO_DATE('20990103','yyyymmdd'), '22010299', '1', '01', TO_DATE('1999-01-01','yyyy-mm-dd'))");
            st(c, "INSERT INTO tc06 (atc060, aac001, atc061, atc062, aae002, aae100, aaa301) VALUES (20991501, 20991211, '03', '2', 209901, '1', 1234.56)");
            CallableStatement cs = c.prepareCall("{call PKG_保险人员增减.PRC_社保人员增减(?,?,?,?,?,?,?)}");
            cs.setString(1, "999063"); cs.setString(2, "209901"); cs.setString(3, "1"); cs.setString(4, USER); cs.setString(5, "22010299");
            cs.registerOutParameter(6, Types.NUMERIC); cs.registerOutParameter(7, Types.VARCHAR);
            cs.execute();
            System.out.println("code=" + cs.getString(6) + " msg=" + cs.getString(7));
            dump(c, "SELECT atc905, aaa203, aaa301, aaa304 FROM tc90 WHERE atc900=20991301");
            dump(c, "SELECT aae000, aaa000, aaa300 FROM tc08 WHERE atc900=20991301");
            dump(c, "SELECT abp012, abp015, aae003 FROM tc9w WHERE atc900=20991301");
        } finally { c.rollback(); c.close(); out.close(); }
    }
    static void st(Connection c, String q) throws Exception { c.createStatement().execute(q); }
    static void dump(Connection c, String q) throws Exception {
        ResultSet r = c.createStatement().executeQuery(q);
        ResultSetMetaData m = r.getMetaData();
        while (r.next()) { StringBuilder sb = new StringBuilder("ROW: ");
            for (int i = 1; i <= m.getColumnCount(); i++) sb.append(m.getColumnName(i)).append("=").append(r.getString(i)).append(" ");
            System.out.println(sb); }
    }
}
