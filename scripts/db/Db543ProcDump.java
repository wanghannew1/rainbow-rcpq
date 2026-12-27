import java.io.*;
import java.sql.*;

/** 单543 考据硬序①: PKG_费用结算.PRC_生成费用清单 真身源 dump(只读·铁律1 必查 status)
 *  凭据 env 必填 fail fast(回执598 整改令恒守·78af2f3 形: 默认值出仓·先于驱动加载)
 *  用法: ORA_USER=xxx ORA_PASS=ccc javac+java → work/ddcp543/pkg_<n>_{spec,body}.sql + status 行
 *  dump 两包: PKG_费用结算(写腿主链) + PKG_RCPQ_FZ(死支申报佐证 PRC_CONFIRM_TJ02)
 */
public class Db543ProcDump {
    public static void main(String[] a) throws Exception {
        String u = System.getenv("ORA_USER"), p = System.getenv("ORA_PASS");
        if (u == null || p == null) throw new IllegalStateException("ORA_USER/ORA_PASS env 必填(凭据不入仓)");
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl", u, p);
        String[] pkgs = { "PKG_费用结算", "PKG_RCPQ_FZ" };
        File dir = new File("work/ddcp543");
        dir.mkdirs();
        for (String pkg : pkgs) {
            // 铁律1: user_objects.status 先行(INVALID 包体=从未编译通过的残骸)
            PreparedStatement st = c.prepareStatement(
                "SELECT OBJECT_NAME, OBJECT_TYPE, STATUS, LAST_DDL_TIME FROM USER_OBJECTS WHERE OBJECT_NAME=?");
            st.setString(1, pkg);
            ResultSet rs = st.executeQuery();
            StringBuilder statusLine = new StringBuilder();
            while (rs.next()) {
                statusLine.append(rs.getString(2)).append("=").append(rs.getString(3))
                          .append(" ddl=").append(rs.getString(4)).append("\n");
            }
            rs.close(); st.close();
            System.out.println("== " + pkg + " STATUS:\n" + statusLine);
            for (String[] tp : new String[][]{{"PACKAGE","spec"},{"PACKAGE BODY","body"}}) {
                PreparedStatement ps = c.prepareStatement(
                    "SELECT LINE, TEXT FROM USER_SOURCE WHERE NAME=? AND TYPE=? ORDER BY LINE");
                ps.setString(1, pkg); ps.setString(2, tp[0]);
                ResultSet r = ps.executeQuery();
                File f = new File(dir, "pkg_" + pkg.replace("PKG_","") + "_" + tp[1] + ".sql");
                int n = 0;
                try (Writer w = new OutputStreamWriter(new FileOutputStream(f), "UTF-8")) {
                    w.write("-- " + pkg + " " + tp[0] + " STATUS:\n-- " + statusLine);
                    while (r.next()) {
                        w.write(String.format("%5d\t%s", r.getInt(1), r.getString(2)));
                        n++;
                    }
                }
                r.close(); ps.close();
                System.out.println(pkg + " " + tp[0] + " lines=" + n + " -> " + f.getPath());
            }
        }
        c.close();
    }
}
