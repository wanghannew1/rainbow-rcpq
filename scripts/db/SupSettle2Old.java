import java.sql.*;
import java.io.*;

/** 桥单 20261130-060 B6-2 旧侧实弹探针 II(RCPQ_TEST 场): PKG_费用结算 六件+PKG_RCPQ_FZ 四件
 *  (PASS_JS/CONFIRM_TJ02/CREATE_CS/CHANGE_BASE+GENERATE_TFMX)+PKG_财务 两件+
 *  PKG_RCPQ_FZ_新结算.PRC_SALARYCOMPUTE。
 *  夹具: tb93@20990872(atb900=20990852)/tb90@20990852/ab01@20990868/人 A(20990983)/B(20990984)/
 *  C=历史补退员(tc07_bp 造); tc90 A@20990882(aae00p=1,atc90r=3,atb90r=3,atc90za=0)/
 *  tc93 结算行 20990091@209901(未确认,atc93g=0)/确认行 20990092+20990093@209902(aae214=1,
 *  bbb002=IC0001, 行92 bbb001=NULL, 行93 bbb001=ICBC0001)/tj02 汇总(atc930=0)+
 *  明细(atc930=20990091)/tc07 三行(30/30/10)/tc07_bp 未匹配行@ace100=20990941/tb96@20990951/
 *  tb93_cbj@2099/ac10@20990981/tc8u_cs 差值池@20990991/tc31 调整@20990995。
 *  单事务 ROLLBACK 零残留。用法: java SupSettle2Old → work/bc62_settle_old.txt */
public class SupSettle2Old {
    static Connection c;
    static PrintWriter out;
    static String USER;

    static void p(String s) { out.println(s); System.out.println(s); }
    static void exec(String sql) throws Exception {
        try { c.createStatement().execute(sql); }
        catch (SQLException e) { p("EXEC-ERR: " + sql.substring(0, Math.min(70, sql.length())) + " → " + e.getMessage().split("\n")[0]); }
    }
    static String one(String q) throws Exception { ResultSet r = c.createStatement().executeQuery(q); r.next(); return r.getString(1); }

    /** 2-OUT 版(code, msg) — ins.length 必须恰等于 nIn */
    static String[] proc(String name, int nIn, String[] ins) throws Exception {
        StringBuilder ph = new StringBuilder();
        for (int i = 0; i < nIn; i++) ph.append("?,");
        ph.append("?,?");
        CallableStatement cs = c.prepareCall("{call " + name + "(" + ph + ")}");
        for (int i = 0; i < ins.length; i++) cs.setString(i + 1, ins[i]);
        cs.registerOutParameter(nIn + 1, Types.NUMERIC);
        cs.registerOutParameter(nIn + 2, Types.VARCHAR);
        cs.execute();
        String[] r = { cs.getString(nIn + 1), cs.getString(nIn + 2) };
        p("PROC " + name.substring(name.lastIndexOf('.') + 1) + " => code=" + r[0] + " msg=" + r[1]);
        cs.close();
        return r;
    }

    /** 3-OUT 版(out1, code, msg) — CHANGE_BASE: out1=调整月数 VARCHAR */
    static String[] proc3(String name, int nIn, String[] ins) throws Exception {
        StringBuilder ph = new StringBuilder();
        for (int i = 0; i < nIn; i++) ph.append("?,");
        ph.append("?,?,?");
        CallableStatement cs = c.prepareCall("{call " + name + "(" + ph + ")}");
        for (int i = 0; i < ins.length; i++) cs.setString(i + 1, ins[i]);
        cs.registerOutParameter(nIn + 1, Types.VARCHAR);
        cs.registerOutParameter(nIn + 2, Types.NUMERIC);
        cs.registerOutParameter(nIn + 3, Types.VARCHAR);
        cs.execute();
        String[] r = { cs.getString(nIn + 1), cs.getString(nIn + 2), cs.getString(nIn + 3) };
        p("PROC " + name.substring(name.lastIndexOf('.') + 1) + " => out1=" + r[0] + " code=" + r[1] + " msg=" + r[2]);
        cs.close();
        return r;
    }

