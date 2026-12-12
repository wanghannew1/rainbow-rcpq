import java.sql.*;
import java.io.*;
/** 380 对比实测 Face2/3: Oracle .60 真值提取(旧系统大脑直调·全部只读).
 *  GET_ATC90D(签名回源 user_arguments 4 参)/PRC_计算险金(GoldenCalc 匿名块形)/
 *  FUN_工资表+FUN_管理费分项明细汇总(表函数 cursor). 输出 JSON lines.
 *  用法: java Cmp70Ora > work/ddcp380/380_ora_truth_run1.jsonl */
public class Cmp70Ora {
    static PrintStream out = System.out;
    /** PII 掩码(384 补: 首4+****+尾2, 短值首1+***; 真值落盘一律掩码, 原文只在本地 secret) */
    static String mask(String s) {
        if (s == null) return null;
        return s.length() <= 6 ? s.substring(0, 1) + "***"
            : s.substring(0, 4) + "****" + s.substring(s.length() - 2);
    }
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv("ORA_PASS"));

        // ── Face2a: PRC_GET_ATC90D ×5(逐例容错: .60 包体 INVALID 时报 ERR 行不中断) ──
        for (String d : new String[]{"2026-01-15", "2025-06-30", "2024-02-29", "2023-12-31", "2026-07-01"}) {
            try {
                CallableStatement cs = c.prepareCall("{call PKG_RCPQ_HM.PRC_GET_ATC90D(?,?,?,?)}");
                cs.setString(1, d);
                cs.registerOutParameter(2, Types.VARCHAR);
                cs.registerOutParameter(3, Types.NUMERIC);
                cs.registerOutParameter(4, Types.VARCHAR);
                cs.execute();
                out.println("{\"case\":\"atc90d\",\"in\":" + j(d) + ",\"out\":" + j(cs.getString(2))
                    + ",\"code\":" + cs.getLong(3) + ",\"msg\":" + j(cs.getString(4)) + "}");
                cs.close();
            } catch (SQLException e) {
                out.println("{\"case\":\"atc90d\",\"in\":" + j(d) + ",\"error\":[" + e.getErrorCode() + "],\"msg\":"
                    + j(String.valueOf(e.getMessage()).trim().substring(0, Math.min(120, String.valueOf(e.getMessage()).trim().length()))) + "}");
            }
        }

        // ── Face2b: PRC_计算险金 ×6(GoldenCalc 匿名块形·样本=同步镜像实取) ──
        java.util.List<String[]> ids = new java.util.ArrayList<>();
        ResultSet rs = c.createStatement().executeQuery(
            "SELECT atc900, aae002 FROM (SELECT atc900, aae002 FROM tc90 WHERE aae002 IN ('202611','202612') ORDER BY atc900) WHERE ROWNUM <= 6");
        while (rs.next()) ids.add(new String[]{rs.getString(1), rs.getString(2)});
        String[] fields = {"aaa301","aaa302","aaa303","aaa304","aaa305","aaa306","bba001","bba002","bba003","bba004","bba005",
            "atb90t","baa001","baa002","baa003","daa001","daa002","caa001","caa002","bba000","baa000","bba200","baa200","atc9eh",
            "atb90k","atb90l","atb90m","atb90n","atb90p","atb90q","atb90r","atb90s_dw","atb90s_gr"};
        for (String[] id : ids) {
            try {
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
                StringBuilder sb = new StringBuilder("{\"case\":\"xjj\",\"atc900\":" + j(id[0]) + ",\"aae002\":" + j(id[1])
                    + ",\"code\":" + cs.getLong(3) + ",\"msg\":" + j(cs.getString(4)));
                for (int i = 5; i <= 37; i++) {
                    Object v = cs.getObject(i);
                    sb.append(",\"").append(fields[i - 5]).append("\":").append(v == null ? "null" : "\"" + v.toString() + "\"");
                }
                out.println(sb.append("}").toString());
                cs.close();
            } catch (SQLException e) {
                out.println("{\"case\":\"xjj\",\"atc900\":" + j(id[0]) + ",\"error\":[" + e.getErrorCode() + "],\"msg\":"
                    + j(String.valueOf(e.getMessage()).trim().substring(0, Math.min(120, String.valueOf(e.getMessage()).trim().length()))) + "}");
            }
        }

        // ── Face3a: FUN_工资表(unit 38973/40518 @202611·管道表函数 SELECT 形·逐行全列) ──
        for (String unit : new String[]{"38973", "40518"}) {
            try {
                PreparedStatement p = c.prepareStatement(
                    "SELECT * FROM TABLE(PKG_RCPQ_TJ.FUN_工资表(?,?))");
                p.setString(1, unit);
                p.setString(2, "202611");
                ResultSet r = p.executeQuery();
                ResultSetMetaData md = r.getMetaData();
                int n = 0;
                while (r.next()) {
                    StringBuilder sb = new StringBuilder("{\"case\":\"gzb\",\"unit\":" + j(unit) + ",\"row\":[");
                    for (int i = 1; i <= md.getColumnCount(); i++) {
                        if (i > 1) sb.append(',');
                        Object v = r.getObject(i);
                        // 384 PII 补: 1-based i=8 AAC003/i=9 AAC002 落盘掩码
                        if (v != null && (i == 8 || i == 9)) v = mask(v.toString());
                        sb.append(v == null ? "null" : "\"" + v.toString().replace("\\", "\\\\").replace("\"", "\\\"") + "\"");
                    }
                    out.println(sb.append("]}").toString());
                    n++;
                }
                out.println("{\"case\":\"gzb_count\",\"unit\":" + j(unit) + ",\"n\":" + n + "}");
                r.close(); p.close();
            } catch (SQLException e) {
                out.println("{\"case\":\"gzb\",\"unit\":" + j(unit) + ",\"error\":[" + e.getErrorCode() + "],\"msg\":"
                    + j(String.valueOf(e.getMessage()).trim().substring(0, Math.min(120, String.valueOf(e.getMessage()).trim().length()))) + "}");
            }
        }

        // ── Face3b: FUN_管理费分项明细汇总('202611')·SELECT 形 ──
        try {
            PreparedStatement p = c.prepareStatement(
                "SELECT * FROM TABLE(PKG_RCPQ_TJ.FUN_管理费分项明细汇总(?))");
            p.setString(1, "202611");
            ResultSet r = p.executeQuery();
            ResultSetMetaData md = r.getMetaData();
            int n = 0;
            while (r.next()) {
                StringBuilder sb = new StringBuilder("{\"case\":\"glffl\",\"row\":[");
                for (int i = 1; i <= md.getColumnCount(); i++) {
                    if (i > 1) sb.append(',');
                    Object v = r.getObject(i);
                    sb.append(v == null ? "null" : "\"" + v.toString().replace("\\", "\\\\").replace("\"", "\\\"") + "\"");
                }
                out.println(sb.append("]}").toString());
                n++;
            }
            out.println("{\"case\":\"glffl_count\",\"n\":" + n + "}");
            r.close(); p.close();
        } catch (SQLException e) {
            out.println("{\"case\":\"glffl\",\"error\":[" + e.getErrorCode() + "],\"msg\":"
                + j(String.valueOf(e.getMessage()).trim().substring(0, Math.min(120, String.valueOf(e.getMessage()).trim().length()))) + "}");
        }
        c.close();
    }
    static String j(String s) {
        if (s == null) return "null";
        return "\"" + s.replace("\\", "\\\\").replace("\"", "\\\"") + "\"";
    }
}
