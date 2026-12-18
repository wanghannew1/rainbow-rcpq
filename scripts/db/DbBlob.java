import java.io.*;
import java.sql.*;
/** BLOB 导出: java DbBlob "<select-sql 返回单行单列 BLOB>" <out-file> */
public class DbBlob {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv("ORA_PASS"));
        ResultSet r = c.createStatement().executeQuery(a[0]);
        if (!r.next()) { System.out.println("(0 rows)"); c.close(); return; }
        Blob b = r.getBlob(1);
        try (InputStream in = b.getBinaryStream();
             FileOutputStream out = new FileOutputStream(a[1])) {
            byte[] buf = new byte[8192];
            int n, total = 0;
            while ((n = in.read(buf)) > 0) { out.write(buf, 0, n); total += n; }
            System.out.println("(" + total + " bytes -> " + a[1] + ")");
        }
        c.close();
    }
}
