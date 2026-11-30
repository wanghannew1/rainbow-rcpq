import java.sql.*;
import java.io.*;

/** 桥单 20261201-064 B6-4 旧侧实弹探针(rcpq_test 场): PKG_财务 核销族 10 件
 *  (发票申请/个人欠费核销/取消个人核销/单位欠费核销/取消单位核销/单位一次性核销/
 *   取消单位一次性核销/单位垫付申请/单位垫付审核/垫付信息删除) + F.F_GET_MONEY/F_GET_CHDATE。
 *  夹具: tb97 20992101(余1000/已核200)/20992102(余50 不足面)/20992103(atb976='3' 一次性门面);
 *  tb96 20992201(atb961=300,z='1',已核预置 tb9a 100)/20992202(z='2',tb98#2 tkey 已申请面)/
 *  20992203(trio 9/209909/20991209 对 tc8m 发放流程门); tb9a 预置 100×2(单位'1'+个人'2');
 *  tc93 20992301(欠-500 确认)/20992302(欠-300)/20992303(e=0 门面)/20992304(aae214='0' 门面)/
 *  20992305(atc900=20992501 保险代理 AAE00P='5' BXDL 面); tc8m atc8m3='2' 门行;
 *  tb98 20992401('10')/20992402('20' 已审 aae114='1')/20992403('10' 撞 tc8m)。
 *  单事务 ROLLBACK 零残留。用法: java SupFinWrioffOld → work/bc64_old.txt */
public class SupFinWrioffOld {
    static Connection c;
    static PrintWriter out;

    static void p(String s) { out.println(s); System.out.println(s); }
    static void exec(String sql) throws Exception {
        try { c.createStatement().execute(sql); }
        catch (SQLException e) { p("EXEC-ERR: " + sql.substring(0, Math.min(80, sql.length())) + " → " + e.getMessage().split("\n")[0]); }
    }
    static String one(String q) throws Exception { ResultSet r = c.createStatement().executeQuery(q); r.next(); return r.getString(1); }

    /** 通用 (code, msg) */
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

    /** 发票申请: 2 IN + 7 OUT + code/msg */
    static String[] procFp(String[] ins) throws Exception {
        CallableStatement cs = c.prepareCall("{call PKG_财务.PRC_发票申请(?,?,?,?,?,?,?,?,?,?,?)}");
        cs.setString(1, ins[0]); cs.setString(2, ins[1]);
        for (int i = 3; i <= 9; i++) cs.registerOutParameter(i, Types.VARCHAR);
        cs.registerOutParameter(10, Types.NUMERIC);
        cs.registerOutParameter(11, Types.VARCHAR);
        cs.execute();
        String[] r = new String[9];
        for (int i = 3; i <= 9; i++) r[i - 3] = cs.getString(i);
        r[7] = cs.getString(10); r[8] = cs.getString(11);
        p("PROC 发票申请 => 1=" + r[0] + " 2=" + r[1] + " 3=" + r[2] + " 4=" + r[3] + " 5=" + r[4]
            + " 8=" + r[5] + " 合=" + r[6] + " code=" + r[7] + " msg=" + r[8]);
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
        out = new PrintWriter(new OutputStreamWriter(new FileOutputStream("work/bc64_old.txt"), "UTF-8"));
        try { run(); } catch (Exception e) { p("PROBE-ABORT: " + e); e.printStackTrace(out); }
        finally { p("== ROLLBACK =="); c.rollback(); c.close(); out.close(); }
    }

