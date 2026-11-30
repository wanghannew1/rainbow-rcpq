import java.sql.*;
import java.io.*;

/** 桥单 20261130-050 旧侧实弹探针(RCPQ_TEST 场, 049 通告: 与夜同步脱钩)。
 *  对象: BC-07 报盘三过程(PRC_税务人员增减/税务薪金报盘/税务一次性奖金报盘)
 *       + BC-12 税收导入比对三过程(导入校验/导入提交/数据比对) — 执行方自采基线(043 范式)。
 *  隔离键 卷50: aab001=20990983/atb930=20990981/atc900=20990805(审3)/20990807(终5)/20990809(纯5),
 *  aac001 同号; 人=报盘探针员A/B卷50(id_full 22018319990101995/22018319990101999);
 *  aa03=1(ab01@349 同户头族), 克隆源 tb93@37510/tc90@14931; 批次 tc93_ssbp ace100=20990931;
 *  隔离年月 2099xx, TC32 反查月=209905。零残留清场。
 *  用法: javac -cp ojdbc14.jar SupBaopanOld.java && java -cp .:ojdbc14.jar SupBaopanOld
 *    → work/bc50_old_probe.txt */
public class SupBaopanOld {
    static Connection c;
    static PrintWriter out;
    static final String A030 = "999001"; // 隔离户头(aaa030 生产 1 会全单元重算 4.7 万行, 卷50 改隔离户头)
    static final long B301 = 20990983L, T930 = 20990981L;
    static final long C90A = 20990805L, C90B = 20990807L, C90C = 20990809L;
    static final String NM_A = "报盘探针员A卷50", NM_B = "报盘探针员B卷50";
    static String ID_A, ID_B;
    static final String YM = "209906", PREV = "209905", YEAR = "2099";
    static final String BATCH = "20990931";

    static void p(String s) { out.println(s); System.out.println(s); }

    static void exec(String sql) throws Exception {
        try { c.createStatement().execute(sql); }
        catch (SQLException e) { p("EXEC-ERR: " + sql.substring(0, Math.min(60, sql.length())) + " → " + e.getMessage().split("\n")[0]); }
    }

    static int proc(String name, String ph, String[] ins) throws Exception {
        CallableStatement cs = c.prepareCall("{call " + name + "(" + ph + ")}");
        for (int i = 0; i < ins.length; i++) cs.setString(i + 1, ins[i]);
        cs.registerOutParameter(ins.length + 1, Types.NUMERIC);
        cs.registerOutParameter(ins.length + 2, Types.VARCHAR);
        cs.execute();
        int code = cs.getInt(ins.length + 1); String msg = cs.getString(ins.length + 2);
        p("PROC " + name.substring(name.lastIndexOf('.') + 1) + " => code=" + code + " msg=" + msg);
        cs.close();
        return code;
    }

