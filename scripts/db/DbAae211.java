import java.sql.*;
/** 271 修复批: aae211/aae236 增量章运行时证据(.60 备份库·秒级查询)
 *  问题: 新端一键编制链盖 aae211/aae236(11 写面全「确认人章」语义)·旧 PKG_IMP 全文零命中
 *  ——旧生产 tc93/tc93_bp1 行实际是否带值? 带值=旧另有写入通道(重考据)·全 NULL=确证增量章(豁免在案) */
public class DbAae211 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        String[] cr = Cred.ref();
        Connection c = DriverManager.getConnection(cr[0], cr[1], cr[2]);
        String[] tabs = {"TC93", "TC93_BP1"};
        for (String t : tabs) {
            PreparedStatement p = c.prepareStatement(
                "SELECT count(*), count(AAE211), count(AAE236) FROM " + t);
            ResultSet r = p.executeQuery(); r.next();
            System.out.println(t + ": 总=" + r.getLong(1) + " aae211非空=" + r.getLong(2)
                + " aae236非空=" + r.getLong(3));
            PreparedStatement p2 = c.prepareStatement(
                "SELECT * FROM (SELECT ATC930, ATC931, ATC93P, AAE211, AAE236, AAE011, "
                + "TO_CHAR(AAE036,'yyyy-mm-dd') d FROM " + t
                + " ORDER BY AAE036 DESC NULLS LAST) WHERE ROWNUM<=5");
            ResultSet r2 = p2.executeQuery();
            while (r2.next())
                System.out.println("  样本 atc930=" + r2.getString(1) + " 月=" + r2.getString(2)
                    + " p=" + r2.getString(3) + " aae211=" + r2.getString(4) + " aae236=" + r2.getString(5)
                    + " op=" + r2.getString(6) + " d=" + r2.getString(7));
        }
        c.close();
    }
}
