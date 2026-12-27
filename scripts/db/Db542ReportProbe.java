import java.io.*;
import java.sql.*;

/** 单542 考据: 杂项读腿七票 M22 报表定义 dump(只读) — tdce垫付汇总38377d9d+tdbo三打印键
 *  凭据 env 必填 fail fast(回执598 整改令恒守: 默认值出仓·先于驱动加载)
 *  用法: ORA_USER=xxx ORA_PASS=xxx javac+java, DEFINE CLOB 全文写 work/ddcp542/report_define_<tail>.xml
 */
public class Db542ReportProbe {
    public static void main(String[] a) throws Exception {
        String u = System.getenv("ORA_USER"), p = System.getenv("ORA_PASS");
        if (u == null || p == null) throw new IllegalStateException("ORA_USER/ORA_PASS env 必填(凭据不入仓)");
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl", u, p);
        String[] pkids = {
            "38377d9d-ba4e-492e-be7b-629a296ae34f", // #35 tdce 垫付汇总表
            "89d166e1-dca9-4b70-b56d-72079aa1d1d5", // C16 tdbo 打印解除证明书
            "2ce3db7c-77ba-4208-abec-08a3c4d37bc3", // C17 tdbo 打印生活补助表
            "9e445be4-bc87-499c-9462-e4d09541f874"  // C18 tdbo 打印失业登记证明书
        };
        PreparedStatement ps = c.prepareStatement(
            "SELECT PKID, DEFINE FROM CCRCPQU33.UNIEAP_REPORT_DEFINE WHERE PKID=?");
        File dir = new File("work/ddcp542");
        dir.mkdirs();
        for (String id : pkids) {
            ps.setString(1, id);
            try (ResultSet r = ps.executeQuery()) {
                if (!r.next()) { System.out.println(id+"  => NO ROW"); continue; }
                String tail = id.substring(0, 8);
                File f = new File(dir, "report_define_" + tail + ".xml");
                long total = 0;
                try (InputStream in = r.getBinaryStream(2);
                     OutputStream out = new FileOutputStream(f)) {
                    byte[] buf = new byte[8192]; int n;
                    while ((n = in.read(buf)) > 0) { out.write(buf, 0, n); total += n; }
                }
                System.out.println(id + " | blob_len=" + total + " -> " + f.getPath());
            }
        }
        ps.close(); c.close();
    }
}