    static void dump(String label, String table, String where) throws Exception {
        ResultSet r = c.createStatement().executeQuery("SELECT * FROM " + table + " WHERE " + where + " ORDER BY 1");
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

    static String scalar(String q) throws Exception {
        ResultSet r = c.createStatement().executeQuery(q);
        r.next(); return r.getString(1);
    }

    static void insTc90(long atc900, String aac001, String name, String id, String r5,
                        String aae002v, String aae003v, String atc90c, String atc90i, String bbb002) throws Exception {
        exec("DELETE FROM tc90 WHERE atc900=" + atc900);
        PreparedStatement ps = c.prepareStatement(
            "INSERT INTO tc90 (atc900, aac001, aac003, aac002, aab001, aab004, atb930, atb900, atb90r, " +
            "aae002, aae003, aae00p, atc90c, atc90i, bbb001, bbb002, atc90av, aac004, aac006, aae005) VALUES " +
            "(?,?,?,?,?,'报盘探针单元卷50',?,20990982,?,?,?,?,TO_DATE(?,'yyyy-mm-dd')," +
            (atc90i == null ? "NULL" : "TO_DATE(?,'yyyy-mm-dd')") + ",'01',?, " +
            (atc900 == C90B ? "209908" : "NULL") + ", '1', TO_DATE('1999-01-01','yyyy-mm-dd'), '13000000000')");
        // 列序: ..., bbb001(13), bbb002(14), atc90av(15), aac004(16), aac006(17), aae005(18)
        int i = 1;
        ps.setLong(i++, atc900); ps.setString(i++, aac001); ps.setString(i++, name); ps.setString(i++, id);
        ps.setLong(i++, B301); ps.setLong(i++, T930); ps.setString(i++, r5);
        ps.setString(i++, aae002v); ps.setString(i++, aae003v); ps.setString(i++, "1"); ps.setString(i++, atc90c);
        if (atc90i != null) ps.setString(i++, atc90i);
        ps.setString(i++, bbb002);
        ps.execute(); ps.close();
    }

    static void insTc93(long atc930, long atc900, String name, String id, String aac001, String aae002,
                        String aae214, String atc931, String k, String aa, String be, String bd,
                        String w4, String w21, String b1, String b2, String b3, String ca2, String d93) throws Exception {
        exec("DELETE FROM tc93 WHERE atc930=" + atc930);
        PreparedStatement ps = c.prepareStatement(
            "INSERT INTO tc93 (atc930, atc900, aac003, aac002, aac001, aab001, atb930, atb900, aae002, " +
            "aae214, atc931, atc93k, atc93aa, atc93be, atc93bd, atc93w4, atc93w21, baa001, baa002, " +
            "baa003, caa002, atc93d, aae011) VALUES " +
            "(?,?,?,?,?,?,?,20990982,?,?,?,?,?,?,?,?,?,?,?,?,?,?,'jiaq')");
        int i = 1;
        ps.setLong(i++, atc930); ps.setLong(i++, atc900); ps.setString(i++, name); ps.setString(i++, id);
        ps.setString(i++, aac001); ps.setLong(i++, B301); ps.setLong(i++, T930); ps.setString(i++, aae002);
        ps.setString(i++, aae214); ps.setString(i++, atc931);
        for (String v : new String[]{k, aa, be, bd, w4, w21, b1, b2, b3, ca2, d93}) ps.setString(i++, v);
        ps.execute(); ps.close();
    }

    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            "rcpq_test", "rcpq_test_2026");
        c.setAutoCommit(true);
        out = new PrintWriter(new FileWriter("work/bc50_old_probe.txt"), true);
        p("== SupBaopanOld @ RCPQ_TEST " + new Timestamp(System.currentTimeMillis()) + " ==");
        ID_A = fullId("22018319990101995"); ID_B = fullId("22018319990101999");
        p("ID_A=" + ID_A + " ID_B=" + ID_B);
        ResultSet st = c.createStatement().executeQuery(
            "SELECT status FROM user_objects WHERE object_name='PKG_税务接口' AND object_type='PACKAGE BODY'");
        st.next(); p("PKG_TAX_BODY=" + st.getString(1));
        ResultSet st2 = c.createStatement().executeQuery(
            "SELECT status FROM user_objects WHERE object_name='PKG_税务税收导入' AND object_type='PACKAGE BODY'");
        st2.next(); p("PKG_IMP Body=" + st2.getString(1));

        // ── 预清(隔离键) ──
        exec("DELETE FROM tc30_bp01 WHERE aac003 IN ('" + NM_A + "','" + NM_B + "')");
        exec("DELETE FROM tc30_bp01 WHERE aaa030=" + A030);
        exec("DELETE FROM tc30_bp02 WHERE aaa030=" + A030);
        exec("DELETE FROM tc30_bp03 WHERE aaa030=" + A030);
        exec("DELETE FROM tc93_ssbp WHERE ace100=" + BATCH);
        exec("DELETE FROM tc93_ss WHERE year='" + YEAR + "' AND aac003 IN ('" + NM_A + "','" + NM_B + "')");
        exec("DELETE FROM tc93_db WHERE aae002=" + YEAR + " AND aac003 IN ('" + NM_A + "','" + NM_B + "')");
        exec("DELETE FROM tc93 WHERE atb930=" + T930);
        exec("DELETE FROM tc90 WHERE atb930=" + T930);
        exec("DELETE FROM tc8m WHERE atb930=" + T930);
        exec("DELETE FROM tb93 WHERE atb930=" + T930);
        exec("DELETE FROM ab01 WHERE aab001=" + B301);
        exec("DELETE FROM aa03 WHERE aaa030=" + A030);
        exec("DELETE FROM tc32 WHERE aac001 IN ('" + C90A + "','" + C90B + "','" + C90C + "') AND aae002=" + PREV);