    /** CREATE_CS: 6 IN + OUT1=PRM_ID NUMBER + code/msg */
    static String[] procCs(String name, String[] ins) throws Exception {
        CallableStatement cs = c.prepareCall("{call " + name + "(?,?,?,?,?,?,?,?,?)}");
        for (int i = 0; i < 6; i++) cs.setString(i + 1, ins[i]);
        cs.registerOutParameter(7, Types.NUMERIC);
        cs.registerOutParameter(8, Types.NUMERIC);
        cs.registerOutParameter(9, Types.VARCHAR);
        cs.execute();
        String[] r = { cs.getString(7), cs.getString(8), cs.getString(9) };
        p("PROC CREATE_CS => id=" + r[0] + " code=" + r[1] + " msg=" + r[2]);
        cs.close();
        return r;
    }

    static void dump(String label, String sql) throws Exception {
        try {
            ResultSet r = c.createStatement().executeQuery(sql);
            ResultSetMetaData m = r.getMetaData();
            int n = 0;
            while (r.next()) {
                n++;
                StringBuilder sb = new StringBuilder("[" + label + "#" + n + "] ");
                for (int i = 1; i <= m.getColumnCount(); i++) {
                    String v = r.getString(i);
                    if (v != null) sb.append(m.getColumnName(i).toLowerCase()).append("=").append(v).append(" ");
                }
                p(sb.toString().trim());
            }
            p("[" + label + "] ROWS=" + n);
        } catch (SQLException e) { p("DUMP-ERR " + label + ": " + e.getMessage().split("\n")[0]); }
    }

    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "rcpq_test"), System.getenv("ORA_PASS"));
        c.setAutoCommit(false);
        out = new PrintWriter(new OutputStreamWriter(new FileOutputStream("work/bc62_settle_old.txt"), "UTF-8"));
        try { run(); } catch (Exception e) { p("PROBE-ABORT: " + e); e.printStackTrace(out); }
        finally { p("== ROLLBACK =="); c.rollback(); c.close(); out.close(); }
    }

    static void run() throws Exception {
        USER = one("SELECT aae011 FROM sys_org_user_unit WHERE ROWNUM=1");
        p("probe-user=" + USER);
        // ---- 夹具 ----
        exec("INSERT INTO tb93 (atb930, atb900, atb931, aab001, atb90y, atb93u) VALUES (20990872, 20990852, '结算探针单元', 20990868, '1', 5)");
        exec("INSERT INTO ab01 (aab001, aaa030, aaa031, aab004) VALUES (20990868, 999001, '结算探针户头', '探针单位')");
        exec("INSERT INTO tb90 (atb900, atb90r, aae100, aab001, atb90a, atb90b) VALUES (20990852, '3', '1', 20990868, 50, 20)");
        exec("INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20990983, '22018319990101995', '工资探针员')");
        exec("INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20990984, '22018319990101999', '工资探针员B')");
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atc90r, atb930, aac001, aac003, aac002, aae00p, aae002, atc90za, atb90a, atb90b, aaa407, aab001, aab004, atc90g, aac008, aaa110, bbb002, bbb001)" +
            " VALUES (20990882, 20990852, '3', '3', 20990872, 20990983, '工资探针员', '22018319990101995', '1', 209901, '0', 50, 20, '0', 20990868, '探针单位', '1', '01', '22010299', 'IC0001', NULL)");
        // 第二合同(行93 载体, 银行 CCB): UK_TC93_PART=(atc931,atb930,atc937,atc900) 同月两行须两约
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atc90r, atb930, aac001, aac003, aac002, aae00p, aae002, atc90za, atb90a, atb90b, aaa407, aab001, aab004, atc90g, aac008, aaa110, bbb002, bbb001)" +
            " VALUES (20990883, 20990852, '3', '3', 20990872, 20990983, '工资探针员', '22018319990101995', '1', 209901, '0', 50, 20, '0', 20990868, '探针单位', '1', '01', '22010299', 'CC0001', 'CC0001')");
        // tc93 结算行(未确认, atc93g=0) + 确认行两行@209902(bbb002=IC0001; 行92 bbb001=NULL)
        exec("INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93aa, atc936, atc93ab, atc9p3, atc93d, atc93c, atc93s, atc93ac, atc93ad, atc93e, atc93m, atb90a, bba200, baa200, bba300, baa300, atc93ba, atc93bb, atc93bc, atc93bd, atc93be, atc93bg, baa001, baa002, baa003, caa001, caa002, atb90t, bba001, bba002, bba003, bba004, bba005, aaa301, aaa302, aaa303, atc93y1, atc93y2, atc93y3, atc93w, atc93g, atc93p, aae013)" +
            " VALUES (20990091, 20990882, 20990852, 20990872, '结算探针单元', 209901, 209901, '1', 20990983, '工资探针员', '22018319990101995', 20990868, '探针单位', 209901, 209901, '0', 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 10, 5, 3, 2, 1, 4, 50, 40, 30, 200, 150, 0, 100, 80, 60, 40, 20, 3000, 2800, 2600, 1, 2, 3, NULL, '0', '1', NULL)");
        exec("INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93c, atc93d, atc93x, atc93k, atc93w, atc93g, bbb002, bbb001, atb90a)" +
            " VALUES (20990092, 20990882, 20990852, 20990872, '结算探针单元', 209902, 209902, '1', 20990983, '工资探针员', '22018319990101995', 20990868, '探针单位', 209902, 209902, '1', 2800, 30, 3000, 0, NULL, '1', 'IC0001', NULL, 45)");
        exec("INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93c, atc93d, atc93x, atc93k, atc93w, atc93g, bbb002, bbb001, atb90a)" +
            " VALUES (20990093, 20990883, 20990852, 20990872, '结算探针单元', 209902, 209902, '1', 20990983, '工资探针员', '22018319990101995', 20990868, '探针单位', 209902, 209902, '1', 2750, 25, 2950, 0, NULL, '1', 'CC0001', 'CC0001', 45)");
        // tj02 汇总行(atc930=0) + 明细行
        exec("INSERT INTO tj02 (atc930, atb930, atb931, atc931, atc932, atc937, aae002, islock, atj02e, tj02lb, atj022, caa001, caa002, bba000, baa000, bba100, baa100, caa101, caa102, atb90z, atj028, atc9p5, atj029, atj025, atj023, atj024, atj026, atj027, atc93s, aab004)" +
            " VALUES (0, 20990872, '结算探针单元', 209902, 209902, '1', 209902, '0', '0', '1', 1000, 200, 150, 800, 600, 70, 60, 50, 40, 30, 50, 10, 1000, 900, 500, 400, 20, 10, 5, '探针单位')");
        exec("INSERT INTO tj02 (atc930, atb930, atb931, atc931, atc932, atc937, aae002, islock, atj02e, tj02lb, atj022, caa001, caa002, bba000, baa000, bba100, baa100, caa101, caa102, atb90z, atj028, atc9p5, atj029, atj025, atj023, atj024, atj026, atj027, atc93s, aab004, aac001, aac003, aac002, atc933)" +
            " VALUES (20990091, 20990872, '结算探针单元', 209902, 209902, '1', 209902, '1', '0', '1', 1200, 200, 150, 800, 600, 70, 60, 50, 40, 30, 45, 10, 1210, 910, 510, 410, 20, 10, 5, '探针单位', 20990983, '工资探针员', '22018319990101995', 1200)");
        // tc07 三行(批量不予补退) + tc07_bp(增加历史合同)
        exec("INSERT INTO tc07 (atc070, atc900, aae003, atc072, datasource, aae002, atb930, atc07z, bba200) VALUES (20990961, 20990882, 209901, '1', '30', 209901, 20990872, '0', 100)");
        exec("INSERT INTO tc07 (atc070, atc900, aae003, atc072, datasource, aae002, atb930, atc07z, bba200) VALUES (20990962, 20990882, 209902, '2', '30', 209901, 20990872, '0', 80)");
        exec("INSERT INTO tc07 (atc070, atc900, aae003, atc072, datasource, aae002, atb930, atc07z, bba200) VALUES (20990963, 20990882, 209903, '3', '10', 209901, 20990872, '9', 60)");
        exec("INSERT INTO tc07_bp (id, ace100, aac003, aac002, atb930, aae002, ace10a, ace10b, bba200)" +
            " VALUES (20990971, 20990941, '历史补退员', '22018319990101997', 20990872, 209901, '2', '未匹配到合同|', 100)");
        exec("INSERT INTO tb96 (atb960, atc937, aae002, atb930, atb931, aaa030, aaa031, aab001, aab004, atb96y)" +
            " VALUES (20990951, '1', 209902, 20990872, '结算探针单元', 999001, '结算探针户头', 20990868, '探针单位', '0')");
        exec("INSERT INTO tb93_cbj (id, aae001, atb930, atb90z_1, atb90z_2) VALUES (20990992, '2099', 20990872, 100, 50)");
        exec("INSERT INTO ac10 (id, atc900, aac101, atc9t4, aac103, aac104, aac105, aae001, aae002, atc9en, aac109)" +
            " VALUES (20990981, 20990882, '2', '2', '0', '1', '1', 209901, 209901, '3', '2')");
        exec("INSERT INTO tc8u_cs (id, atb930, atb931, aab001, aab004, aae002, month_beg, month_end, flag, jinesum, atb90z, atj029, atc8u7, atc8u9, bba001)" +
            " VALUES (20990991, 20990872, '结算探针单元', 20990868, '探针单位', 209902, 209901, 209912, '1', 0, 0, 0, '0', '01', 999)");
        exec("INSERT INTO tc31 (atc310, aac002, aac003, aae001, aae100, atc311)" +
            " VALUES (20990995, '22018319990101995', '工资探针员', 209901, '0', 77)");

        // ==== A. 批量不予补退(flag 1/2/3 + 门) ====
        p("== 批量不予补退 ==");
        proc("PKG_费用结算.PRC_批量不予补退", 3, new String[]{"20990872", "209901", "1"});
        dump("bj.1", "SELECT atc070, atc07z FROM tc07 WHERE atc070 IN (20990961,20990962,20990963) ORDER BY 1");
        proc("PKG_费用结算.PRC_批量不予补退", 3, new String[]{"20990872", "209901", "2"});
        dump("bj.2", "SELECT atc070, atc07z FROM tc07 WHERE atc070 IN (20990961,20990962) ORDER BY 1");
        proc("PKG_费用结算.PRC_批量不予补退", 3, new String[]{"20990872", "209901", "3"});
        dump("bj.3", "SELECT atc070 FROM tc07 WHERE atc070=20990963");
        // 门: 确认月拒绝(把结算行置确认态)
        exec("UPDATE tc93 SET aae214='1' WHERE atc930=20990091");
        proc("PKG_费用结算.PRC_批量不予补退", 3, new String[]{"20990872", "209901", "1"});
        exec("UPDATE tc93 SET aae214='0' WHERE atc930=20990091");

        // ==== B. 单笔重新结算(正常 + 已确认门) ====
        p("== 单笔重新结算 ==");
        proc("PKG_费用结算.PRC_单笔重新结算", 1, new String[]{"20990091"});
        dump("db.tc93", "SELECT atc93aa, atc936, atc93ab, atc9p3, atc93d, atc93c, atc93s, atc93ac, atc93ad, atc93e, atc93m, atb90a, bba200, baa200, bba300, baa300, atc93ba, atc93bb, atc93bc, atc93bd, atc93be, atc93bg, atc93bf, atc93y1, atc93y2, atc93y3, atc93yz, atc93z1, atc93z2, atc93z3, atc93x1, atc93x3, atc93x5, atc93bh, atc93ag, aaa301, aaa302, aaa303, bba001, bba002, bba003, bba004, bba005, caa001, caa002, baa001, baa002, baa003, atb90t, atb90z, atc301, atc302, atc303, atc304, atc305, atc306, atc93w1, atc93w12, atc93w23, atc93w, aae013, atc93p, atc93g, aae114, aae214, keys_1, keys_2, aab004_1, atc908 FROM tc93 WHERE atc930=20990091");
        exec("UPDATE tc93 SET aae214='1' WHERE atc930=20990092");
        proc("PKG_费用结算.PRC_单笔重新结算", 1, new String[]{"20990092"});
        // 行92 保持 aae214='1'(旧侧门测拒绝后不复位, 供后续件正向面)

        // ==== C. 生成可结算单元 + 更新工资发放年月(需 tc8m 在场) + 已提交门 ====
        p("== 生成可结算单元 ==");
        proc("PKG_费用结算.PRC_生成可结算单元", 5, new String[]{"209902", "20990872", "1", "209903", USER});
        dump("kj.tc8m", "SELECT atc8m0, atb930, atb931, aaa030, aaa031, aab001, aab004, bbb002, atc8m1, atc8m2, isempty, atc931, atc937, atc8g7, atc8m3, atc8m4, atc8m5, aae011 FROM tc8m WHERE atb930=20990872");
        p("== 更新工资发放年月 ==");
        proc("PKG_费用结算.PRC_更新工资发放年月", 5, new String[]{"209902", "20990872", "1", "209904", USER});
        dump("gx.tc93", "SELECT atc930, aae001 FROM tc93 WHERE atc930 IN (20990092,20990093)");
        dump("gx.tc8m", "SELECT atc8g7 FROM tc8m WHERE atb930=20990872");
        proc("PKG_费用结算.PRC_更新工资发放年月", 5, new String[]{"209902", "20990872", "1", "209905", USER});
        exec("UPDATE tc8m SET atc8g7=209903 WHERE atb930=20990872");
        exec("UPDATE tc93 SET aae001=209902 WHERE atc930 IN (20990092,20990093)");
        p("== 生成可结算单元 门: 已提交财务 ==");
        exec("UPDATE tc8m SET atc8m3='2' WHERE atb930=20990872");
        proc("PKG_费用结算.PRC_生成可结算单元", 5, new String[]{"209902", "20990872", "1", "209903", USER});
        exec("UPDATE tc8m SET atc8m3='0' WHERE atb930=20990872");

        // ==== D. 险金计算器 ====
        p("== 险金计算器 ==");
        proc("PKG_费用结算.PRC_险金计算器", 2, new String[]{"20990872", "209902"});
        dump("xjq.tc01", "SELECT jslb, atc900, atb930, ksny, aaa301, aaa302, aaa303, bba000, baa000, bba200, baa200, atc9eh FROM tc01 WHERE atb930=20990872");

        // ==== E. 增加历史合同 ====
        p("== 增加历史合同 ==");
        proc("PKG_费用结算.PRC_增加历史合同", 3, new String[]{"20990872", "20990941", USER});
        dump("ls.ac01", "SELECT aac001, aac003, aac002 FROM ac01 WHERE aac003='历史补退员'");
        dump("ls.tc90", "SELECT atc900, atb90r, atc90g, aae00p, atb930, aab004, aae013, aae011 FROM tc90 WHERE aae013='因为工资补退增加的历史数据'");
        dump("ls.tc07bp", "SELECT id, ace10a, ace10b FROM tc07_bp WHERE ace100=20990941");

        // ==== F. FZ PASS_JS / CONFIRM_TJ02 确认→撤销 ====
        p("== FZ PASS_JS ==");
        exec("UPDATE ac10 SET aac101='2', atc9t4='2' WHERE id=20990981");
        proc("PKG_RCPQ_FZ.PRC_PASS_JS", 2, new String[]{"20990882", "3"});
        dump("fz.passjs", "SELECT id, atc9t4 FROM ac10 WHERE id=20990981");
        p("== FZ CONFIRM_TJ02 确认 ==");
        proc("PKG_RCPQ_FZ.PRC_CONFIRM_TJ02", 6, new String[]{"20990872", "209902", "1", "209902", "1", USER});
        dump("fz.tj02", "SELECT atc930, islock, aae211, TO_CHAR(aae236,'yyyy-mm-dd') d236 FROM tj02 WHERE atb930=20990872 AND aae002=209902 ORDER BY atc930");
        dump("fz.tc8u", "SELECT atc8u0, atb930, atb931, aab001, aab004, atc931, atc932, atc937, aae002, atj022, caa002, caa001, bba000, baa000, bba100, baa100, caa101, caa102, atb90z, atj028, atc9p5, atj029, atc8u7, atc8u3, atc8u4, atc8u5, atc8u1, atc8u8, atc8u9, aae011 FROM tc8u WHERE atb930=20990872");
        dump("fz.tc8umx", "SELECT atc8u0, fylb, tc8umx01, tc8umx02, tc8umx03, tc8umx04 FROM tc8umx WHERE atc8u0 IN (SELECT atc8u0 FROM tc8u WHERE atb930=20990872) ORDER BY fylb");
        dump("fz.tc8ucs", "SELECT id, jinesum FROM tc8u_cs WHERE id=20990991");
        p("== FZ CONFIRM_TJ02 撤销 ==");
        proc("PKG_RCPQ_FZ.PRC_CONFIRM_TJ02", 6, new String[]{"20990872", "209902", "1", "209902", "2", USER});
        dump("fz2.tj02", "SELECT atc930, islock, aae211 FROM tj02 WHERE atb930=20990872 AND aae002=209902 ORDER BY atc930");
        dump("fz2.tc8u", "SELECT count(*) c FROM tc8u WHERE atb930=20990872");
        dump("fz2.tc8umx", "SELECT count(*) c FROM tc8umx WHERE atc8u0 IN (SELECT atc8u0 FROM tc8u WHERE atb930=20990872)");
        dump("fz2.tc8ucs", "SELECT id, jinesum FROM tc8u_cs WHERE id=20990991");

        // ==== G. FZ CREATE_CS / CHANGE_BASE / GENERATE_TFMX ====
        p("== FZ CREATE_CS ==");
        exec("UPDATE tj02 SET islock='1' WHERE atb930=20990872 AND aae002=209902");
        procCs("PKG_RCPQ_FZ.PRC_CREATE_CS", new String[]{"20990872", "209902", "209901", "209912", USER, "0"});
        dump("cs.tc8ucs", "SELECT id, atb930, month_beg, month_end, aae002, flag, atc933, atj022, baa001, bba001, atb90z, atj028, atj029, atc8u7, atc8u9, jinesum, aae011 FROM tc8u_cs WHERE atb930=20990872 ORDER BY id");
        dump("cs.tj02cs", "SELECT id_cs, atc930, atj025, atj029, atj028, atc933, atj022, baa001, bba001 FROM tj02_cs WHERE atb930=20990872 ORDER BY id");
        p("== FZ CHANGE_BASE / GENERATE_TFMX (整体注释死过程→no-op 面) ==");
        proc3("PKG_RCPQ_FZ.PRC_CHANGE_BASE", 7, new String[]{"20990999", "209901", USER, "10101", "x", "y", "z"});
        proc("PKG_RCPQ_FZ.PRC_GENERATE_TFMX", 7, new String[]{"20990882", USER, "20990999", "209901", "209902", "1", "1"});

        // ==== H. 财务 生成工资(tc8m 在场→DUP-UPDATE 支) / 单笔生成工资(删后→INSERT 支) ====
        p("== 财务 生成工资 ==");
        proc("PKG_财务.PRC_生成工资", 3, new String[]{"20990951", "209903", USER});
        dump("cw.tb96", "SELECT atb960, atb96y FROM tb96 WHERE atb960=20990951");
        dump("cw.tc8m", "SELECT atc8m0, bbb002, atc8m1, atc8m2, isempty, atc931, atc937, atc8g7, atc8m3, atc8m4, atc8m5, aae011 FROM tc8m WHERE atb930=20990872 ORDER BY atc8m0");
        p("== 财务 单笔生成工资(先清 tc8m) ==");
        exec("DELETE FROM tc8m WHERE atb930=20990872");
        exec("UPDATE tb96 SET atb96y='0' WHERE atb960=20990951");
        proc("PKG_财务.PRC_单笔生成工资", 5, new String[]{"209902", "20990872", "1", "209903", USER});
        dump("cw2.tc8m", "SELECT atc8m0, bbb002, atc8m1, atc8m2, isempty, atc8g7, atc8m3 FROM tc8m WHERE atb930=20990872 ORDER BY atc8m0");

        // ==== I. 新结算 SALARYCOMPUTE (GET_PARA 恒 -1 怪癖面: 全算完仍 -1, 调用方回滚) ====
        p("== FZ_新结算 SALARYCOMPUTE ==");
        exec("INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93x, atc933, atc934, atc93k, atc93l, atc93m, atc93y, atc935, atc936, atc93w, atc93g, atc93p)" +
            " VALUES (20990094, 20990882, 20990852, 20990872, '结算探针单元', 209903, 209903, '2', 20990983, '工资探针员', '22018319990101995', 20990868, '探针单位', 209903, 209903, '0', 5000, 200, 100, 500, 0, 0, 0, 0, 0, NULL, '0', '1')");
        proc("PKG_RCPQ_FZ_新结算.PRC_SALARYCOMPUTE", 6, new String[]{"20990852", "20990872", "209903", "2", "209903", USER});
        dump("js.tc93", "SELECT atc930, atc93aa, atc93ab, atc93d, atc93c, atc93s, atc93ac, atc93ad, atc93e, atc93m, atb90a, bba200, baa200, atc93ag, atc93w, aae013, atc93p, atc93g, aae114, aae214, keys_1, keys_2, atb90z FROM tc93 WHERE atc930=20990094");
        dump("js.tc31", "SELECT atc310, aae100 FROM tc31 WHERE atc310=20990995");
        dump("js.tc8s", "SELECT count(*) c FROM tc8s WHERE atb930=20990872");
        p("== DONE ==");
    }
}
