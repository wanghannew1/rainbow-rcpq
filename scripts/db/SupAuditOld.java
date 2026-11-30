import java.sql.*;
import java.io.*;

/** 桥单 20261130-057 旧侧实弹探针(RCPQ_TEST 场, 铁律1 运行时证据采集)。
 *  对象: PKG_RCPQ.PRC_COMFIRM_SH 批量审核中枢 — 17 支逐支行为面 + '911' 无源支穿透面 + 混序面。
 *  测试场两包体 VALID(2026-11-30 实查, user_source=备份库 audit dump 逐字节一致, 含 L5200 全角逗号)。
 *  夹具: 全部克隆现网行(键列原位替换为隔离键), 业务键段 209908xx / 审核键段 209909xx;
 *  单事务, 末尾 ROLLBACK=零残留构造(不提交任何夹具/探针写面)。
 *  用法: javac -cp ojdbc14.jar SupAuditOld.java && java -cp .:ojdbc14.jar SupAuditOld
 *    → work/bc57_old_probe.txt */
public class SupAuditOld {
    static Connection c;
    static PrintWriter out;
    static String USER = "BZJY01"; // 运行时改取场内 sys_org_user_unit 实键

    static void p(String s) { out.println(s); System.out.println(s); }

    static void exec(String sql) throws Exception {
        try { c.createStatement().execute(sql); }
        catch (SQLException e) { p("EXEC-ERR: " + sql.substring(0, Math.min(70, sql.length())) + " → " + e.getMessage().split("\n")[0]); }
    }