        // ── 夹具 ──
        exec("INSERT INTO ab01 (aab001, aaa030, aaa031) VALUES (20990983, 999001, '报盘探针户头卷50')");
        exec("INSERT INTO aa03 (aaa030, aaa031) VALUES (999001, '报盘探针户头卷50')");
        exec("INSERT INTO tb93 (atb930, atb900, atb931, aab001) SELECT 20990981, 20990982, '报盘探针单元卷50', 20990983 FROM tb93 WHERE atb930=37510");
        insTc90(C90A, String.valueOf(C90A), NM_A, ID_A, "3", "209901", "209901", "2099-01-15", null, "103");
        insTc90(C90B, String.valueOf(C90B), NM_B, ID_B, "5", "209901", "209901", "2099-01-15", "2099-01-15", "103");
        insTc90(C90C, String.valueOf(C90C), NM_A, ID_A, "5", "209901", "209901", "2099-01-15", "2099-01-15", "103");
        // TC93: A-工资行(aae214='1', 209906) A-奖金行(atc931=209906, aae214='0') B-工资行 C-补税行(atc93d)
        insTc93(20990851, C90A, NM_A, ID_A, String.valueOf(C90A), YM, "1", YM,
            "10", "1000", "100", "50", "7", "3", "11", "12", "13", "14", "450");
        insTc93(20990853, C90B, NM_B, ID_B, String.valueOf(C90B), YM, "1", null,
            "0", "800", null, null, null, null, "21", "22", "23", "24", "600");
        // TC8M 工资门槛行(atc8g7=报盘月)
        java.util.Map<String, Object> src = new java.util.HashMap<>();
        {
            ResultSet r = c.createStatement().executeQuery("SELECT * FROM tc8m WHERE ROWNUM=1");
            ResultSetMetaData m = r.getMetaData();
            r.next();
            for (int i = 1; i <= m.getColumnCount(); i++) src.put(m.getColumnName(i).toLowerCase(), r.getObject(i));
        }
        {
            StringBuilder cols = new StringBuilder(), qs = new StringBuilder();
            java.util.List<Object> vals = new java.util.ArrayList<>();
            for (java.util.Map.Entry<String, Object> e : src.entrySet()) {
                if (cols.length() > 0) { cols.append(','); qs.append(','); }
                cols.append(e.getKey()); qs.append('?');
                Object v = e.getValue();
                if (e.getKey().equals("atc8m0")) v = Long.parseLong(scalar("SELECT NVL(MAX(atc8m0),0)+1 FROM tc8m"));
                if (e.getKey().equals("atb930")) v = T930;
                if (e.getKey().equals("atc8g7")) v = Long.parseLong(YM);
                if (e.getKey().equals("aaa030")) v = Long.parseLong(A030);
                if (e.getKey().equals("atc931")) v = Long.parseLong(YM); // 与 tc93.atc931 联接值(月)
                if (e.getKey().equals("aae011")) v = "jiaq";
                vals.add(v);
            }
            PreparedStatement ps = c.prepareStatement("INSERT INTO tc8m (" + cols + ") VALUES (" + qs + ")");
            for (int i = 0; i < vals.size(); i++) ps.setObject(i + 1, vals.get(i));
            ps.execute(); ps.close();
        }
        p("FIXTURE tc8m=" + scalar("SELECT COUNT(*) FROM tc8m WHERE atb930=" + T930));

        // ═══ ① 人员增减(3参 aaa030/aae002/aae011) — 三游标全开 ═══
        int code = proc("PKG_税务接口.PRC_税务人员增减", "?,?,?,?,?",
            new String[]{A030, YM, "jiaq"});
        dump("增减-BP01", "tc30_bp01", "aac003 IN ('" + NM_A + "','" + NM_B + "') AND aae002=" + YM);

        // TC32 反查分支: 置上月'正常'行(人A) → 重跑应排除人A增员游标
        exec("INSERT INTO tc32 (atc320, aae002, aac001, aac002, aac003, ryzt) VALUES (20990999, " + PREV + ", " + C90A + ", '" + ID_A + "', '" + NM_A + "', '正常')");
        code = proc("PKG_税务接口.PRC_税务人员增减", "?,?,?,?,?", new String[]{A030, YM, "jiaq"});
        dump("增减反查-BP01", "tc30_bp01", "aac003 IN ('" + NM_A + "','" + NM_B + "') AND aae002=" + YM);

