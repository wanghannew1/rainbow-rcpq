import java.sql.*;
import java.io.*;

/** 桥单 20261130-060 B6-2 旧侧实弹探针 I(RCPQ_TEST 场): PKG_工资发放 六件+PKG_人才派遣公共.PRC_计算平均工资。
 *  人 A=工资探针员(20990983)/B=工资探针员B(20990984); tb93@20990871(atb90y=1)/ab01@20990868;
 *  tc90@20990882(atb90r=3, aae00p=1, atc90b=2098-06-15, atc90i=2099-06-10);
 *  tc93 工资五行(A, 209901..209905, aae214=1, aa=3000..3400, c=aa-200)+基行 B(20990881@209904);
 *  tc95_bp 批次 20990931(表头 a1 基本工资/a2 年终奖/a3 累计计税年月/a4 津贴; 数据行 B)。
 *  单事务 ROLLBACK 零残留。用法: java SupWageOld → work/bc62_wage_old.txt */
public class SupWageOld {
    static Connection c;
    static PrintWriter out;
    static String USER;

    static void p(String s) { out.println(s); System.out.println(s); }
    static void exec(String sql) throws Exception {
        try { c.createStatement().execute(sql); }
        catch (SQLException e) { p("EXEC-ERR: " + sql.substring(0, Math.min(70, sql.length())) + " → " + e.getMessage().split("\n")[0]); }
    }
    static String one(String q) throws Exception { ResultSet r = c.createStatement().executeQuery(q); r.next(); return r.getString(1); }

    /** 2-OUT 版(code, msg) */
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

