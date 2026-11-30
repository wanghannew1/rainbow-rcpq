import java.sql.*;
import java.io.*;

/**
 * SupImpDomainOld — B6-5 导入补全族旧侧探针 (桥单 20261201-065)。
 * 七过程: PKG_IMP CHECK/COMMIT_TC90_IMP, CHECK/COM_TC9W_IMP, CHECK/COM_AA97_IMP,
 *         PKG_基本信息.PRC_COMM_AC01_IMP。
 * 夹具: ac01 20993901-903 / tc90 20993701-708 / tc9w 20993601-605 / aa97 20993501-504 /
 *  ab01 20993001 + tb90 20993201 + tb93 20993301 / bp 行 20994xxx(ace100=209938xx) /
 *  aa10 'ZZ' 探针字典 + aa12 ZZD。单事务 ROLLBACK 零残留; -1 整体中止面独立批次隔离(bc63 quirk19)。
 * 输出: work/bc65_old.txt; golden 判据=逐值同判(豁免=序列/时间/经办人)。
 */
public class SupImpDomainOld {
    static Connection c;
    static PrintWriter out;

    static void p(String s) { out.println(s); System.out.println(s); }

    static String one(String sql) {
        try {
            ResultSet r = c.createStatement().executeQuery(sql);
            r.next();
            String v = r.getString(1);
            return v == null ? "" : v;
        } catch (Exception e) { return "ONE-ERR:" + e.getMessage().split("\n")[0]; }
    }

    static void exec(String sql) {
        try { c.createStatement().execute(sql); }
        catch (SQLException e) { p("EXEC-ERR: " + sql.substring(7, Math.min(sql.length(), 67)) + " → " + e.getMessage().split("\n")[0]); }
    }

    static void proc(String name, int nIn, String[] args) {
        try {
            StringBuilder ph = new StringBuilder("{call ");
            ph.append(name).append("(");
            for (int i = 0; i < nIn + 2; i++) ph.append(i > 0 ? ",?" : "?");
            ph.append(")}");
            CallableStatement cs = c.prepareCall(ph.toString());
            for (int i = 0; i < nIn; i++) cs.setString(i + 1, args[i]);
            cs.registerOutParameter(nIn + 1, Types.NUMERIC);
            cs.registerOutParameter(nIn + 2, Types.VARCHAR);
            cs.execute();
            p("PROC " + name + " [" + join(args) + "] => code=" + cs.getInt(nIn + 1)
                + " msg=" + cs.getString(nIn + 2));
        } catch (SQLException e) {
            p("PROC-ERR " + name + " [" + join(args) + "]: " + e.getMessage().split("\n")[0]);
        }
    }

    static String join(String[] a) {
        if (a == null) return "";
        StringBuilder b = new StringBuilder();
        for (String x : a) b.append(x == null ? "~" : x).append(",");
        return b.length() > 0 ? b.substring(0, b.length() - 1) : "";
    }

