import java.sql.*;
import java.io.*;
/** 384 扩面对拍: .60 旧真值提取(全部只读·旧侧零写).
 *  A组 FUN×5 行集(管道表函数 SELECT 形) / B组 标量族(F_GET_MONEY/F_GET_CHDATE/F_ID/SET_PARAM+GET_PARAM/
 *  获取节点的路径/计算平均工资) / C组 获取缴费比例_按员工+获取补退基数 / D组 计算险金门支月矩阵.
 *  PII(aac002/aac003) 落盘掩码, 真实入参另写 work/ddcp384/384_secret_inputs.json(不入仓).
 *  用法: java Cmp384Ora > scripts/ddcp384/384_ora_truth_run1.jsonl 2>work/ddcp384/384_ora_err.log */
public class Cmp384Ora {
    static PrintStream out = System.out;
    static FileWriter secret;
    static boolean secretFirst = true;

    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv("ORA_PASS"));
        secret = new FileWriter("work/ddcp384/384_secret_inputs.json");
        secret.write("[");
        // 包体状态前置(防 INVALID 连坐误判为行为差)
        ResultSet rs = c.createStatement().executeQuery(
            "SELECT object_name,status FROM user_objects WHERE object_type='PACKAGE BODY' " +
            "AND object_name IN ('PKG_人才派遣公共','PKG_RCPQ_TJ','PKG_COMMON','F','PKG_基本信息') ORDER BY object_name");
        while (rs.next()) out.println("{\"case\":\"pkg_status\",\"name\":" + j(rs.getString(1)) + ",\"status\":" + j(rs.getString(2)) + "}");
        rs.close();

        String[][] months = {
            {"202010", "city"}, {"202011", "city"}, {"202106", "city"}, {"202107", "city"},
            {"202109", "city"}, {"202110", "city"}, {"202112", "migrant"}, {"202201", "migrant"},
            {"202202", "city"}, {"202203", "city"}, {"202211", "any"}, {"202212", "any"}};

        // ── D组: 计算险金门支月矩阵(先采样后调用·样本含省/市对照) ──
        java.util.List<String[]> ids = new java.util.ArrayList<>();
        for (String[] m : months) {
            String cond;
            if (m[1].equals("migrant"))
                cond = " AND INSTR(NVL(aac008,'0'),'27')>0"; // run1 实测: +tc01 约束恒空, 放宽为仅农民工标记
            else if (m[1].equals("city"))
                cond = " AND SUBSTR(NVL(aaa110,'00'),3,2)<>'99' AND EXISTS(SELECT 1 FROM tc01 WHERE tc01.atc900=tc90.atc900 AND NVL(tc01.bba001,0)>0)";
            else
                cond = ""; // any: 该月任取(run1 实测 202211/202212 带 tc01 约束恒空)
            ResultSet r = c.createStatement().executeQuery(
                "SELECT atc900, aaa110, NVL(aac008,'0') FROM (SELECT atc900,aaa110,aac008 FROM tc90 WHERE aae002='" +
                m[0] + "'" + cond + " ORDER BY atc900) WHERE ROWNUM<=1");
            if (r.next()) {
                ids.add(new String[]{r.getString(1), m[0], r.getString(2), r.getString(3)});
            } else out.println("{\"case\":\"sample_miss\",\"month\":" + j(m[0]) + "}");
            r.close();
        }
        // 省医保对照 ×2(202106/202203·SUBSTR(aaa110,3,2)='99'·免 tc01 约束——384 run1 实测省样本+tc01 恒空)
        for (String m : new String[]{"202106", "202203"}) {
            ResultSet r = c.createStatement().executeQuery(
                "SELECT atc900 FROM (SELECT atc900 FROM tc90 WHERE aae002='" + m +
                "' AND SUBSTR(NVL(aaa110,'00'),3,2)='99' ORDER BY atc900) WHERE ROWNUM<=1");
            if (r.next()) ids.add(new String[]{r.getString(1), m, "省", "0"});
            r.close();
        }
        for (String[] id : ids) {
            try {
                // 与 Cmp70Ora Face2b 同形 37 参匿名块(纯计算·无写面)
                CallableStatement cs = c.prepareCall(
                    "DECLARE v_atc900 number := ?; r_tc90 tc90%rowtype; r_xjbl tc01%rowtype; r_out tc01%rowtype; " +
                    " p_code number; p_msg varchar2(500); " +
                    "BEGIN SELECT * INTO r_tc90 FROM tc90 WHERE atc900 = v_atc900; " +
                    " PKG_人才派遣公共.PRC_计算险金(r_tc90, ?, r_xjbl, r_out, p_code, p_msg); " +
                    " ? := p_code; ? := p_msg; " +
                    " ? := r_out.aaa301; ? := r_out.aaa302; ? := r_out.aaa303; ? := r_out.aaa304; ? := r_out.aaa305; ? := r_out.aaa306; " +
                    " ? := r_out.bba001; ? := r_out.bba002; ? := r_out.bba003; ? := r_out.bba004; ? := r_out.bba005; ? := r_out.atb90t; " +
                    " ? := r_out.baa001; ? := r_out.baa002; ? := r_out.baa003; ? := r_out.daa001; ? := r_out.daa002; " +
                    " ? := r_out.caa001; ? := r_out.caa002; ? := r_out.bba000; ? := r_out.baa000; ? := r_out.bba200; ? := r_out.baa200; ? := r_out.atc9eh; " +
                    " ? := r_out.atb90k; ? := r_out.atb90l; ? := r_out.atb90m; ? := r_out.atb90n; ? := r_out.atb90p; ? := r_out.atb90q; ? := r_out.atb90r; " +
                    " ? := r_out.atb90s_dw; ? := r_out.atb90s_gr; END;");
                cs.setLong(1, Long.parseLong(id[0]));
                cs.setString(2, id[1]);
                cs.registerOutParameter(3, Types.NUMERIC);
                cs.registerOutParameter(4, Types.VARCHAR);
                for (int i = 5; i <= 37; i++) cs.registerOutParameter(i, Types.NUMERIC);
                cs.execute();
                String[] fields = {"aaa301","aaa302","aaa303","aaa304","aaa305","aaa306","bba001","bba002","bba003","bba004","bba005",
                    "atb90t","baa001","baa002","baa003","daa001","daa002","caa001","caa002","bba000","baa000","bba200","baa200","atc9eh",
                    "atb90k","atb90l","atb90m","atb90n","atb90p","atb90q","atb90r","atb90s_dw","atb90s_gr"};
                StringBuilder sb = new StringBuilder("{\"case\":\"xjj\",\"atc900\":" + j(id[0]) + ",\"aae002\":" + j(id[1])
                    + ",\"aaa110\":" + j(id[2]) + ",\"aac008\":" + j(id[3]) + ",\"code\":" + cs.getLong(3) + ",\"msg\":" + j(cs.getString(4)));
                for (int i = 5; i <= 37; i++) {
                    Object v = cs.getObject(i);
                    sb.append(",\"").append(fields[i - 5]).append("\":").append(v == null ? "null" : "\"" + v.toString() + "\"");
                }
                out.println(sb.append("}").toString());
                cs.close();
            } catch (SQLException e) {
                out.println("{\"case\":\"xjj\",\"atc900\":" + j(id[0]) + ",\"aae002\":" + j(id[1]) + ",\"error\":[" + e.getErrorCode() + "]}");
            }
        }

        // ── C组a: 获取缴费比例_按员工(13 OUT VARCHAR + code/msg·纯查询) ──
        java.util.List<String[]> rates = new java.util.ArrayList<>();
        ResultSet r = c.createStatement().executeQuery(
            "SELECT atc900, aae002 FROM (SELECT t.atc900, t.aae002 FROM tc90 t WHERE EXISTS(SELECT 1 FROM tc01 o WHERE o.atc900=t.atc900 AND NVL(o.bba001,0)>0) ORDER BY t.atc900) WHERE ROWNUM<=4");
        while (r.next()) rates.add(new String[]{r.getString(1), r.getString(2)});
        r.close();
        r = c.createStatement().executeQuery(
            "SELECT atc900, aae002 FROM (SELECT t.atc900,t.aae002 FROM tc90 t WHERE t.aae002 IN ('202611','202606') AND EXISTS(SELECT 1 FROM tc01 o WHERE o.atc900=t.atc900 AND NVL(o.bba001,0)>0) ORDER BY t.aae002 DESC, t.atc900) WHERE ROWNUM<=2");
        while (r.next()) rates.add(new String[]{r.getString(1), r.getString(2)});
        r.close();
        String[] rateFields = {"atb90k","atb90l","atb90m","atb90n","atb90n_j","atb90o","atb90p","atb90q","atb90r","atb90s_dw","atb90s_gr","aaa399"};
        for (String[] id : rates) {
            try {
                CallableStatement cs = c.prepareCall(
                    "DECLARE v_atc900 number := ?; r_tc90 tc90%rowtype; " +
                    "BEGIN SELECT * INTO r_tc90 FROM tc90 WHERE atc900=v_atc900; " +
                    "PKG_人才派遣公共.PRC_获取缴费比例_按员工(r_tc90, ?, ?,?,?,?,?,?,?,?,?,?,?,?,?,?); END;");
                cs.setLong(1, Long.parseLong(id[0]));
                cs.setString(2, id[1]);
                for (int i = 3; i <= 14; i++) cs.registerOutParameter(i, Types.VARCHAR); // 12 比例 OUT
                cs.registerOutParameter(15, Types.NUMERIC); // PRM_CODE
                cs.registerOutParameter(16, Types.VARCHAR); // PRM_MSG
                cs.execute();
                StringBuilder sb = new StringBuilder("{\"case\":\"payrate\",\"atc900\":" + j(id[0]) + ",\"aae002\":" + j(id[1])
                    + ",\"code\":" + cs.getLong(15) + ",\"msg\":" + j(cs.getString(16)));
                for (int i = 0; i < 12; i++) {
                    Object v = cs.getObject(3 + i);
                    sb.append(",\"").append(rateFields[i]).append("\":").append(v == null ? "null" : "\"" + v.toString() + "\"");
                }
                out.println(sb.append("}").toString());
                cs.close();
            } catch (SQLException e) {
                out.println("{\"case\":\"payrate\",\"atc900\":" + j(id[0]) + ",\"aae002\":" + j(id[1]) + ",\"error\":[" + e.getErrorCode() + "]}");
            }
        }

        // ── C组b: 获取补退基数(6 OUT NUMBER·纯查询) ──
        // run2 勘误: atc900=月度流水号(GROUP BY 恒 COUNT=1) → 改取「有旧年行且有现行」的合同
        java.util.List<String> bts = new java.util.ArrayList<>();
        r = c.createStatement().executeQuery(
            "SELECT atc900 FROM (SELECT t.atc900 FROM tc90 t WHERE t.aae002='202611' AND EXISTS(SELECT 1 FROM tc90 t2 WHERE t2.aac001=t.aac001 AND t2.aae002<='202400') ORDER BY t.atc900) WHERE ROWNUM<=2");
        while (r.next()) bts.add(r.getString(1));
        r.close();
        for (String atc : bts) for (String nf : new String[]{"2025", "2026"}) {
            try {
                CallableStatement cs = c.prepareCall(
                    "{call PKG_人才派遣公共.PRC_获取补退基数(?,?,?,?,?,?,?,?,?,?)}");
                cs.setString(1, atc);
                cs.setString(2, nf);
                for (int i = 3; i <= 8; i++) cs.registerOutParameter(i, Types.NUMERIC);
                cs.registerOutParameter(9, Types.NUMERIC);
                cs.registerOutParameter(10, Types.VARCHAR);
                cs.execute();
                String[] fs = {"aaa301","aaa302","aaa303","aaa304","aaa305","aaa306"};
                StringBuilder sb = new StringBuilder("{\"case\":\"btjs\",\"atc900\":" + j(atc) + ",\"nf\":" + j(nf)
                    + ",\"code\":" + cs.getLong(9) + ",\"msg\":" + j(cs.getString(10)));
                for (int i = 0; i < 6; i++) {
                    Object v = cs.getObject(3 + i);
                    sb.append(",\"").append(fs[i]).append("\":").append(v == null ? "null" : "\"" + v.toString() + "\"");
                }
                out.println(sb.append("}").toString());
                cs.close();
            } catch (SQLException e) {
                out.println("{\"case\":\"btjs\",\"atc900\":" + j(atc) + ",\"nf\":" + j(nf) + ",\"error\":[" + e.getErrorCode() + "]}");
            }
        }

        // ── A组: FUN×5 行集(SELECT * FROM TABLE 形·列名由 ResultSetMetaData) ──
        // run1 勘误: 38973/40518 是 atb930 键域; FUN_员工年收入/往来款 用 aab001 键域 → 真实 aab001 实取
        java.util.List<String> units = new java.util.ArrayList<>();
        r = c.createStatement().executeQuery(
            "SELECT aab001 FROM (SELECT DISTINCT aab001 FROM tc93 WHERE aae002='202611' AND aab001 IS NOT NULL ORDER BY aab001) WHERE ROWNUM<=2");
        while (r.next()) units.add(r.getString(1));
        r.close();
        funRows(c, "rytj", "PKG_RCPQ_TJ.FUN_人员统计(?,?,?)",
            new String[][]{{"202611","1","all"},{"202611","2","sb"},{"202611","2","all"}}, false);
        // run2 勘误: FUN_员工年收入统计表 的 PRM_AAE002='beg;end' 分号串(INSTR 切分), 单月串恒空集
        String[][] nsrArgs = new String[units.size()][];
        for (int i = 0; i < units.size(); i++) nsrArgs[i] = new String[]{units.get(i), "202511;202611"};
        funRows(c, "nsr", "PKG_RCPQ_TJ.FUN_员工年收入统计表(?,?)", nsrArgs, true);
        String[][] wlkArgs = new String[units.size() + 1][];
        for (int i = 0; i < units.size(); i++) wlkArgs[i] = new String[]{"202511", "202611", units.get(i)};
        wlkArgs[units.size()] = new String[]{"202511", "202611", "null"};
        funRows(c, "wlk", "PKG_RCPQ_TJ.FUN_往来款分类统计(?,?,?)", wlkArgs, false);
        funRows(c, "ndrs", "PKG_RCPQ_TJ.FUN_年平均人数统计(?,?)",
            new String[][]{{"202601","202611"},{"202511","202611"}}, false);
        funRows(c, "glfl", "PKG_RCPQ_TJ.FUN_管理费分类统计(?,?)",
            new String[][]{{"202601","202611"},{"202511","202611"}}, false);

        // ── B组a: F_GET_MONEY / F_GET_CHDATE / F_ID(纯函数 SELECT 形) ──
        Object[][] moneyCases = {
            {123.45, 1}, {123.45, 2}, {123.45, 3}, {123.45, 4}, {123.45, 5}, {123.45, 6}, {123.45, 7},
            {0.05, 1}, {0.05, 2}, {1000.0, 4}, {null, 3}, {-5.2, 1}, {0.0, 1}, {123.45, 0}};
        for (Object[] mc : moneyCases) {
            try {
                PreparedStatement p = c.prepareStatement("SELECT F.F_GET_MONEY(?,?) FROM DUAL");
                if (mc[0] == null) p.setNull(1, Types.NUMERIC); else p.setBigDecimal(1, new java.math.BigDecimal(mc[0].toString()));
                p.setInt(2, ((Number) mc[1]).intValue());
                ResultSet rr = p.executeQuery(); rr.next();
                out.println("{\"case\":\"fmoney\",\"in\":[" + (mc[0] == null ? "null" : mc[0]) + "," + mc[1] + "],\"result\":" + j(rr.getString(1)) + "}");
                rr.close(); p.close();
            } catch (SQLException e) { out.println("{\"case\":\"fmoney\",\"in\":[" + mc[0] + "," + mc[1] + "],\"error\":[" + e.getErrorCode() + "]}"); }
        }
        String[][] chdateCases = {
            {"20261115", ""}, {"20261115", "x"}, {"20261115", "y"}, {"20261115", "m"},
            {"202611", "m"}, {"abc", "y"}, {"2026", "y"}, {"20261231", "d"}};
        for (String[] cc : chdateCases) {
            try {
                PreparedStatement p = c.prepareStatement("SELECT F.F_GET_CHDATE(?,?) FROM DUAL");
                p.setString(1, cc[0]); p.setString(2, cc[1]);
                ResultSet rr = p.executeQuery(); rr.next();
                out.println("{\"case\":\"chdate\",\"in\":[" + j(cc[0]) + "," + j(cc[1]) + "],\"result\":" + j(rr.getString(1)) + "}");
                rr.close(); p.close();
            } catch (SQLException e) { out.println("{\"case\":\"chdate\",\"error\":[" + e.getErrorCode() + "]}"); }
        }
        try {
            PreparedStatement p = c.prepareStatement("SELECT F.F_GET_CHDATE(?,?) FROM DUAL");
            p.setNull(1, Types.VARCHAR); p.setString(2, "y");
            ResultSet rr = p.executeQuery(); rr.next();
            out.println("{\"case\":\"chdate\",\"in\":[null,\"y\"],\"result\":" + j(rr.getString(1)) + "}");
            rr.close(); p.close();
        } catch (SQLException e) { out.println("{\"case\":\"chdate\",\"error\":[" + e.getErrorCode() + "]}"); }
        String[] idCases = {"110101199001010018", "110101900101001", "110101199001010019", "123"};
        for (String idv : idCases) {
            try {
                PreparedStatement p = c.prepareStatement("SELECT PKG_COMMON.F_ID(?) FROM DUAL");
                p.setString(1, idv);
                ResultSet rr = p.executeQuery(); rr.next();
                out.println("{\"case\":\"fid\",\"in\":" + j(idv) + ",\"result\":" + j(rr.getString(1)) + "}");
                rr.close(); p.close();
            } catch (SQLException e) { out.println("{\"case\":\"fid\",\"in\":" + j(idv) + ",\"error\":[" + e.getErrorCode() + "]}"); }
        }

        // ── B组b: SET_PARAM/GET_PARAM 会话对(函数形·run1 勘误: SET_PARAM 是 FUNCTION 非 PROCEDURE) ──
        for (String v : new String[]{"42", "7"}) {
            try {
                CallableStatement cs = c.prepareCall("BEGIN ? := PKG_COMMON.SET_PARAM(?); ? := PKG_COMMON.GET_PARAM; END;");
                cs.registerOutParameter(1, Types.NUMERIC);
                cs.setInt(2, Integer.parseInt(v));
                cs.registerOutParameter(3, Types.NUMERIC);
                cs.execute();
                out.println("{\"case\":\"setparam\",\"in\":" + v + ",\"set_ret\":" + cs.getLong(1) + ",\"get\":" + cs.getLong(3) + "}");
                cs.close();
            } catch (SQLException e) { out.println("{\"case\":\"setparam\",\"in\":" + v + ",\"error\":[" + e.getErrorCode() + "]}"); }
        }

        // ── B组c: 获取节点的路径(3 OUT·纯查询·run1 勘误: 父列=PARENTID/ID 非猜的 AAB024) ──
        java.util.List<String> paths = new java.util.ArrayList<>();
        r = c.createStatement().executeQuery(
            "SELECT aab001 FROM (SELECT aab001 FROM ab01 WHERE parentid IS NOT NULL AND EXISTS(SELECT 1 FROM ab01 p WHERE p.id=ab01.parentid) ORDER BY aab001) WHERE ROWNUM<=2");
        while (r.next()) paths.add(r.getString(1));
        r.close();
        for (String u : paths) {
            try {
                CallableStatement cs = c.prepareCall("{call PKG_基本信息.PRC_获取节点的路径(?,?,?,?)}");
                cs.setString(1, u);
                cs.registerOutParameter(2, Types.VARCHAR);
                cs.registerOutParameter(3, Types.NUMERIC);
                cs.registerOutParameter(4, Types.VARCHAR);
                cs.execute();
                out.println("{\"case\":\"path\",\"in\":" + j(u) + ",\"path\":" + j(cs.getString(2))
                    + ",\"code\":" + cs.getLong(3) + ",\"msg\":" + j(cs.getString(4)) + "}");
                cs.close();
            } catch (SQLException e) { out.println("{\"case\":\"path\",\"in\":" + j(u) + ",\"error\":[" + e.getErrorCode() + "]}"); }
        }

        // ── B组d: 计算平均工资(PRM_AAC003/PRM_AAC002/PRM_KSNY/PRM_JSNY/PRM_LB·视图纯查询) ──
        java.util.List<String[]> ppl = new java.util.ArrayList<>();
        r = c.createStatement().executeQuery(
            "SELECT aac002, aac003 FROM (SELECT DISTINCT aac002, aac003 FROM v_tc93_tc9aa WHERE aae002='202611' ORDER BY aac002) WHERE ROWNUM<=2");
        while (r.next()) ppl.add(new String[]{r.getString(1), r.getString(2)});
        r.close();
        for (String[] pp : ppl) for (String lb : new String[]{"1", "2"}) {
            try {
                CallableStatement cs = c.prepareCall("{call PKG_人才派遣公共.PRC_计算平均工资(?,?,?,?,?,?,?,?)}");
                cs.setString(1, pp[1]); cs.setString(2, pp[0]);
                cs.setString(3, "202511"); cs.setString(4, "202611"); cs.setString(5, lb);
                cs.registerOutParameter(6, Types.VARCHAR);
                cs.registerOutParameter(7, Types.NUMERIC);
                cs.registerOutParameter(8, Types.VARCHAR);
                cs.execute();
                // 真实 aac002/aac003 → secret(本地); 落盘 jsonl 掩码
                writeSecret(new String[]{"pjgz", pp[0], pp[1], "202511", "202611", lb});
                out.println("{\"case\":\"pjgz\",\"aac002\":" + j(mask(pp[0])) + ",\"aac003\":" + j(mask(pp[1]))
                    + ",\"ksny\":\"202511\",\"jsny\":\"202611\",\"lb\":" + j(lb)
                    + ",\"pjgz\":" + j(cs.getString(6)) + ",\"code\":" + cs.getLong(7) + ",\"msg\":" + j(cs.getString(8)) + "}");
                cs.close();
            } catch (SQLException e) { out.println("{\"case\":\"pjgz\",\"error\":[" + e.getErrorCode() + "]}"); }
        }

        secret.write("]"); secret.close();
        c.close();
        out.println("{\"case\":\"done\"}");
    }

    static void funRows(Connection c, String tag, String call, String[][] argsets, boolean personPii) throws Exception {
        for (String[] args : argsets) {
            try {
                PreparedStatement p = c.prepareStatement("SELECT * FROM TABLE(" + call + ")");
                for (int i = 0; i < args.length; i++) p.setString(i + 1, args[i]);
                ResultSet rr = p.executeQuery();
                ResultSetMetaData md = rr.getMetaData();
                StringBuilder cols = new StringBuilder("[");
                int[] pii = new int[md.getColumnCount()]; // 1=掩码
                for (int i = 1; i <= md.getColumnCount(); i++) {
                    if (i > 1) cols.append(',');
                    String cn = md.getColumnLabel(i);
                    cols.append(j(cn));
                    String U = cn.toUpperCase();
                    if (personPii && (U.equals("AAC002") || U.equals("AAC003"))) pii[i - 1] = 1;
                }
                cols.append(']');
                int n = 0;
                while (rr.next()) {
                    StringBuilder sb = new StringBuilder("{\"case\":\"" + tag + "\",\"args\":[");
                    for (int i = 0; i < args.length; i++) { if (i > 0) sb.append(','); sb.append(j(args[i])); }
                    sb.append("],\"cols\":").append(cols).append(",\"row\":[");
                    for (int i = 1; i <= md.getColumnCount(); i++) {
                        if (i > 1) sb.append(',');
                        Object v = rr.getObject(i);
                        String s = v == null ? null : v.toString();
                        if (pii[i - 1] == 1 && s != null) {
                            writeSecret(new String[]{tag + "_row", String.valueOf(n), String.valueOf(i - 1), s});
                            s = mask(s);
                        }
                        sb.append(s == null ? "null" : "\"" + s.replace("\\", "\\\\").replace("\"", "\\\"") + "\"");
                    }
                    out.println(sb.append("]}").toString());
                    n++;
                }
                StringBuilder ab = new StringBuilder("[");
                for (int i = 0; i < args.length; i++) { if (i > 0) ab.append(','); ab.append(j(args[i])); }
                out.println("{\"case\":\"" + tag + "_count\",\"args\":" + ab.append("],\"n\":").append(n).append("}"));
                rr.close(); p.close();
            } catch (SQLException e) {
                StringBuilder ab = new StringBuilder("[");
                for (int i = 0; i < args.length; i++) { if (i > 0) ab.append(','); ab.append(j(args[i])); }
                out.println("{\"case\":\"" + tag + "\",\"args\":" + ab.append("],\"error\":[").append(e.getErrorCode()).append("]}"));
            }
        }
    }

    static void writeSecret(String[] rec) throws IOException {
        if (!secretFirst) secret.write(",");
        secretFirst = false;
        StringBuilder sb = new StringBuilder("[");
        for (int i = 0; i < rec.length; i++) { if (i > 0) sb.append(','); sb.append(j(rec[i])); }
        secret.write(sb.append("]").toString());
    }

    /** PII 稳定掩码: 首保留4 + '****' + 尾保留2(判等面: 双侧同掩码恒可对拍) */
    static String mask(String s) {
        if (s == null) return null;
        if (s.length() <= 6) return s.substring(0, 1) + "***";
        return s.substring(0, 4) + "****" + s.substring(s.length() - 2);
    }

    static String j(String s) {
        if (s == null) return "null";
        return "\"" + s.replace("\\", "\\\\").replace("\"", "\\\"") + "\"";
    }
}
