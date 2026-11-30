import java.sql.*;
import java.io.*;

/** 桥单 20261130-062 B6-3 旧侧实弹探针(	rcpq_test 场, 全三包 VALID): PKG_保险人员增减 五险种人员增减+四报增员工+
 *  转续保 + PKG_RCPQ.PRC_GENARATE_AA97 + PKG_人才派遣.PRC_COM_TC9W。
 *  夹具: aa03@999063/ab01@20991201/tb93@20991202/ac01 P1..P20(20991211..20991230)/
 *  tc90@20991301..20991319 (社保 P1,P2,P3跨年,P4跳,P5报减,P19转续保; 省医保 P7,P8; 市医保 P9,P10;
 *  省工伤 P11,P12; 公积金省 P13开户,P14启封,P15名单,P20异议门; 公积金市 P16开户,P17封存+比例,P18名单)/
 *  tc06 T1(atc061='03',atc062='2')/T4(atc062='1' 跳 P4)/T6(atc067='1' 异议门 P20)/
 *  tc90_zjbg@20991601(P2)/tc9w_bp03 B1(P19)+B2(P5 错面)/tb91@20991401(盖章20/3)+20991402(比例3)/
 *  tc92@20991316(12:7→7:7, atc921=2098-12-20)/aa98 省'2'+市'4' @209901..209912/tc9u_bp02 Q1(P14启封)+Q2(P20新开户)+Q3(P16新开户)。
 *  月=209901; 单事务 ROLLBACK 零残留。用法: java SupBxryzzOld → work/bc63_old.txt */
public class SupBxryzzOld {
    static Connection c;
    static PrintWriter out;
    static String USER;

    static void p(String s) { out.println(s); System.out.println(s); }
    static void exec(String sql) throws Exception {
        try { c.createStatement().execute(sql); }
        catch (SQLException e) { p("EXEC-ERR: " + sql.substring(0, Math.min(80, sql.length())) + " → " + e.getMessage().split("\n")[0]); }
    }
    static String one(String q) throws Exception { ResultSet r = c.createStatement().executeQuery(q); r.next(); return r.getString(1); }