    /** call PKG_RCPQ.PRC_COMFIRM_SH(键串, '3', 五经办, out, out) */
    static String[] proc(String keys) throws Exception {
        CallableStatement cs = c.prepareCall("{call PKG_RCPQ.PRC_COMFIRM_SH(?,?,?,?,?,?,?,?,?)}");
        cs.setString(1, keys); cs.setString(2, "3");
        cs.setString(3, USER); cs.setString(4, "10101");
        cs.setString(5, "探针经办人"); cs.setString(6, "测试经办机构"); cs.setString(7, "220100");
        cs.registerOutParameter(8, Types.NUMERIC);
        cs.registerOutParameter(9, Types.VARCHAR);
        cs.execute();
        String[] r = { cs.getString(8), cs.getString(9) };
        p("PROC COMFIRM_SH keys=" + keys + " => code=" + r[0] + " msg=" + r[1]);
        cs.close();
        return r;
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

    static String one(String q) throws Exception {
        ResultSet r = c.createStatement().executeQuery(q);
        r.next();
        return r.getString(1);
    }

    /** 克隆: INSERT INTO t (全列) SELECT (键列/附加列=隔离值, 其余原列) FROM t WHERE src — 原位替换不伤源行 */
    static void cloneRow(String table, String srcWhere, String keyCol, String newKey, String... extra) throws Exception {
        java.util.Map<String, String> over = new java.util.HashMap<>();
        for (String e : extra) over.put(e.split("=", 2)[0].toUpperCase(), e.split("=", 2)[1]);
        over.put(keyCol.toUpperCase(), newKey);
        ResultSetMetaData m = c.createStatement().executeQuery("SELECT * FROM " + table + " WHERE ROWNUM=1").getMetaData();
        StringBuilder cols = new StringBuilder(), sel = new StringBuilder();
        for (int i = 1; i <= m.getColumnCount(); i++) {
            String cn = m.getColumnName(i);
            if (cols.length() > 0) { cols.append(","); sel.append(","); }
            cols.append(cn);
            String v = over.get(cn.toUpperCase());
            sel.append(v != null ? v : cn);
        }
        exec("INSERT INTO " + table + " (" + cols + ") SELECT " + sel + " FROM " + table + " WHERE " + srcWhere);
        p("CLONE " + table + " " + keyCol + "→" + newKey + (extra.length > 0 ? " +=" + String.join(",", extra) : ""));
    }

    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "rcpq_test"),
            System.getenv("ORA_PASS"));
        c.setAutoCommit(false);
        out = new PrintWriter(new OutputStreamWriter(new FileOutputStream("work/bc57_old_probe.txt"), "UTF-8"));
        try {
            run();
        } catch (Exception e) {
            p("PROBE-ABORT: " + e);
            e.printStackTrace(out);
        } finally {
            p("== ROLLBACK(零残留) ==");
            c.rollback(); c.close(); out.close();
        }
    }

    static void run() throws Exception {
        p("== 包体/错误面 ==");
        p("pkg_rcpq body=" + one("SELECT status FROM user_objects WHERE object_name='PKG_RCPQ' AND object_type='PACKAGE BODY'"));
        p("pkg_rcpq user_errors=" + one("SELECT COUNT(*) FROM user_errors WHERE name='PKG_RCPQ'"));
        p("src L5200=" + one("SELECT text FROM user_source WHERE name='PKG_RCPQ' AND type='PACKAGE BODY' AND line=5200").trim());
        USER = one("SELECT aae011 FROM sys_org_user_unit WHERE ROWNUM=1");
        p("probe-user=" + USER);

        // ---- 克隆源键(每表取 1 现网行) ----
        String tb90Src = one("SELECT atb900 FROM (SELECT atb900 FROM tb90 WHERE atb90r IS NOT NULL ORDER BY atb900 DESC) WHERE ROWNUM=1");
        String tb91Src = one("SELECT atb910 FROM (SELECT atb910 FROM tb91 ORDER BY atb910 DESC) WHERE ROWNUM=1");
        String tb92Src = one("SELECT atb920 FROM (SELECT atb920 FROM tb92 ORDER BY atb920 DESC) WHERE ROWNUM=1");
        String c90Src  = one("SELECT atc900 FROM (SELECT atc900 FROM tc90 ORDER BY atc900 DESC) WHERE ROWNUM=1");
        String c92Src  = one("SELECT atc920 FROM (SELECT atc920 FROM tc92 ORDER BY atc920 DESC) WHERE ROWNUM=1");
        String c93Src  = one("SELECT atc930 FROM (SELECT atc930 FROM tc93 ORDER BY atc930 DESC) WHERE ROWNUM=1");
        String ab01Src = one("SELECT aab001 FROM (SELECT aab001 FROM ab01 ORDER BY aab001 DESC) WHERE ROWNUM=1");
        String tb93Src = one("SELECT atb930 FROM (SELECT atb930 FROM tb93 ORDER BY atb930 DESC) WHERE ROWNUM=1");
        String ac01Src = one("SELECT aac001 FROM (SELECT aac001 FROM ac01 ORDER BY aac001 DESC) WHERE ROWNUM=1");
        p("src-keys tb90=" + tb90Src + " tb91=" + tb91Src + " tb92=" + tb92Src + " tc90=" + c90Src
            + " tc92=" + c92Src + " tc93=" + c93Src + " ab01=" + ab01Src + " tb93=" + tb93Src + " ac01=" + ac01Src);

        // ---- 夹具 ----
        cloneRow("tb90", "atb900=" + tb90Src, "atb900", "20990852"); // '11' 新签目标
        cloneRow("tb90", "atb900=" + tb90Src, "atb900", "20990853"); // '12' 续签新
        cloneRow("tb90", "atb900=" + tb90Src, "atb900", "20990854"); // '12' 旧协议
        cloneRow("tb90", "atb900=" + tb90Src, "atb900", "20990856"); // '13' 变更目标
        cloneRow("tb90", "atb900=" + tb90Src, "atb900", "20990857"); // '14' (SET atb910)
        cloneRow("tb92", "atb920=" + tb92Src, "atb920", "20990855"); // '13' TB92
        exec("UPDATE tb92 SET atb900=20990856 WHERE atb920=20990855");
        exec("UPDATE tb91 SET atb911='14', atb91z=20990858 WHERE atb910=20990905"); // 占位先插后统一改
        exec("UPDATE tb90 SET atb910=20990858 WHERE atb900=20990857"); // '14' 源 bug 面: 按 TB90.ATB910 匹配

        // TB91 主体(克隆+改支) — '911'/'11'..'26'
        exec("INSERT INTO tb91 (atb910, atb911, atb91z, atb912) VALUES (20990901,'911',20990852,'1')");
        String[][] b91 = {
            {"20990902", "11", "20990852", null},          // '11' 新签
            {"20990903", "12", "20990853", "20990854"},    // '12' 续签(新/旧)
            {"20990904", "13", "20990855", null},          // '13' 变更协议
            {"20990905", "14", "20990858", null},          // '14' 终止(bug 键)
            {"20990906", "20", "20990859", null},          // '20' 正常
            {"20990907", "20", "20990860", null},          // '20' 跨年无 TC08
            {"20990908", "20", "20990861", null},          // '20' 跨年有 TC08
            {"20990909", "21", "20990862", null},          // '21' 员工变更
            {"20990910", "22", "20990864", "20990865"},    // '22' 已计费
            {"20990911", "22", "20990866", "20990867"},    // '22' 未计费
            {"20990912", "24", "20990869", "20990868"},    // '24' 调转二级单位
            {"20990913", "25", "20990870", null},          // '25' 基本信息变更
            {"20990914", "26", "20990873", null},          // '26' 结算单元调转
        };
        for (String[] r : b91) {
            exec("INSERT INTO tb91 (atb910, atb911, atb91z, atb912) VALUES (" + r[0] + ",'" + r[1] + "'," + r[2] + ",'1')");
            if (r[3] != null) exec("UPDATE tb91 SET atb900='" + r[3] + "' WHERE atb910=" + r[0]);
        }
        exec("UPDATE tb91 SET atb900='20990980;20990872' WHERE atb910=20990914"); // '26' 对格式

        // YDSH 六支 + '51' (克隆行带全列, 防非空约束)
        for (int i = 0; i < 7; i++) cloneRow("tb91", "atb910=" + tb91Src, "atb910", String.valueOf(20990920 + i));
        String[][] b91b = {{"20990920","31"},{"20990921","32"},{"20990922","52"},{"20990923","35"},{"20990924","41"},{"20990925","42"},{"20990926","51"}};
        for (String[] r : b91b) exec("UPDATE tb91 SET atb911='" + r[1] + "', atb91z=20990852, atb912='1' WHERE atb910=" + r[0]);

        // '20' 三合同 + 人员 AC01(aac001=20990983)
        cloneRow("ac01", "aac001=" + ac01Src, "aac001", "20990983");
        exec("UPDATE ac01 SET aac003='审核探针员', aac005='1', aab004='旧部门', aab001_1=0, id_1='旧ID1', aab004_1='旧部门1', cab299='旧299', cab305='旧305', aae00b=NULL, aac002='22018319990101995' WHERE aac001=20990983");
        cloneRow("tc90", "atc900=" + c90Src, "atc900", "20990859"); // 正常(同年月)
        cloneRow("tc90", "atc900=" + c90Src, "atc900", "20990860"); // 跨年无 TC08 → -1
        cloneRow("tc90", "atc900=" + c90Src, "atc900", "20990861"); // 跨年有 TC08 → 过
        exec("UPDATE tc90 SET atb90r='1', aaa203=209904, aae002=209904, aaa503=209904, aaa603=209904, atc90p='0', atc90w='0', atc90pa='0', atc90r='2', aab299='新299', bab305='新305', aae00b='B000099', aab004='审核探针单位', aac003='审核探针员', aac001=20990983, aab001_1=0, id_1='旧ID1', aab004_1='旧部门1' WHERE atc900=20990859");
        exec("UPDATE tc90 SET atb90r='1', aaa203=209804, aae002=209904, aaa503=209804, aaa603=209804, atc90p=NULL, atc90w=NULL, atc90pa=NULL, atc90r='2', aab299='新299', bab305='新305', aae00b='B000099', aab004='审核探针单位', aac003='审核探针员', aac001=20990983, aab001_1=0, id_1='旧ID1', aab004_1='旧部门1' WHERE atc900 IN (20990860,20990861)");
        cloneRow("tc08", "ROWNUM=1", "atc900", "20990861", "atc080=20990861", "aaa000='220'");
        exec("UPDATE tc08 SET aae000=2098 WHERE atc900=20990861");

        // '13' TB92 申报值
        exec("UPDATE tb92 SET aab004_='变更后单位', atb90y_='2' WHERE atb920=20990855");

        // '21' TC92→TC90(TC90 atc90p 非空=走 CASE ELSE 支)
        cloneRow("tc92", "atc920=" + c92Src, "atc920", "20990862");
        exec("UPDATE tc92 SET atc900=20990863, bbb001=NULL, bbb001_='20990999', aaa301_=9999, aae00b_='B000098', aaa203_=209903, aaa201_=209902, aac012_='1', aaa202_='209901' WHERE atc920=20990862");
        cloneRow("tc90", "atc900=" + c90Src, "atc900", "20990863");
        exec("UPDATE tc90 SET atb90r='1', aaa301=1111, aae00b='B000001', aaa203=209901, aaa204=209902, atc90p='1', bbb001=NULL, aac001=20990983 WHERE atc900=20990863");
        exec("INSERT INTO tc90_list (ikey, atc900, atb90r, aaa301, aae00b, aac001) VALUES (209908631, 20990863, '1', 1111, 'B000001', 20990983)");

        // '22' 已计费(209901≤当月)/未计费(209912>当月)
        cloneRow("tc90", "atc900=" + c90Src, "atc900", "20990864");
        exec("UPDATE tc90 SET atb90r='1', aae002=202412, aac001=20990983 WHERE atc900=20990864");
        cloneRow("tc90", "atc900=" + c90Src, "atc900", "20990865");
        exec("UPDATE tc90 SET atb90r='3', aae100='1', aac001=20990983 WHERE atc900=20990865");
        cloneRow("tc90", "atc900=" + c90Src, "atc900", "20990866");
        exec("UPDATE tc90 SET atb90r='1', aae002=209912, aac001=20990983 WHERE atc900=20990866");
        cloneRow("tc90", "atc900=" + c90Src, "atc900", "20990867");
        exec("UPDATE tc90 SET atb90r='3', aae100='1', aac001=20990983 WHERE atc900=20990867");

        // '24' AB01 调转目标
        cloneRow("ab01", "aab001=" + ab01Src, "aab001", "20990868");
        exec("UPDATE ab01 SET aab004='调转目标单位', id='探针ID' WHERE aab001=20990868");
        cloneRow("tc90", "atc900=" + c90Src, "atc900", "20990869");
        exec("UPDATE tc90 SET atb90r='1', aac001=20990983 WHERE atc900=20990869");

        // '25' 基本信息变更(证件+姓名; 目标行=AC01 + '20'族 TC90 + TC93)
        cloneRow("tc92", "atc920=" + c92Src, "atc920", "20990870");
        exec("UPDATE tc92 SET aac001=20990983, aac002='22018319990101995', aac002_='22018319990101996', aac003='审核探针员', aac003_='审核探针员改' WHERE atc920=20990870");
        cloneRow("tc93", "atc930=" + c93Src, "atc930", "20990871", "atc900=20990859", "atc937='T'");
        exec("UPDATE tc93 SET atc900=20990859, atc931=209908, aac001=20990983, aac002='22018319990101995', aac003='审核探针员' WHERE atc930=20990871");

        // '26' TB93 批次 + TC90_LIST 两行(在册/待终止)
        cloneRow("tb93", "atb930=" + tb93Src, "atb930", "20990872");
        exec("UPDATE tb93 SET aab001=20990868, atb931='209906' WHERE atb930=20990872");
        exec("INSERT INTO tc90_list (ikey, atc900, atb910, aae100, atb90r, aae013, aac001) VALUES (209908721, 20990873, 20990914, '1', '3', '备注X', 20990983)");
        exec("INSERT INTO tc90_list (ikey, atc900, atb910, aae100, atb90r, aae013, aac001) VALUES (209908722, 20990873, 20990999, '1', '3', '备注Y', 20990983)");
        cloneRow("tc90", "atc900=" + c90Src, "atc900", "20990873");
        exec("UPDATE tc90 SET atb90r='3', aac001=20990983, atb930=" + tb93Src + ", atb900=" + tb90Src + " WHERE atc900=20990873");

        // ---- 逐支调用+行为面 dump ----
        p("== '911' 穿透(无源支, 仅尾链盖章) ==");
        proc("20990901");
        dump("911.tb91", "SELECT atb910, atb911, atb912, aae013, bae011, bae019, TO_CHAR(bae036,'yyyy-mm-dd') b36 FROM tb91 WHERE atb910=20990901");

        p("== '11' 新签 ==");
        exec("UPDATE tb90 SET atb90r='1', aae100='0' WHERE atb900=20990852");
        proc("20990902");
        dump("11.tb90", "SELECT atb900, atb90r, aae100 FROM tb90 WHERE atb900=20990852");

        p("== '12' 续签协议 ==");
        exec("UPDATE tb90 SET atb90r='1', aae100='0' WHERE atb900=20990853");
        exec("UPDATE tb90 SET atb90r='3', aae100='1' WHERE atb900=20990854");
        proc("20990903");
        dump("12.tb90", "SELECT atb900, atb90r, aae100 FROM tb90 WHERE atb900 IN (20990853,20990854) ORDER BY 1");
        dump("12.tb91", "SELECT atb910, atb912, aae013, bae011 FROM tb91 WHERE atb910=20990903");

        p("== '13' 变更协议 ==");
        proc("20990904");
        dump("13.tb90", "SELECT atb900, aab004, atb90y, atb90r FROM tb90 WHERE atb900=20990856");

        p("== '14' 终止(源bug: 按 TB90.ATB910 匹配) ==");
        proc("20990905");
        dump("14.tb90", "SELECT atb900, atb910, atb90r, aae100 FROM tb90 WHERE atb900 IN (20990857,20990852) OR atb910=20990858 ORDER BY 1");

        p("== '20' 新增员工 正常 ==");
        proc("20990906");
        dump("20a.tc90", "SELECT atc900, atb90r, aae00b FROM tc90 WHERE atc900=20990859");
        dump("20a.ac01", "SELECT aac001, aac005, aab001_1, id_1, aab004_1, cab299, cab305, aae00b FROM ac01 WHERE aac001=20990983");

        p("== '20' 跨年无 TC08 → -1 ==");
        String[] r20b = proc("20990907");
        if (!"-1".equals(r20b[0])) p("!! 预期 -1 实得 " + r20b[0]);

        p("== '20' 跨年有 TC08 ==");
        proc("20990908");
        dump("20c.tc90", "SELECT atc900, atb90r, aae00b FROM tc90 WHERE atc900=20990861");

        p("== '21' 员工变更(TC90 atc90p 非空 → CASE ELSE 支) ==");
        proc("20990909");
        dump("21.tc90", "SELECT atc900, aaa301, aae00b, aaa203, aaa204, aaa201, bbb001, aac012, atb90r FROM tc90 WHERE atc900=20990863");
        dump("21.tc90_list", "SELECT ikey, aaa301, aae00b, aaa203, aac012 FROM tc90_list WHERE ikey=209908631");
        dump("21.tc8g", "SELECT atc900, bbb001 FROM tc8g WHERE atc900=20990863");

        p("== '22a' 已计费(202412 过去年: 新'3'/'1', 旧'5'/'0') ==");
        proc("20990910");
        dump("22a.tc90", "SELECT atc900, atb90r, aae100 FROM tc90 WHERE atc900 IN (20990864,20990865) ORDER BY 1");

        p("== '22b' 未计费(双'3', 新'0' 旧'1') ==");
        proc("20990911");
        dump("22b.tc90", "SELECT atc900, atb90r, aae100 FROM tc90 WHERE atc900 IN (20990866,20990867) ORDER BY 1");

        p("== '24' 调转二级单位 ==");
        proc("20990912");
        dump("24.tc90", "SELECT atc900, atb90r, aab001_1, id_1, aab004_1 FROM tc90 WHERE atc900=20990869");

        p("== '25' 基本信息变更 ==");
        proc("20990913");
        dump("25.ac01", "SELECT aac001, aac002, aac003, aac004, aac006 FROM ac01 WHERE aac001=20990983");
        dump("25.tc93", "SELECT atc930, aac002, aac003 FROM tc93 WHERE atc930=20990871");

        p("== '26' 结算单元调转 ==");
        proc("20990914");
        dump("26.tc90_list", "SELECT ikey, aae100, atb90r, aae013 FROM tc90_list WHERE ikey IN (209908721,209908722) ORDER BY 1");
        dump("26.tc90", "SELECT atc900, aab001, aab004, atb930, atc90x, atb900 FROM tc90 WHERE atc900=20990873");

        p("== YDSH 六支 31/32/52/35/41/42 ==");
        proc("20990920"); proc("20990921"); proc("20990922"); proc("20990923"); proc("20990924"); proc("20990925");
        dump("ydsh.tb91", "SELECT atb910, atb911, atb912, aae013, bae011 FROM tb91 WHERE atb910 BETWEEN 20990920 AND 20990925 ORDER BY 1");

        p("== '51' TFSH(R_TC9E 未赋值→恒-1) ==");
        proc("20990926");
        dump("51.tb91", "SELECT atb910, atb911, atb912, bae036 FROM tb91 WHERE atb910=20990926");

        p("== 混序: '51' 在前 → -1 被后随 YDSH 入口置 1 吞掉 ==");
        proc("20990926,20990920");
        p("== 混序: '51' 在后 → 终态 -1 ==");
        proc("20990920,20990926");

        p("== 不存在键(ORA-01403 → 主 OTHERS 面) ==");
        proc("20990999");

        p("== DONE ==");
    }
}