    static void dump(String label, String sql) {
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

    static final String U = "yangww";
    static final String Z  = "220183199901013019"; // 甲(合法校验位)
    static final String ZB = "220183199901013027"; // 乙2
    static final String ZC = "220183199901013035"; // 丙
    static final String ZD = "220183199901013043"; // 丁
    static final String ZE = "220183199901013078"; // 戊
    static final String ZF = "220183199901013086"; // 己
    static final String Z9 = "220183199901013094"; // 乙9(TOO_MANY 对)
    static final String ZG = "220183199901013115"; // 庚(COMMIT happy)
    static String ins90(int id, String ace100, String aac002, String aac003, String aae00b, String atc909) {
        boolean isJia = Z.equals(aac002);
        boolean isGeng = ZG.equals(aac002);
        return "INSERT INTO tc90_bp (id, ace100, aac002, aac003, aae00b, aac001, atc907, atc908, "
            + "atc909, atc90aa, atc90ah, aaa406, bbb001) VALUES (" + id + ", " + ace100
            + ", '" + aac002 + "', '" + aac003 + "', "
            + (aae00b == null ? "NULL" : "'" + aae00b + "'")
            + ", " + (isJia ? "20993901" : isGeng ? "20993904" : "NULL")
            + ", 'ZZ-x', '岗位A', '" + atc909 + "', 'ZZ-x', 'ZZ-x', 'ZZ-x', '62220001')";
    }

    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "rcpq_test"), System.getenv("ORA_PASS"));
        c.setAutoCommit(false);
        out = new PrintWriter(new OutputStreamWriter(new FileOutputStream("work/bc65_old.txt"), "UTF-8"));
        try { run(); } catch (Exception e) { p("PROBE-ABORT: " + e); e.printStackTrace(out); }
        finally { p("== ROLLBACK =="); c.rollback(); c.close(); out.close(); }
    }

    static void run() throws Exception {
        // ---------- 探针字典 ----------
        String[] dictKeys = {"ATC90T1","ATC90T2","ATC90T3","ATC90T4","ATC90T5","ATC90T6","ATC909","ATC90A",
            "ATC907","ATC90AA","ATC90AG","ATC90AH","ATC90AJ","ATC90AM","ATC90G","ATC90H",
            "AAA401","AAA402","AAA403","AAA404","AAA405","AAA406","AAA407","AAC004","AAC009","ATC9WC","ATC9WE"};
        for (String k : dictKeys)
            exec("INSERT INTO aa10 (aaa100, aaa102, aaa101, aaa103) VALUES ('" + k + "', 'ZZ', '探针字典', '探针字典')");
        exec("INSERT INTO aa12 (id, label) VALUES ('ZZD', '探针属地')");

        // ---------- 人员/合同/名册/基数夹具 ----------
        exec("INSERT INTO ac01 (aac001, aac002, aac003, aac004, aac005, aac006, aae00b, aae006, aac007, aac011, aac017) VALUES (20993901, '" + Z + "', '导入甲', '1', '01', TO_DATE('1999-01-01','yyyy-mm-dd'), 'E001', '甲地址', TO_DATE('2018-07-01','yyyy-mm-dd'), 'ZZ', '1')");
        exec("INSERT INTO ac01 (aac001, aac002, aac003, aac004) VALUES (20993905, 220183199901013115, '导入辛', '1')");
        exec("INSERT INTO ac01 (aac001, aac002, aac003, aac004) VALUES (20993906, 220183199901013115, '导入辛', '1')");
        exec("INSERT INTO ac01 (aac001, aac002, aac003, aac004, aae00b) VALUES (20993903, '" + ZC + "', '导入丙', '1', 'E003')");
        exec("INSERT INTO ac01 (aac001, aac002, aac003, aac004, aac005, aac006, aae00b, aae006, aac011, aac017) VALUES (20993904, '" + ZG + "', '导入庚', '1', '01', TO_DATE('1999-03-03','yyyy-mm-dd'), 'EG1', '庚地址', 'ZZ', '1')");
        exec("INSERT INTO tc90 (atc900, aac001, aac002, aac003, aae100, atb90r, aab001, atb930, atb900, atc90i) VALUES (20993701, 20993901, '" + Z + "', '导入甲', '1', '3', 20993001, 20993301, 20993201, TO_DATE('2099-12-31','yyyy-mm-dd'))");
        exec("INSERT INTO tc90 (atc900, aac001, aac002, aac003, aae100, atb90r, aab001, atb930, atb900) VALUES (20993702, 20993901, '" + Z + "', '导入甲', '1', '2', 20993001, 20993301, 20993201)");
        exec("INSERT INTO tc90 (atc900, aac001, aac002, aac003, aae100, atb90r, aab001, atb930, atb900, aae00b) VALUES (20993703, 20993999, '22018319990101999', '导入重', '1', '3', 20993001, 20993301, 20993201, 'EDUP')");
        exec("INSERT INTO tc90 (atc900, aac001, aac002, aac003, aae100, atb90r, aab001, atb930, atb900, atc90i, aaa301, aaa303) VALUES (20993704, 20993991, '" + ZB + "', '导入乙2', '1', '3', 20993001, 20993301, 20993201, TO_DATE('2099-12-31','yyyy-mm-dd'), 5000, 9999)");
        exec("INSERT INTO tc90 (atc900, aac001, aac002, aac003, aae100, atb90r, aab001, atb930, atb900, atc90i) VALUES (20993705, 20993992, '" + ZB + "', '导入乙2', '1', '3', 20993001, 20993301, 20993201, TO_DATE('2099-12-31','yyyy-mm-dd'))");
        exec("INSERT INTO tc90 (atc900, aac001, aac002, aac003, aae100, atb90r, aab001, atb930, atb900, atc90i) VALUES (20993706, 20993993, '" + ZD + "', '导入丁', '1', '3', 20993001, 20993301, 20993201, TO_DATE('2099-12-31','yyyy-mm-dd'))");
        exec("INSERT INTO tc90 (atc900, aac001, aac002, aac003, aae100, atb90r, aab001, atb930, atb900, atc90i, aaa303) VALUES (20993707, 20993994, '" + ZE + "', '导入戊', '1', '3', 20993001, 20993301, 20993201, TO_DATE('2099-12-31','yyyy-mm-dd'), 9999)");
        exec("INSERT INTO tc90 (atc900, aac001, aac002, aac003, aae100, atb90r, aab001, atb930, atb900, atc90i) VALUES (20993708, 20993995, '" + ZF + "', '导入己', '1', '3', 20993001, 20993301, 20993201, TO_DATE('2099-12-31','yyyy-mm-dd'))");
        exec("INSERT INTO ab01 (aab001, aaa030, aaa031, aab004) VALUES (20993001, 999064, '导入探针户头', '导入探针单位')");
        exec("INSERT INTO tb90 (atb900, aab001, atb903, atb904, aae100, atb90r) VALUES (20993201, 20993001, '1', '1', '1', '3')");
        exec("INSERT INTO tb93 (atb930, atb900, atb931, aab001, bbb002, atb90ab, atb90ad, atb90y) VALUES (20993301, 20993201, '导入探针结算单元', 20993001, 'ZZ', '1', '1', '1')");
        exec("INSERT INTO tc9w (atc9w0, atc900, atc9w9, atc9w8, aac002, aac003, aae002) VALUES (20993601, 20993701, '1', '1', '" + Z + "', '导入甲', '209901')");
        exec("INSERT INTO tc9w (atc9w0, atc900, atc9w9, atc9w8, aac002, aac003, aae002) VALUES (20993602, 20993701, '0', '1', '" + Z + "', '导入甲', '209902')");
        exec("INSERT INTO tc9w (atc9w0, atc900, atc9w9, atc9w8, aac002, aac003, aae002) VALUES (20993604, 20993701, '1', '1', '" + Z9 + "', '导入乙9', '209903')");
        exec("INSERT INTO tc9w (atc9w0, atc900, atc9w9, atc9w8, aac002, aac003, aae002) VALUES (20993605, 20993701, '1', '1', '" + Z9 + "', '导入乙9', '209904')");
        exec("INSERT INTO aa97 (aaa970, aaa971, aac001, aac002, aac003, aaa973, aaa301, aaa303_1, atb900, atb930, aab001, atc900, aae001) VALUES (20993501, '209901', 20993903, '" + ZC + "', '导入丙', 2500, 2400, 8000, 20993201, 20993301, 20993001, 20993701, 9001)");
        exec("INSERT INTO aa97 (aaa970, aaa971, aac001, aac002, aac003, aaa973, atb900, atb930, aab001, atc900, aae001) VALUES (20993502, '209901', 20993901, '" + Z + "', '导入甲', 2500, 20993201, 20993301, 20993001, 20993701, 9002)");
        exec("INSERT INTO aa97 (aaa970, aaa971, aac001, aac002, aac003, aaa301, aaa303_1, aaa973, aaa974, atb900, atb930, atb931, atc900, aab001, aab004) VALUES (20993503, '2026', 20993993, '" + ZD + "', '导入丁', 1111, 100, 1111, 1111, 20993201, 20993301, '导入探针结算单元', 20993706, 20993001, '导入探针单位')");
        exec("INSERT INTO aa97 (aaa970, aaa971, aac001, aac002, aac003, aaa301, aaa303_1, aaa973, aaa974, atb900, atb930, atb931, atc900, aab001, aab004) VALUES (20993504, '2026', 20993995, '" + ZF + "', '导入己', 1111, 100, 1111, 1111, 20993201, 20993301, '导入探针结算单元', 20993708, 20993001, '导入探针单位')");

        // ---------- tc90_bp 批次 ----------
        exec(ins90(20994101, "20993801", Z, "导入甲", "E101", "ZZ-x"));            // happy
        exec(ins90(20994102, "20993801", Z, "导入甲", "E102", "QQ-x"));           // 字典错(身份须过 AC01 门)
        exec(ins90(20994103, "20993801", Z, "导入甲", "E103", null));            // 用工方式空
        exec(ins90(20994104, "20993801", Z, "导入甲", "E104", "ZZ-x"));            // 有效合同门
        exec(ins90(20994105, "20993801", Z, "导入甲", "E105", "ZZ-x"));            // 审核中门(同一人)
        exec(ins90(20994118, "20993801", ZG, "导入庚", "E118", "ZZ-x"));           // SET ROW 面(无合同→全过)
        exec(ins90(20994106, "20993802", "22018319990101399", "导入乙99", "E106", "ZZ-x")); // 身份证非法→整体-1
        exec(ins90(20994108, "20993803", "220183199901013115", "导入辛", "E108", "ZZ-x")); // AC01 TOO_MANY→-1
        exec(ins90(20994109, "20993804", Z, "导入甲", "EDUP", "ZZ"));            // 员工号重复→-1
        exec(ins90(20994110, "20993805", "22018319990101913", "导入乙13", null, "ZZ"));   // 员工号空→-1
        // commit 批 (preset '3')
        exec("INSERT INTO tc90_bp (id, ace100, ace10a, aac001, aac002, aac003, aae00b, atc909, atc90a, atc90b, atc90c, atc90d, atc904, atc907, atc908, atc905, atc90q, atc90aa, atc90ah, atc90g, atc90h, aaa100, aaa101, aaa301, aaa302, aaa303, aaa304, aaa305, aaa306, aaa401, aaa402, aaa403, aaa404, aaa405, aaa406, aaa407, atb90s, bbb001, atc90aq, atc90ar) VALUES (20994111, 20993810, '3', 20993904, '" + ZG + "', '导入庚', 'EG1', '01', 'ZZ', '2099-01-05', '2099-01-05', '2099-12-31', '2099-02-01', 'ZZ', '岗位A', '3500', '2099-03-01', '2', '2', '1', 'ZZ', 'ZZD', '探针属地', '3000', '2000', '800', '500', '100', '99', 'ZZ', 'ZZ', 'ZZ', 'ZZ', 'ZZ', 'ZZ', 'ZZ', '10', '62220001', '5000', '209906')");
        exec("INSERT INTO tc90_bp (id, ace100, ace10a, aac001, aac002, aac003, aae00b, atc909, atc907, atc908, atc90aa, atc90ah, aaa406, bbb001) VALUES (20994112, 20993812, '3', 20993901, '" + Z + "', '导入甲', 'E001', 'ZZ', 'ZZ', '岗位A', '2', '2', 'ZZ', '62220001')");

        // ---------- tc9w_bp 批次 ----------
        exec("INSERT INTO tc9w_bp (id, ace100, aae002, aac002, aac003, aac004, atc9w1, atc9w2, atc9wc, atc909, aac009, atc902, aae007, aae005) VALUES (20994201, 20993821, 209901, '" + Z + "', '导入甲', '1', '990', '3500', 'ZZ', 'ZZ', 'ZZ', '幸福路1号', '123456', '0431-123')");
        exec("INSERT INTO tc9w_bp (id, ace100, aae002, aac002, aac003, aac004, atc9w1, atc9w2, atc9wc, atc909, aac009, aae007) VALUES (20994202, 20993821, 209902, '" + Z + "', '无此人', '1', '990', '3500', 'ZZ', 'ZZ', 'ZZ', '123456')");
        exec("INSERT INTO tc9w_bp (id, ace100, aae002, aac002, aac003, aac004, atc9w1, atc9w2, atc9wc, atc909, aac009, aae007) VALUES (20994203, 20993821, 209903, '" + Z + "', '导入甲', '1', '990', 'abc', 'ZZ', 'ZZ', 'ZZ', '123456')");
        exec("INSERT INTO tc9w_bp (id, ace100, aae002, aac002, aac003, atc9w2, bp1, atc9we) VALUES (20994204, 20993822, 209904, '" + Z + "', '导入甲', '100', '209906', 'ZZ')");
        exec("INSERT INTO tc9w_bp (id, ace100, aae002, aac002, aac003, atc9w2, atc9we) VALUES (20994205, 20993822, 209905, '" + Z + "', '导入甲', '100', 'ZZ')");
        exec("INSERT INTO tc9w_bp (id, ace100, aae002, aac002, aac003, aac004, atc9w1, atc9w2, atc9wc, atc909, aac009, aae007) VALUES (20994206, 20993823, 209906, '" + Z9 + "', '导入乙9', '1', '990', '3500', 'ZZ', 'ZZ', 'ZZ', '123456')");

        // ---------- aa97_bp 批次 ----------
        exec("INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa301, aaa973, aae013) VALUES (20994301, 20993831, '1', '209906', '" + Z + "', '导入甲', '3000', '2800', '5.5条')");
        exec("INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa301, aaa973) VALUES (20994302, 20993831, '1', '209906', '22018319990101399', '导入乙99', '3000', '2800')");
        exec("INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa301, aaa973) VALUES (20994303, 20993831, '1', '209906', '" + Z + "', '无合同', '3000', '2800')");
        exec("INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa301, aaa973) VALUES (20994304, 20993831, '1', '209906', '" + ZB + "', '导入乙2', '3000', '2800')");
        exec("INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003) VALUES (20994305, 20993839, '1', '209906', '" + Z + "', '导入甲')");
        exec("INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa973) VALUES (20994306, 20993832, '9', '209906', '" + Z + "', '导入甲', '2600')");
        exec("INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa973) VALUES (20994307, 20993832, '9', '209906', '22018319990101399', '导入乙99', '2600')");
        exec("INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa973) VALUES (20994308, 20993832, '9', '209906', '" + Z + "', '无合同', '2600')");
        exec("INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa973) VALUES (20994309, 20993833, '2', '209901', '" + ZC + "', '导入丙', '2500')");
        exec("INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa973) VALUES (20994310, 20993833, '2', '209901', '" + ZC + "', '无此人', '2500')");
        exec("INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003) VALUES (20994311, 20993833, '2', '209901', '" + ZC + "', '导入丙')");
        exec("INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003) VALUES (20994312, 20993839, '2', '209901', '" + Z + "', '导入甲')");
        exec("INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa973) VALUES (20994313, 20993834, '3', '209901', '" + Z + "', '导入甲', '2500')");
        exec("INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003, aaa973) VALUES (20994314, 20993834, '3', '209901', '" + Z + "', '导入甲', '2600')");
        exec("INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003) VALUES (20994315, 20993834, '3', '209901', '" + Z + "', '导入甲')");
        exec("INSERT INTO aa97_bp (id, ace100, type, aaa971, aac002, aac003) VALUES (20994316, 20993839, '3', '209901', '" + Z + "', '导入甲')");
        // com 批 (preset '3' + atc900 回填)
        exec("INSERT INTO aa97_bp (id, ace100, ace10a, type, aaa971, aac002, aac003, aaa301, aae013, atc900, atb930, atb900, aab001, aac001, aaa979, aaa97a) VALUES (20994317, 20993835, '3', '1', '2026', '" + Z + "', '导入甲', '3000', 'sb备注', 20993701, 20993301, 20993201, 20993001, 20993901, '777', '888')");
        exec("INSERT INTO aa97_bp (id, ace100, ace10a, type, aaa971, aac002, aac003, aaa301, aae013, atc900, atb930, atb900, aab001, aac001) VALUES (20994318, 20993835, '3', '1', '2026', '" + ZD + "', '导入丁', '3100', 'dup备注', 20993706, 20993301, 20993201, 20993001, 20993993)");
        exec("INSERT INTO aa97_bp (id, ace100, ace10a, type, aaa971, aac002, aac003, aaa973, aae013, atc900, atb930, atb900, aab001, aac001) VALUES (20994319, 20993836, '3', '1', '2026', '" + ZE + "', '导入戊', '2600', null, 20993707, 20993301, 20993201, 20993001, 20993994)");
        exec("INSERT INTO aa97_bp (id, ace100, ace10a, type, aaa971, aac002, aac003, aaa973, aae013, atc900, atb930, atb900, aab001, aac001) VALUES (20994320, 20993836, '3', '1', '2026', '" + ZF + "', '导入己', '2700', 'gjj备注', 20993708, 20993301, 20993201, 20993001, 20993995)");
        exec("INSERT INTO aa97_bp (id, ace100, ace10a, type, aaa971, aac002, aac003, aaa973, aae013) VALUES (20994321, 20993837, '3', '7', '209901', '" + ZC + "', '导入丙', '2500', 'bp备注')");
        p("== fixtures done ==");

        // ---------- F1-F5 CHECK_TC90 ----------
        proc("PKG_IMP.PRC_CHECK_TC90_IMP", 1, new String[]{"20993801"});   // clean 批
        dump("bp90a", "SELECT id, ace10a, ace10b, aac001, aac002, aac003, atc909, aac001, aae00b FROM tc90_bp WHERE ace100=20993801 ORDER BY id");
        proc("PKG_IMP.PRC_CHECK_TC90_IMP", 1, new String[]{"20993802"});   // 身份证非法 → -1 ORA-06510
        proc("PKG_IMP.PRC_CHECK_TC90_IMP", 1, new String[]{"20993803"});   // AC01 TOO_MANY → -1 ORA-01422
        proc("PKG_IMP.PRC_CHECK_TC90_IMP", 1, new String[]{"20993804"});   // 员工号重复 → -1
        proc("PKG_IMP.PRC_CHECK_TC90_IMP", 1, new String[]{"20993805"});   // 员工号空 → -1

        // ---------- F6-F8 COMMIT_TC90 ----------
        proc("PKG_IMP.PRC_COMMIT_TC90_IMP", 8, new String[]{"20993810", "20993001", "20999999", U, "100", U, "长春", "220102"}); // v视图查无 → -1
        proc("PKG_IMP.PRC_COMMIT_TC90_IMP", 8, new String[]{"20993810", "20993001", "20993301", U, "100", U, "长春", "220102"});
        dump("tc90c", "SELECT aac001, aac002, aac003, aac004, aac005, aac006, aac011, atc901, atc902, atc904, atc905, atc907, atc908, atc909, atc90a, atc90b, atc90c, atc90d, atc90g, atc90h, aaa100, aaa101, aaa301, aaa302, aaa303, aaa401, aaa402, atb90s, aaa201, aaa501, atc90aa, atc90ah, atb90r, atc90af, atc90ai, atc90at, atc90f, aab001_1, aab004_1, id_1, bbb002, aae00b, atb903, atb904, bbb001 FROM tc90 WHERE aab001=20993001 AND atb90r='2' AND aae00b='EG1'");
        dump("tb91c", "SELECT atb911, atb912, atb913, atb91z FROM tb91 WHERE aae011='yangww' AND atb911='20' AND atb913 LIKE '%导入庚%'");
        dump("bp90b", "SELECT id, ace10a, ace10b FROM tc90_bp WHERE ace100 IN (20993810,20993812) ORDER BY id");
        proc("PKG_IMP.PRC_COMMIT_TC90_IMP", 8, new String[]{"20993812", "20993001", "20993301", U, "100", U, "长春", "220102"}); // 行级门
        dump("bp90c", "SELECT id, ace10a, ace10b FROM tc90_bp WHERE ace100=20993812 ORDER BY id");

        // ---------- F9-F11 CHECK_TC9W ----------
        proc("PKG_IMP.PRC_CHECK_TC9W_IMP", 2, new String[]{"20993821", "bz"});
        dump("bp9wa", "SELECT id, ace10a, ace10b, atc9w0, atc900, atc9w1, aae007, aae005 FROM tc9w_bp WHERE ace100=20993821 ORDER BY id");
        proc("PKG_IMP.PRC_CHECK_TC9W_IMP", 2, new String[]{"20993822", "bj"});
        dump("bp9wb", "SELECT id, ace10a, ace10b, bp1, atc9w0 FROM tc9w_bp WHERE ace100=20993822 ORDER BY id");
        proc("PKG_IMP.PRC_CHECK_TC9W_IMP", 2, new String[]{"20993823", "bz"}); // TOO_MANY → -1

        // ---------- F12-F13 COM_TC9W ----------
        proc("PKG_IMP.PRC_COM_TC9W_IMP", 2, new String[]{"20993821", "bz"});
        dump("tc9wa", "SELECT atc9w1, atc909, atc9w2, aae007, aae005, aac004, atc9wc, aac009, atc902 FROM tc9w WHERE atc9w0=20993601");
        dump("tc90t", "SELECT aac009, aae005, aae008, atc9wc FROM tc90 WHERE atc900=20993701");
        proc("PKG_IMP.PRC_COM_TC9W_IMP", 2, new String[]{"20993822", "bj"});
        dump("tc9wb", "SELECT aaa202, atc9w2, atc9we FROM tc9w WHERE atc9w0=20993602");

        // ---------- F14-F17 CHECK_AA97 ----------
        proc("PKG_IMP.PRC_CHECK_AA97_IMP", 3, new String[]{"20993831", "aa97_bp_sb", "209906"});
        dump("bp97a", "SELECT id, ace10a, ace10b, atc900, atb930, atb900, aab001, aac001, aae013 FROM aa97_bp WHERE ace100=20993831 ORDER BY id");
        dump("xdel1", "SELECT COUNT(1) FROM aa97_bp WHERE type='1' AND aaa971='209906' AND ace100=20993839");
        proc("PKG_IMP.PRC_CHECK_AA97_IMP", 3, new String[]{"20993832", "aa97_bp_gjj", "209906"}); // → -2!
        dump("bp97b", "SELECT id, ace10a, ace10b FROM aa97_bp WHERE ace100=20993832 ORDER BY id");
        proc("PKG_IMP.PRC_CHECK_AA97_IMP", 3, new String[]{"20993833", "aa97_bp", "209901"});
        dump("bp97c", "SELECT id, ace10a, ace10b FROM aa97_bp WHERE ace100=20993833 ORDER BY id");
        dump("xdel2", "SELECT COUNT(1) FROM aa97_bp WHERE type='2' AND aaa971='209901' AND ace100=20993839");
        proc("PKG_IMP.PRC_CHECK_AA97_IMP", 3, new String[]{"20993834", "aa97_bp_check", "209901"});
        dump("bp97d", "SELECT id, ace10a, ace10b FROM aa97_bp WHERE ace100=20993834 ORDER BY id");
        dump("xdel3", "SELECT COUNT(1) FROM aa97_bp WHERE type='3' AND aaa971='209901' AND ace100=20993839");

        // ---------- F18-F23 COM_AA97 ----------
        proc("PKG_IMP.PRC_COM_AA97_IMP", 8, new String[]{"20993835", "aa97_bp_sb", "2027", U, "100", U, "长春", "220102"});
        dump("bp97e", "SELECT id, ace10a, ace10b FROM aa97_bp WHERE ace100 IN (20993835,20993836,20993837) ORDER BY id");
        dump("aa97c", "SELECT aaa970, atc900, atb930, atb931, aab001, aac001, aaa301, aaa301_1, aaa303_1, aaa971, aaa97a, aaa001, aaa97d, aaa972, aaa97c, aae100, aaa974, aaa97g, aae013 FROM aa97 WHERE atc900=20993701 AND aaa971='2026'");
        dump("aa97d", "SELECT aaa970, aaa301, aaa973, aaa974, aaa97g, aae013 FROM aa97 WHERE aaa970=20993503");
        proc("PKG_IMP.PRC_COM_AA97_IMP", 8, new String[]{"20993836", "aa97_bp_gjj", "2027", U, "100", U, "长春", "220102"});
        dump("aa97e", "SELECT aaa970, atc900, aaa971, aaa97a, aaa001, aaa97b, aaa97c, aae100, aaa974, aaa97g, aaa303_1 FROM aa97 WHERE atc900=20993707 AND aaa971='2026'");
        dump("aa97f", "SELECT aaa970, aaa974, aaa97g FROM aa97 WHERE aaa970=20993504");
        proc("PKG_IMP.PRC_COM_AA97_IMP", 8, new String[]{"20993837", "aa97_bp", "2027", U, "100", U, "长春", "220102"});
        dump("aa97g", "SELECT aaa970, aaa973, aaa97f, aae013 FROM aa97 WHERE aaa970=20993501");
        proc("PKG_IMP.PRC_COM_AA97_IMP", 8, new String[]{"20999999", "aa97_bp_sb", "2027", U, "100", U, "长春", "220102"}); // 批空+门过 → 1
        proc("PKG_IMP.PRC_COM_AA97_IMP", 8, new String[]{"20993835", "aa97_bp_sb", "199801", U, "100", U, "长春", "220102"}); // 门败 → -1
        proc("PKG_IMP.PRC_COM_AA97_IMP", 8, new String[]{"20993835", "aa97_bp_check", "2027", U, "100", U, "长春", "220102"}); // 静默 1

        // ---------- F24 COMM_AC01 ----------
        exec("INSERT INTO ac01_bp (id, ace100, ace10a, aac002, aac003, aac004, aac005, aac006, aae00b, aae005, aac180, aac007) VALUES (20994401, 20993841, '3', '22018319990101305', '导入新', '2', '01', '1999-02-02', 'EN1', '0431-87654321', '导入探针学校', '2018-07-01')");
        exec("INSERT INTO ac01_bp (id, ace100, ace10a, aac002, aac003, aae00b) VALUES (20994402, 20993841, '3', '" + Z + "', '导入新2', 'EN2')");
        exec("INSERT INTO ac01_bp (id, ace100, ace10a, aac002, aac003, aae00b) VALUES (20994403, 20993841, '3', '22018319990101306', '导入新3', 'E001')");
        proc("PKG_基本信息.PRC_COMM_AC01_IMP", 6, new String[]{"20993841", U, "100", U, "长春", "220102"});
        dump("ac01c", "SELECT aac001, aac002, aac003, aac004, aac005, aac006, aae00b, aae005, aac180, aac007 FROM ac01 WHERE aac002='22018319990101305'");
        dump("bp01a", "SELECT id, ace10a, ace10b FROM ac01_bp WHERE ace100=20993841 ORDER BY id");

        p("== probe done ==");
    }
}