        // ═══ ② 薪金报盘(3参) — BP02 无守卫 DELETE + 双游标 + ABP000 三值 ═══
        code = proc("PKG_税务接口.PRC_税务薪金报盘", "?,?,?,?,?", new String[]{A030, YM, "jiaq"});
        dump("薪金盘-BP02", "tc30_bp02", "aaa030=" + A030 + " AND aae002=" + YM);

        // ═══ ③ 一次性奖金报盘(3参) — ATC90C∈月 + ATC93K>0 才落 ═══
        exec("UPDATE tc90 SET atc90c=TO_DATE('2099-06-15','yyyy-mm-dd') WHERE atc900=" + C90A); // 人A 新签落报盘月
        code = proc("PKG_税务接口.PRC_税务一次性奖金报盘", "?,?,?,?,?", new String[]{A030, YM, "jiaq"});
        dump("奖金盘-BP03", "tc30_bp03", "aaa030=" + A030 + " AND aae002=" + YM);
        exec("UPDATE tc90 SET atc90c=TO_DATE('2099-01-15','yyyy-mm-dd') WHERE atc900=" + C90A); // 还原

        // ═══ ④ BC-12 导入校验(1参) — 好行/坏格式/无匹配/重复导入 四弹 ═══
        String ins = "INSERT INTO tc93_ssbp (id, ace100, aac003, aac002, s_date, sslb, ssje) VALUES (";
        exec("DELETE FROM tc93_ssbp WHERE ace100=" + BATCH);
        exec(ins + "2099093101, " + BATCH + ", '" + NM_A + "', '" + ID_A + "', '2099-03-15', '养老', 500)");
        exec(ins + "2099093102, " + BATCH + ", '" + NM_A + "', '" + ID_A + "', '2099-99-99', '养老', 100)");
        exec(ins + "2099093103, " + BATCH + ", '查无此人卷50', '" + fullId("22018319990101994") + "', '2099-03-15', '养老', 100)");
        // 重复导入弹: 人B 先置 tc93_db 确认行(year=2099, aae214='1')
        exec("INSERT INTO tc93_db (id, aac003, aac002, aae002, aac001, atb900, atb930, atb931, ssje, atc93d, bdce, aae214) " +
            "VALUES (209909399, '" + NM_B + "', '" + ID_B + "', " + YEAR + ", " + C90B + ", 20990982, 20990981, '报盘探针单元卷50', 1, 0, 1, '1')");
        exec(ins + "2099093104, " + BATCH + ", '" + NM_B + "', '" + ID_B + "', '2099-03-15', '养老', 300)");
        code = proc("PKG_税务税收导入.PRC_导入校验", "?,?,?", new String[]{BATCH});
        dump("导入校验-SSBP", "tc93_ssbp", "ace100=" + BATCH);

        // ═══ ⑤ BC-12 导入提交(2参) — 只吃 '3' 行 ═══
        code = proc("PKG_税务税收导入.PRC_导入提交", "?,?,?,?", new String[]{BATCH, "jiaq"});
        dump("导入提交-SS", "tc93_ss", "year='" + YEAR + "' AND aac003 IN ('" + NM_A + "','" + NM_B + "')");
        dump("导入提交-SSBP", "tc93_ssbp", "ace100=" + BATCH);

        // ═══ ⑥ BC-12 数据比对(2参 year+aae011) — 人B bbb002 未填分支(置空后) + 人A 正常 ═══
        exec("UPDATE tc90 SET bbb002=NULL WHERE atc900 IN (" + C90A + "," + C90B + ")");
        code = proc("PKG_税务税收导入.PRC_数据比对", "?,?,?,?", new String[]{YEAR, "jiaq"});
        dump("比对-DB(银行缺)", "tc93_db", "aae002=" + YEAR + " AND aac003 IN ('" + NM_A + "','" + NM_B + "')");
        exec("UPDATE tc90 SET bbb002='103' WHERE atc900=" + C90A); // 人A 补银行
        code = proc("PKG_税务税收导入.PRC_数据比对", "?,?,?,?", new String[]{YEAR, "jiaq"});
        dump("比对-DB(人A过)", "tc93_db", "aae002=" + YEAR + " AND aac003 IN ('" + NM_A + "','" + NM_B + "')");
        // 幂等重跑(DELETE+重算同判)
        code = proc("PKG_税务税收导入.PRC_数据比对", "?,?,?,?", new String[]{YEAR, "jiaq"});
        dump("比对-DB(重跑)", "tc93_db", "aae002=" + YEAR + " AND aac003 IN ('" + NM_A + "','" + NM_B + "')");

