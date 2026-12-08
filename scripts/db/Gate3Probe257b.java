import java.sql.*;
import java.io.PrintWriter;
import java.io.FileWriter;

/** 257 门3 续查: 包成员 PRC 在位性+INVALID 名单+夹具列宽(9e7 段核查面) — 只读 */
public class Gate3Probe257b {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        String[] cred = Cred.v();
        Connection c = DriverManager.getConnection(cred[0], cred[1], cred[2]);
        PrintWriter out = new PrintWriter(new FileWriter("gate3b_probe_257.txt"), true);

        for (String p : new String[]{"PRC_协议续签审核","PRC_协议终止中止审核","PRC_计算补偿金","PRC_按单位计算平均工资","PRC_TC93_PASS"}) {
            PreparedStatement q = c.prepareStatement(
                "SELECT owner, object_name, procedure_name FROM all_procedures WHERE procedure_name=?");
            q.setString(1, p.toUpperCase());
            ResultSet r = q.executeQuery();
            boolean f = false;
            while (r.next()) {
                out.println("PKGPROC " + p + " -> " + r.getString(1) + "." + r.getString(2) + "." + r.getString(3));
                f = true;
            }
            if (!f) out.println("PKGPROC " + p + " -> ABSENT");
        }

        out.println("--- INVALID objects ---");
        ResultSet r2 = c.createStatement().executeQuery(
            "SELECT object_name, object_type FROM user_objects WHERE status='INVALID' ORDER BY object_name");
        while (r2.next()) out.println("INVALID " + r2.getString(2) + " " + r2.getString(1));

        out.println("--- fixture column widths (9e7 fit check) ---");
        for (String[] spec : new String[][]{{"TB91","ATB910"},{"TB91","ATB900"},{"TB91","ATB91Z"},
                {"TB90","ATB900"},{"TD04","ATD040"},{"TD04","ATD043"},{"TC90","ATC900"}}) {
            PreparedStatement q = c.prepareStatement(
                "SELECT data_type, data_length, data_precision, data_scale FROM user_tab_columns WHERE table_name=? AND column_name=?");
            q.setString(1, spec[0]); q.setString(2, spec[1]);
            ResultSet r = q.executeQuery();
            out.println("COL " + spec[0] + "." + spec[1] + " -> " + (r.next()
                ? r.getString(1) + " len=" + r.getString(2) + " prec=" + r.getString(3) + " scale=" + r.getString(4) : "ABSENT"));
        }
        out.close(); c.close();
        System.out.println("done");
    }
}