    /** 2-OUT (code, msg) */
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
        p("PROC " + name.substring(name.lastIndexOf('.') + 1) + "(" + ins[0] + (nIn>1? ","+ins[1]:"") + (nIn>2? ","+ins[2]:"") + ") => code=" + r[0] + " msg=" + r[1]);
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
        out = new PrintWriter(new OutputStreamWriter(new FileOutputStream("work/bc63_old.txt"), "UTF-8"));
        try { run(); } catch (Exception e) { p("PROBE-ABORT: " + e); e.printStackTrace(out); }
        finally { p("== ROLLBACK =="); c.rollback(); c.close(); out.close(); }
    }

    /** 通用 tc90 夹具插入 */
    static void tc90(String atc900, String aac001, String aac003, String aac002, String extra) throws Exception {
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aac006" + extra + ")");
    }

    static void run() throws Exception {
        USER = one("SELECT aae011 FROM sys_org_user_unit WHERE ROWNUM=1");
        p("probe-user=" + USER);
        String M = "209901"; // 增减月
        // ---------- 夹具 ----------
        exec("INSERT INTO aa03 (aaa030, aaa031) VALUES (999063, '增减探针户头')");
        exec("INSERT INTO ab01 (aab001, aaa030, aaa031, aab004) VALUES (20991201, 999063, '增减探针户头', '增减探针单位')");
        exec("INSERT INTO tb93 (atb930, atb900, atb931, aab001, atb90y) VALUES (20991202, 20991251, '增减探针结算单元', 20991201, '1')");
        String[] names = {"社保甲","社保乙","社保跨年","社保跳过","社保报减","省医甲","省医报减","市医甲","市医报减","工伤甲","工伤报减","公积金开户","公积金启封","公积金名单","市开户","市封存比","市名单","转续保员","公积金异议"};
        for (int i = 0; i < names.length; i++) {
            String id = String.format("220183199901%05d", 211 + i);
            exec("INSERT INTO ac01 (aac001, aac002, aac003) VALUES (" + (20991211 + i) + ", '" + id + "', '" + names[i] + "')");
        }
        String base90 = "20991251, ?, 20991202, ?, ?, ?, '1', 209901, 20991201, '增减探针单位'";
        // 社保 P1: 报增(同月)+报减A门(T1 atc061='03' 也打它)
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atc90g, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa100, aaa401, aac008, aac006) VALUES (20991301, 20991251, '3', '1', 20991202, 20991211, '社保甲', '22018319990101211', '1', 209901, 20991201, '增减探针单位', TO_DATE('20990103','yyyymmdd'), '22010299', '1', '01', TO_DATE('1999-01-01','yyyy-mm-dd'))");
        // 社保 P2: B循环(zjbg)+主游标; aaa004 有号
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa100, aaa401, aaa004, atc90k, aac008, aac006) VALUES (20991302, 20991251, '3', 20991202, 20991212, '社保乙', '22018319990101212', '1', 209901, 20991201, '增减探针单位', TO_DATE('20990105','yyyymmdd'), '22010299', '1', '900088', '01', '01', TO_DATE('1999-01-02','yyyy-mm-dd'))");
        // 社保 P3 跨年
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa100, aaa401, aac008, aac006) VALUES (20991303, 20991251, '3', 20991202, 20991213, '社保跨年', '22018319990101213', '1', 209812, 20991201, '增减探针单位', TO_DATE('20981120','yyyymmdd'), '22010299', '1', '01', TO_DATE('1999-01-03','yyyy-mm-dd'))");
        // 社保 P4 特殊跳(atc062='1')
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa100, aaa401, aac008, aac006) VALUES (20991304, 20991251, '3', 20991202, 20991214, '社保跳过', '22018319990101214', '1', 209901, 20991201, '增减探针单位', TO_DATE('20990105','yyyymmdd'), '22010299', '1', '01', TO_DATE('1999-01-04','yyyy-mm-dd'))");
        // 社保 P5 报减主游标
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atc90p, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa100, aaa401, aaa202, aaa301, atc90k, aac008, aac006) VALUES (20991305, 20991251, '5', '0', 20991202, 20991215, '社保报减', '22018319990101215', '1', 209806, 20991201, '增减探针单位', TO_DATE('20980615','yyyymmdd'), '22010299', '1', 209901, 2500, '07', '01', TO_DATE('1999-01-05','yyyy-mm-dd'))");
        // 社保 P19 转续保(专用, 仅主游标一行)
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa100, aaa401, aaa004, aac008, aac006) VALUES (20991318, 20991251, '3', 20991202, 20991229, '转续保员', '22018319990101229', '1', 209901, 20991201, '增减探针单位', TO_DATE('20990105','yyyymmdd'), '22010299', '1', '900088', '01', TO_DATE('1999-01-19','yyyy-mm-dd'))");
        // 省医保 P7/P8
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa110, aaa402, aaa603, aac004, aac005, aac008, aac006) VALUES (20991306, 20991251, '3', 20991202, 20991216, '省医甲', '22018319990101216', '1', 209901, 20991201, '增减探针单位', TO_DATE('20990106','yyyymmdd'), '22010299', '1', 209812, '1', '01', '01', TO_DATE('1999-01-06','yyyy-mm-dd'))");
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atc90pa, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa110, aaa402, aaa602, aac004, aac005, aac008, aac006) VALUES (20991307, 20991251, '5', '0', 20991202, 20991217, '省医报减', '22018319990101217', '1', 209812, 20991201, '增减探针单位', TO_DATE('20980701','yyyymmdd'), '22010299', '1', 209812, '1', '01', '01', TO_DATE('1999-01-07','yyyy-mm-dd'))");
        // 市医保 P9/P10
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa110, aaa402, aaa603, aac004, aac005, aac008, aac006) VALUES (20991308, 20991251, '3', 20991202, 20991218, '市医甲', '22018319990101218', '1', 209901, 20991201, '增减探针单位', TO_DATE('20990106','yyyymmdd'), '22010201', '1', 209812, '1', '01', '01', TO_DATE('1999-01-08','yyyy-mm-dd'))");
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atc90pa, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa110, aaa402, aaa602, aaa302, aac004, aac005, aac008, aac006) VALUES (20991309, 20991251, '5', '0', 20991202, 20991219, '市医报减', '22018319990101219', '1', 209812, 20991201, '增减探针单位', TO_DATE('20980701','yyyymmdd'), '22010201', '1', 209901, 2600, '1', '01', '01', TO_DATE('1999-01-09','yyyy-mm-dd'))");
        // 省工伤 P11/P12
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa130, aaa404, aaa903, aac008, aac006) VALUES (20991310, 20991251, '3', 20991202, 20991220, '工伤甲', '22018319990101220', '1', 209901, 20991201, '增减探针单位', TO_DATE('20990106','yyyymmdd'), '22010299', '1', 209812, '01', TO_DATE('1999-01-10','yyyy-mm-dd'))");
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atc90pb, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa130, aaa404, aaa902, aaa305, aac004, aac005, aac008, aac006) VALUES (20991311, 20991251, '5', '0', 20991202, 20991221, '工伤报减', '22018319990101221', '1', 209812, 20991201, '增减探针单位', TO_DATE('20980801','yyyymmdd'), '22010299', '1', 209812, 200, '1', '01', '01', TO_DATE('1999-01-11','yyyy-mm-dd'))");
        // 公积金省 P13 开户/P14 启封/P15 名单/P20 异议门
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa503, aaa508, aaa501, atc905, aaa303, aac008, aac006) VALUES (20991312, 20991251, '3', 20991202, 20991222, '公积金开户', '22018319990101222', '1', 209901, 20991201, '增减探针单位', TO_DATE('20990106','yyyymmdd'), '22990299', '1', 209901, 209801, '209902', 3000, 3000, '01', TO_DATE('1999-01-12','yyyy-mm-dd'))");
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atc90w, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa502, aaa004, aaa303, atc905, aac008, aac006) VALUES (20991313, 20991251, '5', '0', 20991202, 20991223, '公积金启封', '22018319990101223', '1', 209809, 20991201, '增减探针单位', TO_DATE('20980901','yyyymmdd'), '22990299', '1', 209901, '900100', 3200, 3200, '01', TO_DATE('1999-01-13','yyyy-mm-dd'))");
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atc90w, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa508, aaa004, aaa501, aaa303, atc905, aac008, aac006) VALUES (20991314, 20991251, '3', '0', 20991202, 20991224, '公积金名单', '22018319990101224', '1', 209901, 20991201, '增减探针单位', TO_DATE('20990106','yyyymmdd'), '22990299', '1', 209901, '900101', '209902', 1500, 3000, '01', TO_DATE('1999-01-14','yyyy-mm-dd'))");
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atc90w, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa502, aaa004, aaa303, aac008, aac006) VALUES (20991319, 20991251, '5', '0', 20991202, 20991230, '公积金异议', '22018319990101230', '1', 209809, 20991201, '增减探针单位', TO_DATE('20980901','yyyymmdd'), '22990299', '1', 209901, '900104', 3200, '01', TO_DATE('1999-01-20','yyyy-mm-dd'))");
        // 公积金市 P16 开户/P17 封存+比例/P18 名单
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa503, aaa501, atc905, aaa303, aac008, aac006) VALUES (20991315, 20991251, '3', 20991202, 20991225, '市开户', '22018319990101225', '1', 209901, 20991201, '增减探针单位', TO_DATE('20990106','yyyymmdd'), '22010201', '1', 209901, '209902', 3000, 3000, '01', TO_DATE('1999-01-15','yyyy-mm-dd'))");
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atc90w, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa502, aaa004, aaa303, atb90s, aac008, aac006) VALUES (20991316, 20991251, '5', '0', 20991202, 20991226, '市封存比', '22018319990101226', '1', 209901, 20991201, '增减探针单位', TO_DATE('20990106','yyyymmdd'), '22010201', '1', 209901, '900102', 3200, '12:7', '01', TO_DATE('1999-01-16','yyyy-mm-dd'))");
        exec("INSERT INTO tc90 (atc900, atb900, atb90r, atc90w, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa508, aaa004, aaa501, aaa303, aac008, aac006) VALUES (20991317, 20991251, '3', '0', 20991202, 20991227, '市名单', '22018319990101227', '1', 209901, 20991201, '增减探针单位', TO_DATE('20990106','yyyymmdd'), '22010201', '1', 209901, '900103', '209902', 1600, '01', TO_DATE('1999-01-17','yyyy-mm-dd'))");
        // tc06 T1/T4/T6 + tc90_zjbg + tc9w_bp03 + tb91/tc92 + aa98 + tc9u_bp02
        exec("INSERT INTO tc06 (atc060, aac001, aac003, aac002, atc061, atc062, aae002, aae100, aaa301) VALUES (20991501, 20991211, '社保甲', '22018319990101211', '03', '2', 209901, '1', 1234.56)");
        exec("INSERT INTO tc06 (atc060, aac001, aac003, aac002, atc061, atc062, aae002, aae100) VALUES (20991502, 20991214, '社保跳过', '22018319990101214', '02', '1', 209901, '1')");
        exec("INSERT INTO tc06 (atc060, aac001, aac003, aac002, atc061, aae002, aae100, atc067) VALUES (20991503, 20991230, '公积金异议', '22018319990101230', '05', 209901, '1', '1')");
        exec("INSERT INTO tc90_zjbg (bgid, atc900, aac001, aac003, aaa030, aaa100, aaa100_1, aaa301_1, aae002, aae100) VALUES (20991601, 20991302, 20991212, '社保乙', 999063, '22010299', '22010299', 2600, 209901, '1')");
        exec("INSERT INTO tc9w_bp03 (id, aae002, aac002, aac003, aaa001) VALUES (20991701, 209901, '22018319990101229', '转续保员', '900099')");
        exec("INSERT INTO tc9w_bp03 (id, aae002, aac002, aac003, aaa001) VALUES (20991702, 209901, '22018319990101215', '社保报减', '900098')");
        exec("INSERT INTO tb91 (atb910, atb911, atb912, atb91z) VALUES (20991401, '20', '3', 20991308)");
        exec("INSERT INTO tb91 (atb910, atb912) VALUES (20991402, '3')");
        exec("INSERT INTO tc92 (atc920, atb910, atc900, atb90s, atb90s_, atc921) VALUES (20991601, 20991402, 20991316, '12:7', '7:7', TO_DATE('20981220','yyyymmdd'))");
        exec("INSERT INTO aa98 (id, aaa981, aaa987, aaa988, aaa985) VALUES (20991801, '2', 209901, 209912, 1800)");
        exec("INSERT INTO aa98 (id, aaa981, aaa987, aaa988, aaa985) VALUES (20991802, '4', 209901, 209912, 2000)");
        exec("INSERT INTO tc9u_bp02 (baz001, baz002, atc9u0, aae002, aaa100, aaa030, aaa031, aac003, aac002, ace10a) VALUES (20991901, 20991901, 20991901, 209901, '22990299', 999063, '增减探针户头', '公积金启封', '22018319990101223', '1')");
        exec("INSERT INTO tc9u_bp02 (baz001, baz002, atc9u0, aae002, aaa100, aaa030, aaa031, aac003, aac002, ace10a) VALUES (20991902, 20991902, 20991902, 209901, '22990299', 999063, '增减探针户头', '公积金异议', '22018319990101230', '1')");
        exec("INSERT INTO tc9u_bp02 (baz001, baz002, atc9u0, aae002, aaa100, aaa030, aaa031, aac003, aac002, ace10a) VALUES (20991903, 20991903, 20991903, 209901, '22010201', 999063, '增减探针户头', '市开户', '22018319990101225', '1')");
        p("== fixtures done ==");

        // ---------- 门面(错误分支) ----------
        proc("PKG_保险人员增减.PRC_社保人员增减", 5, new String[]{"999999", M, "1", USER, "22010299"});
        proc("PKG_保险人员增减.PRC_社保人员增减", 5, new String[]{"999063", M, "1", "ZZZZZZ", "22010299"});

        // ---------- 社保 人员增减 flag=1/3 ----------
        proc("PKG_保险人员增减.PRC_社保人员增减", 5, new String[]{"999063", M, "1", USER, "22010299"});
        dump("tc9w", "SELECT atc9w0, baz001, atc9w1, atc9w2, atc9w8, aaa100, aaa030, aae002, atc900, aac001, aac003, aaa001, aae003, abp002, abp003, abp004, abp005, abp006, abp007, abp008, abp009, abp00b, abp00c, abp00g, abp00h, abp00k, abp012, abp013, abp014, abp015, abp101, abp103, abp104, abp106, abp109, abp201, abpzzz, ifsyb FROM tc9w WHERE aaa030=999063 ORDER BY atc9w0");
        proc("PKG_保险人员增减.PRC_社保人员增减", 5, new String[]{"999063", M, "3", USER, "22010299"});
        dump("tc9w3f", "SELECT atc9w0, baz001, atc9w1, aaa100, aae002, atc900, aac001, aac003, aaa001, aae003, abp014, abp201, abp015 FROM tc9w WHERE aaa030=999063 ORDER BY atc9w0");
        dump("tc06key", "SELECT atc060, key1, key2 FROM tc06 WHERE atc060 IN (20991501,20991502,20991503)");

        // ---------- 转续保(逐行 continue 面: B1 命中 happy, B2 atc9w1='3' 错面) ----------
        proc("PKG_保险人员增减.PRC_社保新参保转续保", 1, new String[]{M});
        dump("bp03", "SELECT id, aac003, aaa001, atc9w0, ace10a, ace10b FROM tc9w_bp03 ORDER BY id");
        dump("tc9w-zxb", "SELECT atc9w0, aac003, atc9w1, aaa001 FROM tc9w WHERE aac001=20991229");

        // ---------- 报增员工 ----------
        proc("PKG_保险人员增减.PRC_社保报增员工", 5, new String[]{"20991301", M, "999063", "22010299", USER});
        proc("PKG_保险人员增减.PRC_社保报增员工", 5, new String[]{"20999999", M, "999063", "22010299", USER});
        proc("PKG_保险人员增减.PRC_社保报增员工", 5, new String[]{"20991301", null, "999063", "22010299", USER});
        dump("tc9w-p1", "SELECT atc9w0, aac003, atc9w1, aaa001 FROM tc9w WHERE aac001=20991211");

        // ---------- 省医保 ----------
        proc("PKG_保险人员增减.PRC_省医保人员增减", 5, new String[]{"999063", M, "1", USER, "22010299"});
        proc("PKG_保险人员增减.PRC_省医保人员增减", 5, new String[]{"999063", M, "3", USER, "22010299"});
        dump("tc9w2", "SELECT atc9w0, baz001, atc9w1, aaa100, aae002, atc900, aac001, aac003, abp004, abp005, abp00c, abp00k, abp014, abp015, abpzzz, aaa90y FROM tc9w2 WHERE aaa030=999063 ORDER BY atc9w0");
        proc("PKG_保险人员增减.PRC_省医保报增员工", 5, new String[]{"20991306", M, "999063", "22010299", USER});
        dump("tc9w2-p7", "SELECT atc9w0, aac003, atc9w1, abp00k FROM tc9w2 WHERE aac001=20991216");

        // ---------- 市医保 ----------
        proc("PKG_保险人员增减.PRC_市医保人员增减", 5, new String[]{"999063", M, "1", USER, "22010201"});
        proc("PKG_保险人员增减.PRC_市医保人员增减", 5, new String[]{"999063", M, "3", USER, "22010201"});
        dump("tc9w1", "SELECT atc9w0, baz001, atc9w1, aaa100, aae002, atc900, aac001, aac003, abp004, abp014, abp015, abp016, abp00f, aae036 FROM tc9w1 WHERE aaa030=999063 ORDER BY atc9w0");
        proc("PKG_保险人员增减.PRC_市医保报增员工", 5, new String[]{"20991308", M, "999063", "22010201", USER});
        dump("tc9w1-p9", "SELECT atc9w0, aac003, atc9w1 FROM tc9w1 WHERE aac001=20991218");

        // ---------- 省工伤 ----------
        proc("PKG_保险人员增减.PRC_省工伤人员增减", 5, new String[]{"999063", M, "1", USER, "22010299"});
        proc("PKG_保险人员增减.PRC_省工伤人员增减", 5, new String[]{"999063", M, "3", USER, "22010299"});
        dump("tc9w3", "SELECT atc9w0, baz001, atc9w1, aaa100, aae002, atc900, aac001, aac003, abp004, abp005, abp00c, abp00e, abp00f, abp00k, aaa005, aaa302_1, abp014, abp015, aaa90y, atc9w8, atc9w2, abpzzz FROM tc9w3 WHERE aaa030=999063 ORDER BY atc9w0");

        // ---------- 公积金 省 ----------
        proc("PKG_保险人员增减.PRC_公积金人员增减", 5, new String[]{"999063", M, "1", USER, "22990299"});
        dump("tc9u-sheng", "SELECT atc9u0, baz001, aae002, atc900, aac001, aac003, atc9u1, atc9uy, aaa004, abp004, abp005, abp006, abp007, abp009, abp00v, abp00w, atc9u8, atc9u2, atc9uz, aaa100, aaa101, aae003, abpzzz FROM tc9u WHERE aaa030=999063 AND aaa100='22990299' ORDER BY atc9u0");
        dump("tc0a", "SELECT atc0a0, aae002, atc900, aac001, aac003, aaa303, aaa303_1, atc0a1, atc0a2, atc0a3, aae013, aae114, aaa020, aaa021, aaa001, atc90w FROM tc0a WHERE aaa030=999063 ORDER BY atc0a0");
        dump("tc9u_bp01", "SELECT baz001, aae002, atc900, aac001, aac003, abp002, abp003, abp004, abp005, abp006, abp007, abp00c, aaa100 FROM tc9u_bp01 WHERE aaa030=999063 ORDER BY baz001");
        dump("bp02", "SELECT baz001, aac003, ace10a, ace10b FROM tc9u_bp02 WHERE baz001 IN (20991901,20991902,20991903) ORDER BY baz001");
        // ---------- 公积金 市 ----------
        proc("PKG_保险人员增减.PRC_公积金人员增减", 5, new String[]{"999063", M, "1", USER, "22010201"});
        dump("tc9u-shi", "SELECT atc9u0, baz001, aae002, atc900, aac001, aac003, atc9u1, atc9uy, aaa004, abp004, abp005, abp006, abp007, abp009, abp00v, abp00w, atc9u8, atc9u2, atc9uz, aaa100, aaa101, aae003, abpzzz FROM tc9u WHERE aaa030=999063 AND aaa100='22010201' ORDER BY atc9u0");
        proc("PKG_保险人员增减.PRC_公积金报增员工", 5, new String[]{"20991312", M, "999063", "22990299", USER});
        dump("tc9u-p13", "SELECT atc9u0, aac003, atc9u1, atc9uy FROM tc9u WHERE aac001=20991222");

        // ---------- AA97 no-op 面 + COM_TC9W ----------
        proc("PKG_RCPQ.PRC_GENARATE_AA97", 2, new String[]{M, USER});
        proc("PKG_人才派遣.PRC_COM_TC9W", 7, new String[]{
            one("SELECT atc9w0 FROM tc9w WHERE aac001=20991229 AND ROWNUM=1"), "1", USER, "10101", "探针经办", "探针机构", "220100"});
        proc("PKG_人才派遣.PRC_COM_TC9W", 7, new String[]{"20999999", "1", USER, "10101", "探针经办", "探针机构", "220100"});
        dump("tb91", "SELECT atb910, atb91z, atb911, atb912, aae011 FROM tb91 WHERE atb911 IN ('31','32') OR atb910 IN (20991401,20991402) ORDER BY atb910");