    static void run() throws Exception {
        String USER = "yangww";
        // ---------- F_GET 黄金 ----------
        p("F_GET_MONEY: " + one("SELECT F.F_GET_MONEY(1234.56,1)||'/'||F.F_GET_MONEY(1234.56,5)||'/'||F.F_GET_MONEY(1234.56,6)||'/'||F.F_GET_MONEY(1234.56,7)||'/'||F.F_GET_MONEY(1234.56,8)||'/'||F.F_GET_MONEY(NULL,1)||'/'||F.F_GET_MONEY(0,1)||'/'||F.F_GET_MONEY(1234.56,0) FROM dual"));
        p("F_GET_CHDATE: " + one("SELECT F.F_GET_CHDATE('2026-12-01','y')||'/'||F.F_GET_CHDATE('2026-12-01','m')||'/'||F.F_GET_CHDATE('2026-12-01','d')||'/'||F.F_GET_CHDATE('2026-12-01',NULL)||'/'||F.F_GET_CHDATE('2026-12-01','x')||'/'||F.F_GET_CHDATE('20261201','y')||'/'||F.F_GET_CHDATE(NULL,'y')||'/'||F.F_GET_CHDATE('2026-1a-01','y') FROM dual"));
        // ---------- 夹具 ----------
        exec("INSERT INTO ab01 (aab001, aaa030, aaa031, aab004) VALUES (20991201, 999063, '核销探针户头', '核销探针单位')");
        exec("INSERT INTO tb97 (atb970, atb973, atb972, atb976, dstatus, aab004, aaa031) VALUES (20992101, 1000, 200, '1', '1', '核销探针单位', '核销探针户头')");
        exec("INSERT INTO tb97 (atb970, atb973, atb972, atb976, dstatus) VALUES (20992102, 50, 0, '1', '1')");
        exec("INSERT INTO tb97 (atb970, atb973, atb972, atb976, dstatus) VALUES (20992103, 800, 0, '3', '1')");
        exec("INSERT INTO tb96 (atb960, atb961, atb962, atb96z, atc937, aae002, atb930) VALUES (20992201, 300, 0, '1', 1, 209901, 20991201)");
        exec("INSERT INTO tb96 (atb960, atb961, atb962, atb96z, atc937, aae002, atb930) VALUES (20992202, 200, 0, '2', 1, 209902, 20991201)");
        exec("INSERT INTO tb96 (atb960, atb961, atb962, atb96z, atc937, aae002, atb930) VALUES (20992203, 150, 0, '2', 9, 209909, 20991209)");
        exec("INSERT INTO tb96 (atb960, atb961, atb962, atb96z, atc937, aae002, atb930) VALUES (20992204, 120, 30, '1', 1, 209905, 20991205)");
        exec("INSERT INTO tb9a (atb9a0, atb970, ukey, atb9a1, atb9a2, dstatus) VALUES (20992701, 20992101, 20992201, 100, '1', '1')");
        exec("INSERT INTO tb9a (atb9a0, atb970, ukey, atb9a1, atb9a2, dstatus) VALUES (20992702, 20992101, 20992301, 100, '2', '1')");
        exec("INSERT INTO tc93 (atc930, atc900, atb900, atb930, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93e, atc93w, atc93aa, bba200, atb90a, atc93bf, baa200, atc93be, atc93g, atc93p)" +
            " VALUES (20992301, 20992551, 20991251, 20991201, 209901, 209901, 1, 20992901, '核销甲', '22018319990101291', 20991201, '核销探针单位', 209901, 209901, '1', -500, '1', 100, 20, 10, 5, 7, 3, '0', '1')");
        exec("INSERT INTO tc93 (atc930, atc900, atb900, atb930, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93e, atc93w, atc93aa, bba200, atb90a, atc93bf, atc93g, atc93p)" +
            " VALUES (20992302, 20992551, 20991251, 20991201, 209902, 209902, 1, 20992902, '核销乙', '22018319990101292', 20991201, '核销探针单位', 209902, 209902, '1', -300, '1', 80, 15, 8, 4, '0', '1')");
        exec("INSERT INTO tc93 (atc930, atc900, atb900, atb930, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93e, atc93w, atc93g, atc93p)" +
            " VALUES (20992303, 20992551, 20991251, 20991201, 209903, 209903, 1, 20992903, '核销零欠', '22018319990101293', 20991201, '核销探针单位', 209903, 209903, '1', 0, '1', '0', '1')");
        exec("INSERT INTO tc93 (atc930, atc900, atb900, atb930, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93e, atc93w, atc93g, atc93p)" +
            " VALUES (20992304, 20992551, 20991251, 20991201, 209904, 209904, 1, 20992904, '核销未确认', '22018319990101294', 20991201, '核销探针单位', 209904, 209904, '0', -400, '1', '0', '1')");
        exec("INSERT INTO tc93 (atc930, atc900, atb900, atb930, atc931, atc932, atc937, aac001, aac003, aac002, aab001, aab004, aae001, aae002, aae214, atc93e, atc93w, baa200, atc93be, atc93g, atc93p)" +
            " VALUES (20992305, 20992501, 20991251, 20991201, 209901, 209901, 1, 20992905, '核销代理', '22018319990101295', 20991201, '核销探针单位', 209901, 209901, '1', 0, '1', 11, 13, '0', '1')");
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c)" +
            " VALUES (20992501, 20991251, '3', 20991201, 20992905, '核销代理', '22018319990101295', '5', 209901, 20991201, '核销探针单位', TO_DATE('20990101','yyyymmdd'))");
        exec("INSERT INTO tc8m (atc8m0, atc8m3, aab001, atc937, atc931, atb930, atb931) VALUES (20992601, '2', 20991201, 9, 209909, 20991209, '发放门探针')");
        exec("INSERT INTO tb98 (atb980, tkey, atb981, atb982, dstatus, aae114) VALUES (20992401, 20992201, 200, '10', '1', '0')");
        exec("INSERT INTO tb98 (atb980, tkey, atb981, atb982, dstatus, aae114) VALUES (20992402, 20992202, 50, '20', '1', '1')");
        exec("INSERT INTO tb98 (atb980, tkey, atb981, atb982, dstatus, aae114) VALUES (20992403, 20992203, 80, '10', '1', '0')");
        p("== fixtures done ==");

        // ---------- 单位一次性核销 + 取消 ----------
        proc("PKG_财务.PRC_单位一次性核销", 4, new String[]{"20992101", "300", "探针一次性备注", USER});
        dump("tb97a", "SELECT atb970, atb973, atb972 FROM tb97 WHERE atb970=20992101");
        String a0ycx = one("SELECT MAX(atb9a0) FROM tb9a WHERE atb9a2='3'");
        proc("PKG_财务.PRC_取消单位一次性核销", 2, new String[]{a0ycx, USER});
        dump("tb97b", "SELECT atb970, atb973, atb972 FROM tb97 WHERE atb970=20992101");
        proc("PKG_财务.PRC_单位一次性核销", 4, new String[]{"20992101", "0", null, USER});
        proc("PKG_财务.PRC_单位一次性核销", 4, new String[]{"20992101", "99999", null, USER});
        proc("PKG_财务.PRC_单位一次性核销", 4, new String[]{"20999999", "100", null, USER});

        // ---------- 单位欠费核销 ----------
        proc("PKG_财务.PRC_单位欠费核销", 3, new String[]{"20992201", "20992102", USER}); // 余额不足 → 部分核销 50
        proc("PKG_财务.PRC_单位欠费核销", 3, new String[]{"20992201", "20992103", USER}); // 一次性门 → -1
        proc("PKG_财务.PRC_单位欠费核销", 3, new String[]{"20992201", "20992101", USER}); // 全额核销 150
        dump("tb96a", "SELECT atb960, atb961, atb962, atb96z FROM tb96 WHERE atb960 IN (20992201,20992202)");
        dump("tb97c", "SELECT atb970, atb973, atb972 FROM tb97 WHERE atb970 IN (20992101,20992102)");
        proc("PKG_财务.PRC_单位欠费核销", 3, new String[]{"20999999", "20992101", USER}); // tb96 查无 → 静默 0
        proc("PKG_财务.PRC_取消单位核销", 2, new String[]{one("SELECT MAX(atb9a0) FROM tb9a WHERE atb9a2='1' AND ukey=20992201 AND atb9a1=150"), USER});
        dump("tb96b", "SELECT atb960, atb96z, atb962 FROM tb96 WHERE atb960=20992201");

        // ---------- 个人欠费核销 ----------
        proc("PKG_财务.PRC_个人欠费核销", 3, new String[]{"20992301", "20992101", USER}); // 全额 400
        proc("PKG_财务.PRC_个人欠费核销", 3, new String[]{"20992303", "20992101", USER}); // e=0 → -1
        proc("PKG_财务.PRC_个人欠费核销", 3, new String[]{"20992304", "20992101", USER}); // aae214='0' → -1
        proc("PKG_财务.PRC_个人欠费核销", 3, new String[]{"20999999", "20992101", USER}); // 查无 → -1
        proc("PKG_财务.PRC_个人欠费核销", 3, new String[]{"20992301", "20992101", "ZZZZZZ"}); // user 查无 → -1
        dump("tb9a", "SELECT atb970, ukey, atb9a1, atb9a2, dstatus FROM tb9a WHERE ukey IN (20992301,20992201) ORDER BY ukey, atb9a1");
        dump("tc93w", "SELECT atc930, atc93w, atc93e FROM tc93 WHERE atc930=20992301");
        String a0gr = one("SELECT MAX(atb9a0) FROM tb9a WHERE atb9a2='2' AND ukey=20992301 AND atb9a1=400");
        proc("PKG_财务.PRC_取消个人核销", 2, new String[]{a0gr, USER});
        dump("tb97d", "SELECT atb970, atb973, atb972 FROM tb97 WHERE atb970=20992101");
        dump("tc93w2", "SELECT atc930, atc93w FROM tc93 WHERE atc930=20992301");
        proc("PKG_财务.PRC_取消个人核销", 2, new String[]{"20999999", USER});
        proc("PKG_财务.PRC_取消个人核销", 2, new String[]{"20999998", "ZZZZZZ"});

        // ---------- 垫付申请 ----------
        proc("PKG_财务.PRC_单位垫付申请", 2, new String[]{"20992202", USER}); // 已申请面(tb98#2 预置撞)
        proc("PKG_财务.PRC_单位垫付申请", 2, new String[]{"20992201", USER}); // 已申请面(tb98#1 预置撞)
        proc("PKG_财务.PRC_单位垫付申请", 2, new String[]{"20992204", USER}); // happy 120-30=90 → tb96z='2'
        proc("PKG_财务.PRC_单位垫付申请", 2, new String[]{"20999999", USER}); // 查无
        dump("tb98a", "SELECT tkey, atb981, atb982, dstatus, aae114 FROM tb98 WHERE tkey IN (20992201,20992202,20992204) ORDER BY tkey, atb981");
        dump("tb96c", "SELECT atb960, atb96z FROM tb96 WHERE atb960 IN (20992201,20992202,20992204)");
        proc("PKG_财务.PRC_单位垫付申请", 2, new String[]{"20992201", "ZZZZZZ"}); // user 查无

        // ---------- 垫付审核 ----------
        proc("PKG_财务.PRC_单位垫付审核", 3, new String[]{"20992401", "1", USER}); // '10' 全额通过
        proc("PKG_财务.PRC_单位垫付审核", 3, new String[]{"20992402", "1", USER}); // '20' 通过(余额足→不动 tb96)
        proc("PKG_财务.PRC_单位垫付审核", 3, new String[]{"20992403", "2", USER}); // '10' 撞 tc8m → 失败计数
        proc("PKG_财务.PRC_单位垫付审核", 3, new String[]{"20992403", "2", USER + "X"}); // 同上(独立次)
        proc("PKG_财务.PRC_单位垫付审核", 3, new String[]{"20992403", "9", USER}); // 类别错 → -1
        proc("PKG_财务.PRC_单位垫付审核", 3, new String[]{"20999999", "1", USER}); // 查无 → 静默 0
        dump("tb98b", "SELECT tkey, atb981, atb982, aae114 FROM tb98 WHERE tkey IN (20992201,20992202,20992203) AND atb980 IN (20992401,20992402,20992403) ORDER BY tkey");
        dump("tb96d", "SELECT atb960, atb96z, atb962 FROM tb96 WHERE atb960 IN (20992201,20992202,20992203,20992204)");

        // 垫付审核 flag=2 正弹: 申请全新行(trio 1/209905/20991205 不撞发放门) → 回退 tb96z='1'/atb962=0
        String a0df = one("SELECT MAX(atb980) FROM tb98 WHERE tkey=20992204 AND dstatus='1'");
        proc("PKG_财务.PRC_单位垫付审核", 3, new String[]{a0df, "2", USER});
        dump("tb98b2", "SELECT tkey, atb981, atb982, aae114 FROM tb98 WHERE tkey=20992204 AND dstatus='1'");
        dump("tb96d2", "SELECT atb960, atb96z, atb962 FROM tb96 WHERE atb960=20992204");

        // ---------- 垫付删除 ----------
        proc("PKG_财务.PRC_垫付信息删除", 1, new String[]{"20992402"}); // 已审核 → -1
        proc("PKG_财务.PRC_垫付信息删除", 1, new String[]{"20992403"}); // happy 逻辑删
        proc("PKG_财务.PRC_垫付信息删除", 1, new String[]{"20999999"}); // 查无
        dump("tb98c", "SELECT atb980, dstatus, aae114 FROM tb98 WHERE atb980 IN (20992401,20992402,20992403) ORDER BY atb980");

        // ---------- 发票申请 ----------
        procFp(new String[]{"20992201,20992202", "1"});
        procFp(new String[]{"20992201,20992202", "35"});
        procFp(new String[]{"20992201,20992203", "8"});
        procFp(new String[]{"20992201", "12"});
        procFp(new String[]{"20992201", "345"});
        procFp(new String[]{"20992201", "34"});
        procFp(new String[]{"20992201", "20992299"});
        procFp(new String[]{"20992201,20999999", "1"});
        p("== probe done ==");
    }
}
