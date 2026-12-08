import java.sql.*;
import java.io.PrintWriter;
import java.io.FileWriter;

/** 257 门3·旧侧可行性页族抽查(只读): tdab 续签腿+td04 修改腿对象在位性
 *  用法: /usr/lib/jvm/java-8-openjdk-amd64/bin/java -cp .:<rainbowpq>/src/main/webapp/WEB-INF/lib/ojdbc14.jar Gate3Probe257
 *  输出 work/gate3_probe_257.txt · 凭据沿 scripts/db/SupProbeOld.java 惯例(不入新文档) */
public class Gate3Probe257 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        String[] cred = Cred.v();
        Connection c = DriverManager.getConnection(cred[0], cred[1], cred[2]);
        PrintWriter out = new PrintWriter(new FileWriter("work/gate3_probe_257.txt"), true);

        for (String tbl : new String[]{"TB90","TB91","TB93","TD04","AB01","TC90","TC93","AA99"}) {
            PreparedStatement q1 = c.prepareStatement("SELECT count(*) FROM user_tables WHERE table_name=?");
            q1.setString(1, tbl);
            ResultSet r = q1.executeQuery(); r.next();
            int rows = -1;
            if (r.getInt(1) == 1) {
                ResultSet n = c.createStatement().executeQuery("SELECT count(*) FROM " + tbl);
                n.next(); rows = n.getInt(1);
            }
            out.println("TABLE " + tbl + " exists=" + (r.getInt(1) == 1) + " rows=" + rows);
        }

        for (String p : new String[]{"PRC_协议续签审核","PRC_协议终止中止审核","PRC_计算补偿金"}) {
            PreparedStatement q = c.prepareStatement(
                "SELECT object_name, object_type, status FROM user_objects WHERE object_name=?");
            q.setString(1, p.toUpperCase());
            ResultSet r = q.executeQuery();
            boolean found = false;
            while (r.next())
                out.println("OBJ " + p + " -> " + r.getString(1) + " " + r.getString(2) + " " + r.getString(3));
            if (!found) out.println("OBJ " + p + " -> ABSENT");
        }

        for (String s : new String[]{"SEQ_TB91_ATB910","SEQ_TB90_ATB900","SEQ_TD04_ATD040"}) {
            PreparedStatement q = c.prepareStatement(
                "SELECT sequence_name, last_number FROM user_sequences WHERE sequence_name=?");
            q.setString(1, s.toUpperCase());
            ResultSet r = q.executeQuery();
            out.println("SEQ " + s + " -> " + (r.next() ? r.getString(1) + " last=" + r.getString(2) : "ABSENT"));
        }

        ResultSet m = c.createStatement().executeQuery("SELECT max(atb910), max(atb900) FROM tb91");
        m.next();
        out.println("MAX tb91.atb910=" + m.getString(1) + " atb900=" + m.getString(2));
        ResultSet m2 = c.createStatement().executeQuery("SELECT max(atd040) FROM td04");
        m2.next();
        out.println("MAX td04.atd040=" + m2.getString(1));
        ResultSet m3 = c.createStatement().executeQuery("SELECT count(*) FROM user_objects WHERE status='INVALID'");
        m3.next();
        out.println("INVALID baseline=" + m3.getInt(1));
        out.close();
        c.close();
        System.out.println("done -> work/gate3_probe_257.txt");
    }
}
