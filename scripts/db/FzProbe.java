import java.sql.*;
/** 180 批 M23/M24/M25 甄别探针: PKG_RCPQ_FZ 铁律1 证据(user_objects.status+user_errors)
 *  + PRC_PASS_JS/PRC_CHANGE_BASE 活调运行时一证(隔离键2099, 末尾 rollback)。
 *  ⚠ 时变快照警示(回执182 验收通报, 指导方 16:48 复跑实测): 备份库 user_objects.status/
 *  user_errors 系时变态——夜导入假快照+spec 懒自愈(半小时后 VALID)+列漂移根因逐夜不定
 *  (PLS-00201 视图族→ORA-00904 "ATC930"@:2288)。依赖其编译态的结论须**先跑本探针
 *  (reapply)再采信**, 不引用历史快照; 活调 ORA-04063/06508(body 真编译失败)双方复跑一致,
 *  仍是最稳锚。PKG_RCPQ_FZ 本尊入"真编译失败(列漂移族)"名单(此前仅 PKG_RCPQ_FZ_新结算)。 */
public class FzProbe {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv("ORA_PASS"));
        ResultSet r = c.createStatement().executeQuery(
            "SELECT object_type, status, TO_CHAR(last_ddl_time,'yyyy-mm-dd hh24:mi') FROM user_objects WHERE object_name='PKG_RCPQ_FZ' ORDER BY object_type");
        while (r.next()) System.out.println("STATUS|" + r.getString(1) + "|" + r.getString(2) + "|" + r.getString(3));
        ResultSet r3 = c.createStatement().executeQuery("SELECT COUNT(*) FROM user_errors WHERE name='PKG_RCPQ_FZ'");
        r3.next(); System.out.println("ERR_COUNT|" + r3.getInt(1));
        ResultSet r2 = c.createStatement().executeQuery(
            "SELECT line, position, text FROM user_errors WHERE name='PKG_RCPQ_FZ' ORDER BY sequence");
        int n = 0;
        while (r2.next() && n < 12) { System.out.println("ERR|line " + r2.getInt(1) + ":" + r2.getInt(2) + "|" + r2.getString(3).trim()); n++; }
        try {
            CallableStatement cs = c.prepareCall("{call PKG_RCPQ_FZ.PRC_PASS_JS(?,?,?,?)}");
            cs.setString(1, "20997999901"); cs.setString(2, "3");
            cs.registerOutParameter(3, Types.NUMERIC); cs.registerOutParameter(4, Types.VARCHAR);
            cs.execute();
            System.out.println("PASS_JS_CALL|appCode=" + cs.getInt(3) + "|errMsg=" + cs.getString(4));
        } catch (SQLException e) {
            String m = e.getMessage() == null ? "" : e.getMessage().replace('\n', ' ');
            System.out.println("PASS_JS_CALL|SQLERR=" + m.substring(0, Math.min(240, m.length())));
        }
        try {
            CallableStatement cs = c.prepareCall("{call PKG_RCPQ_FZ.PRC_CHANGE_BASE(?,?,?,?,?,?,?,?,?,?)}");
            cs.setString(1, "2099"); cs.setString(2, "202601"); cs.setString(3, "probe"); cs.setString(4, "probe");
            cs.setString(5, "probe"); cs.setString(6, "probe"); cs.setString(7, "probe");
            cs.registerOutParameter(8, Types.VARCHAR); cs.registerOutParameter(9, Types.NUMERIC); cs.registerOutParameter(10, Types.VARCHAR);
            cs.execute();
            System.out.println("CHANGE_BASE_CALL|PRM_NUM=" + cs.getString(8) + "|appCode=" + cs.getInt(9) + "|errMsg=" + cs.getString(10));
        } catch (SQLException e) {
            String m = e.getMessage() == null ? "" : e.getMessage().replace('\n', ' ');
            System.out.println("CHANGE_BASE_CALL|SQLERR=" + m.substring(0, Math.min(240, m.length())));
        }
        c.rollback(); c.close();
        System.out.println("DONE(rolled back)");
    }
}