exec("INSERT INTO tc90 (atc900, atb900, atb90r, atb930, aac001, aac003, aac002, aae00p, aae002, aab001, aab004, atc90c, aaa120, aaa407, aaa503, aaa501, atc905, aaa303, aac008, aac006) VALUES (20991320, 20991251, '3', 20991202, 20991231, '市补缴错', '22018319990101231', '1', 209901, 20991201, '增减探针单位', TO_DATE('20990106','yyyymmdd'), '22010201', '1', 209901, NULL, 3000, 3000, '01', TO_DATE('1999-01-21','yyyy-mm-dd'))");
        // ---------- 市公积金补缴 错面(aaa501 NULL→'01' 不可解析; 旧侧残插面=回滚语义差异, 台账化) ----------
        proc("PKG_保险人员增减.PRC_公积金人员增减", 5, new String[]{"999063", M, "1", USER, "22010201"});
        dump("tc9u-p21", "SELECT aac003, atc9u1 FROM tc9u WHERE aac001=20991231");
        dump("q3dbg", "SELECT t.baz001, t.ace10b, (SELECT COUNT(1) FROM tc9u x WHERE x.aaa030=999063 AND x.aaa100='22010201' AND x.aae002=209901 AND x.aac003=t.aac003 AND x.aac002=t.aac002) cnt, (SELECT x.atc9u1 FROM tc9u x WHERE x.aaa030=999063 AND x.aaa100='22010201' AND x.aae002=209901 AND x.aac003=t.aac003 AND ROWNUM=1) u1, (SELECT x.aac002 FROM tc9u x WHERE x.aaa030=999063 AND x.aaa100='22010201' AND ROWNUM=1) uac2 FROM tc9u_bp02 t WHERE baz001 IN (20991901,20991902,20991903) ORDER BY baz001");

        // ---------- 已回盘门 ----------
        exec("INSERT INTO tc9w (atc9w0, baz001, baz002, atc9w1, atc9w8, aaa100, aaa030, aae002, atc900, aac001) VALUES (20999901, 20999901, 20999901, '4', '4', '22010299', 999063, 209901, 20991301, 20991211)");
        proc("PKG_保险人员增减.PRC_社保人员增减", 5, new String[]{"999063", M, "1", USER, "22010299"});
        p("== probe done ==");
    }
}
