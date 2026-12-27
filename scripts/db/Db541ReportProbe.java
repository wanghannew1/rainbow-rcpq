import java.io.*;
import java.sql.*;

/** 单541 考据: social 八票 M22 报表定义 dump(只读) — 六转款汇总+邻键e984ac68+费用清单bdeb761c
 *  凭据 env 必填 fail fast(回执598 整改令恒守: 默认值出仓·先于驱动加载)
 *  用法: ORA_USER=xxx ORA_PASS=xxx javac+java, DEFINE CLOB 全文写 work/ddcp541/report_define_<tail>.xml
 */
public class Db541ReportProbe {
    public static void main(String[] a) throws Exception {
        String u = System.getenv("ORA_USER"), p = System.getenv("ORA_PASS");
        if (u == null || p == null) throw new IllegalStateException("ORA_USER/ORA_PASS env 必填(凭据不入仓)");
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl", u, p);
        String[] pkids = {
            "6a11ded6-4677-44db-a2a7-3921a426352b", // #27 养老 tab4
            "64fbe1a4-6d5b-4fff-a111-a2a9b43f0259", // #28 生育 tab5
            "a96e2fdd-0dd0-4665-a47f-d1f437e8122e", // #29 失业 tab6
            "da5702c7-e4a7-4cdc-8975-bb614ab3febb", // #30 省公积金 tab7
            "712a72fd-9cde-41ff-9ec9-f6ac60d44e64", // #31 市公积金 tab8
            "cfc84eb3-5289-4495-a815-13117441ff74", // #32 工伤 tab11
            "e984ac68-21cc-4dac-b0f0-c86bfe562ee3", // 邻键 基数调整转款(八票外)
            "bdeb761c-8e76-42c0-801f-53fa79b0fcac"  // #33 费用清单弹窗 iframe 表报
        };
        PreparedStatement ps = c.prepareStatement(
            "SELECT PKID, DEFINE FROM CCRCPQU33.UNIEAP_REPORT_DEFINE WHERE PKID=?");
        File dir = new File("work/ddcp541");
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