        // ── 清场 ──
        exec("DELETE FROM tc30_bp01 WHERE aac003 IN ('" + NM_A + "','" + NM_B + "')");
        exec("DELETE FROM tc30_bp01 WHERE aaa030=" + A030);
        exec("DELETE FROM tc30_bp02 WHERE aaa030=" + A030);
        exec("DELETE FROM tc30_bp03 WHERE aaa030=" + A030);
        exec("DELETE FROM tc93_ssbp WHERE ace100=" + BATCH);
        exec("DELETE FROM tc93_ss WHERE year='" + YEAR + "' AND aac003 IN ('" + NM_A + "','" + NM_B + "')");
        exec("DELETE FROM tc93_db WHERE aae002=" + YEAR + " AND aac003 IN ('" + NM_A + "','" + NM_B + "')");
        exec("DELETE FROM tc93 WHERE atb930=" + T930);
        exec("DELETE FROM tc90 WHERE atb930=" + T930);
        exec("DELETE FROM tc8m WHERE atb930=" + T930);
        exec("DELETE FROM tb93 WHERE atb930=" + T930);
        exec("DELETE FROM ab01 WHERE aab001=" + B301);
        exec("DELETE FROM aa03 WHERE aaa030=" + A030);
        exec("DELETE FROM tc32 WHERE atc320=20990999");
        long left = Long.parseLong(scalar(
            "SELECT COUNT(*) FROM tc93 WHERE atb930=" + T930) ) +
            Long.parseLong(scalar("SELECT COUNT(*) FROM tc90 WHERE atb930=" + T930)) +
            Long.parseLong(scalar("SELECT COUNT(*) FROM tc93_ssbp WHERE ace100=" + BATCH)) +
            Long.parseLong(scalar("SELECT COUNT(*) FROM tc93_ss WHERE year='" + YEAR + "' AND aac003 IN ('" + NM_A + "','" + NM_B + "')")) +
            Long.parseLong(scalar("SELECT COUNT(*) FROM tc93_db WHERE aae002=" + YEAR + " AND aac003 IN ('" + NM_A + "','" + NM_B + "')")) +
            Long.parseLong(scalar("SELECT COUNT(*) FROM tc30_bp01 WHERE aac003 IN ('" + NM_A + "','" + NM_B + "')")) +
            Long.parseLong(scalar("SELECT COUNT(*) FROM tc30_bp01 WHERE aaa030=" + A030)) +
            Long.parseLong(scalar("SELECT COUNT(*) FROM tc30_bp02 WHERE aaa030=" + A030)) +
            Long.parseLong(scalar("SELECT COUNT(*) FROM tc30_bp03 WHERE aaa030=" + A030)) +
            Long.parseLong(scalar("SELECT COUNT(*) FROM aa03 WHERE aaa030=" + A030)) +
            Long.parseLong(scalar("SELECT COUNT(*) FROM tb93 WHERE atb930=" + T930)) +
            Long.parseLong(scalar("SELECT COUNT(*) FROM ab01 WHERE aab001=" + B301)) +
            Long.parseLong(scalar("SELECT COUNT(*) FROM tc8m WHERE atb930=" + T930));
        p("CLEANUP_LEFT=" + left);
        p("== END ==");
        c.close();
    }

    static String fullId(String b17) {
        int[] w = {7, 9, 10, 5, 8, 4, 2, 1, 6, 3, 7, 9, 10, 5, 8, 4, 2, 1};
        String ck = "10X98765432";
        int s = 0;
        for (int i = 0; i < 17; i++) s += (b17.charAt(i) - '0') * w[i];
        return b17 + ck.charAt(s % 11);
    }
}