    /** 3-OUT 版(out1 任意, code, msg) — 修改工资细项模板 */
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
        p("PROC " + name.substring(name.lastIndexOf('.') + 1) + " => flag=" + r[0] + " code=" + r[1] + " msg=" + r[2]);
        cs.close();
        return r;
    }

    /** 计算补偿金: 3 IN + 9 OUT(atb90y,atd044,atd041,atd04a,atd045,atd042,atd043,atd04b,apcode) + errmsg */
    static void procBuchang(String atc900, String atb930, String atd049) throws Exception {
        CallableStatement cs = c.prepareCall("{call PKG_工资发放.PRC_计算补偿金(?,?,?,?,?,?,?,?,?,?,?,?,?)}");
        cs.setString(1, atc900); cs.setString(2, atb930); cs.setString(3, atd049);
        String[] types = {"VARCHAR", "VARCHAR", "NUM", "NUM", "NUM", "NUM", "NUM", "VARCHAR", "NUM", "VARCHAR"};
        String[] names = {"atb90y", "atd044", "atd041", "atd04a", "atd045", "atd042", "atd043", "atd04b", "code", "msg"};
        for (int i = 4; i <= 13; i++) {
            cs.registerOutParameter(i, types[i - 4].equals("NUM") ? Types.NUMERIC : Types.VARCHAR);
        }
        cs.execute();
        StringBuilder sb = new StringBuilder("PROC 计算补偿金(" + atd049 + ")");
        for (int i = 4; i <= 13; i++) sb.append(" " + names[i - 4] + "=" + cs.getString(i));
        p(sb.toString());
        cs.close();
    }

    static void dump(String label, String sql) throws Exception {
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
    }

    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "rcpq_test"), System.getenv("ORA_PASS"));
        c.setAutoCommit(false);
        out = new PrintWriter(new OutputStreamWriter(new FileOutputStream("work/bc62_wage_old.txt"), "UTF-8"));
        try { run(); } catch (Exception e) { p("PROBE-ABORT: " + e); e.printStackTrace(out); }
        finally { p("== ROLLBACK =="); c.rollback(); c.close(); out.close(); }
    }

    static void run() throws Exception {
        USER = one("SELECT aae011 FROM sys_org_user_unit WHERE ROWNUM=1");
        p("probe-user=" + USER);
        // ---- 夹具 ----
        exec("INSERT INTO tb93 (atb930, atb900, atb931, aab001, atb90y) VALUES (20990871, 20990852, '工资探针单元', 20990868, '1')");
        exec("INSERT INTO ab01 (aab001, aaa030, aaa031, aab004) VALUES (20990868, 999001, '工资探针户头', '探针单位')");
        exec("INSERT INTO tb90 (atb900, atb90r, aae100, aab001) VALUES (20990852, '3', '1', 20990868)");
        exec("INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20990983, '22018319990101995', '工资探针员')");
        exec("INSERT INTO ac01 (aac001, aac002, aac003) VALUES (20990984, '22018319990101999', '工资探针员B')");
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aab001, aab004, aac001, aac003, aac002, aae00p, aae002, atc90za) VALUES (20990884, 20990852, '3', 20990871, 20990868, '探针单位', 20990984, '工资探针员B', '22018319990101999', '1', 209901, '0')");
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, atc90b, atc90i, aae002, atc90za, atb90a, atb90b, aaa407, aab001, aab004)" +
            " VALUES (20990882, 20990852, '3', 20990871, 20990983, '工资探针员', '22018319990101995', '1', TO_DATE('2098-06-15','yyyy-mm-dd'), TO_DATE('2099-06-10','yyyy-mm-dd'), 209901, '0', 50, 20, '0', 20990868, '探针单位')");
        int[] months = {1, 2, 3, 5, 6};
        for (int i : months) {
            exec("INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93aa, atc93c, atc93x, atc93k, atc93w4, atc93w21, atc93w33, caa002, atc93p, atc93g)" +
                " VALUES (2099008" + i + ", 20990882, 20990852, 20990871, '工资探针单元', 20990" + i + ", 20990" + i + ", 1, 20990983, '工资探针员', '22018319990101995', 20990868, '探针单位', 20990" + i + ", 20990" + i + ", '1', " + (2900 + i * 100) + ", " + (2900 + i * 100 - 200) + ", " + (2900 + i * 100) + ", 0, 0, 0, 0, 100, '1', '1')");
        }
        exec("INSERT INTO tc93 (atc930, atc900, atb900, atb930, atb931, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93aa, atc93c, atc93x, atc93p, atc93g, aae211, aae217)" +
            " VALUES (20990881, 20990882, 20990852, 20990871, '工资探针单元', 209904, 209904, 1, 20990984, '工资探针员B', '22018319990101999', 20990868, '探针单位', 209904, 209904, '0', 0, 0, 0, '1', '0', '旧经办', '旧机构')");
        exec("INSERT INTO tc95_bp (id, ace100, aac003, a1, a2, a3, a4, ace10a)" +
            " VALUES (20990931, 20990931, '姓名', '基本工资', '年终奖', '累计计税年月', '津贴', NULL)");
        exec("INSERT INTO tc95_bp (id, ace100, aac003, aac002, a1, a2, a3, a4, a40, a51)" +
            " VALUES (20990932, 20990931, '工资探针员B', '22018319990101999', '5000', '1000', '209904', '300', 'x', 'y')");
        exec("INSERT INTO aa90 (aaa900, aaa901, aaa902, acb208, atb930, atb900) VALUES (20990999, '1', '探针细项', '0', 20990871, 20990852)");
        exec("INSERT INTO tc94 (atc940, aaa900, aaa901, aaa902, atc941, atb930) VALUES (20990999, 20990999, '1', '探针细项', 0, 20990871)");

        dump("fixture.tc93", "SELECT atc930, atc900, aac003, aae001, aae002, aae214, atc93aa, atc93c FROM tc93 WHERE atb930=20990871 ORDER BY atc930");
        p("UK_TC93_PART=" + one("SELECT listagg(column_name,',') WITHIN GROUP (ORDER BY column_position) FROM user_ind_columns WHERE index_name='UK_TC93_PART'"));

        // ---- 1 TC93_PASS 正常 + 错误分支 ----
        exec("UPDATE tc93 SET atc93p='1', aae211='旧', aae217='旧2', aae219='旧3', aae220='旧4', aae222='旧5' WHERE atc930=20990081");
        proc("PKG_工资发放.PRC_TC93_PASS", 7, new String[]{"20990081", "209904", USER, "10101", "探针经办", "探针机构", "220100"});
        dump("tc93pass", "SELECT atc930, atc93p, aae211, aae217, TO_CHAR(aae236,'yyyy-mm-dd') d236, aae219, aae220, aae222 FROM tc93 WHERE atc930=20990081");
        try { proc("PKG_工资发放.PRC_TC93_PASS", 7, new String[]{"20999999", "209904", USER, "1", "1", "1", "1"}); }
        catch (SQLException e) { p("TC93_PASS 未知键 → 未捕获面: " + e.getMessage().split("\n")[0]); }

        // ---- 2 计算补偿金 正常 + 查无 tb93 ----
        procBuchang("20990882", "20990871", "1");
        procBuchang("20990882", "20999999", "1");

        // ---- 3 工资导入提交 ----
        proc("PKG_工资发放.PRC_工资导入提交", 5, new String[]{"20990931", "20990871", "209904", "1", USER});
        dump("import.title", "SELECT id, ace10a, ace10b FROM tc95_bp WHERE id=20990931");
        dump("import.row", "SELECT id, ace10a, ace10b FROM tc95_bp WHERE id=20990932");
        dump("import.tc93", "SELECT atc930, aac003, aac002, aae002, atc93x, atc93k, atc93w12, atc93w36, aae214, atc93p FROM tc93 WHERE aac003='工资探针员B' AND atc931=209904");

        // ---- 4 按单位计算平均工资 ----
        proc("PKG_工资发放.PRC_按单位计算平均工资", 5, new String[]{"20990871", "209901", "209905", "2", "0"});
        dump("pjgz.dw", "SELECT atb930, aac003, dbegin, dend, gzze, gzys, pjgz FROM tc93_pjgz WHERE atb930=20990871 ORDER BY aac003");

        // ---- 5 修改工资细项模板 有行/无行 ----
        proc3("PKG_工资发放.PRC_修改工资细项模板", 4, new String[]{"20990871", "209902", "209902", "1"});
        proc3("PKG_工资发放.PRC_修改工资细项模板", 4, new String[]{"20990871", "209912", "209912", "9"});

        // ---- 6 工资花名册前台 正常 + 阻断 ----
        proc("PKG_工资发放.PRC_工资花名册前台", 3, new String[]{"20990871", "209904", USER});
        dump("qiantai", "SELECT checkid, atb930, aac003, atc931, atc937, atb90r FROM tc93_check WHERE atb930=20990871 ORDER BY checkid");
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aab001, aac001, aac003, aac002) VALUES (20990883, 20990852, '2', 20990871, 20990868, 20990984, '工资探针员B', '22018319990101999')");
        proc("PKG_工资发放.PRC_工资花名册前台", 3, new String[]{"20990871", "209904", USER});
        exec("DELETE FROM tc90 WHERE atc900=20990883");

        dump("calc.avg", "SELECT SUM(ATC93AA) + NVL(SUM(NVL(ATC9AAB,0)),0) - NVL(SUM(ATC93W4),0) - NVL(SUM(ATC93W21),0) - NVL(SUM(ATC93W33),0) s, COUNT(DISTINCT AAE002) y FROM V_TC93_TC9AA WHERE AAE002 >= '209901' AND AAE002 <= '209905' AND AAC003='工资探针员' AND AAC002='22018319990101995'");
        dump("calc.avg2", "SELECT SUM(ATC93AA) s, COUNT(DISTINCT AAE002) y FROM V_TC93_TC9AA WHERE AAE002 >= TO_NUMBER('209901') AND AAE002 <= TO_NUMBER('209905') AND AAC003='工资探针员' AND AAC002='22018319990101995'");
        dump("view.rows", "SELECT aae002, atc93aa, atc93c, atc9aab, lx FROM v_tc93_tc9aa WHERE aac003='工资探针员' AND aac002='22018319990101995' ORDER BY aae002");

        // ---- 7 计算平均工资(派遣公共) ----
        try {
            CallableStatement cs = c.prepareCall("{call PKG_人才派遣公共.PRC_计算平均工资(?,?,?,?,?,?,?,?)}");
            cs.setString(1, "工资探针员"); cs.setString(2, "22018319990101995");
            cs.setString(3, "209901"); cs.setString(4, "209905"); cs.setString(5, "1");
            cs.registerOutParameter(6, Types.VARCHAR);
            cs.registerOutParameter(7, Types.NUMERIC);
            cs.registerOutParameter(8, Types.VARCHAR);
            cs.execute();
            p("PROC 计算平均工资 => pjgz=" + cs.getString(6) + " code=" + cs.getString(7) + " msg=" + cs.getString(8));
            cs.close();
        } catch (SQLException e) { p("计算平均工资 ERR: " + e.getMessage().split("\n")[0]); }

        // ---- 8 TC93_PASS 多令牌共享变量面(首错后续行) ----
        exec("UPDATE tc93 SET atc93p='1' WHERE atc930=20990082");
        proc("PKG_工资发放.PRC_TC93_PASS", 7, new String[]{"20990082,20990083", "209904", USER, "1", "1", "1", "1"});
        dump("tc93pass2", "SELECT atc930, atc93p FROM tc93 WHERE atc930 IN (20990082,20990083) ORDER BY 1");
        p("== DONE ==");
    }
}
