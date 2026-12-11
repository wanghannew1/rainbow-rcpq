import java.sql.*;
/** 真实费率险金样本对比: 旧(.60 匿名块) vs 打印供新侧同键; java DbTry3 */
public class DbTry3 {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv("ORA_PASS"));
        java.util.List<String[]> ids = new java.util.ArrayList<>();
        ResultSet rs = c.createStatement().executeQuery(
            "SELECT t.atc900, t.aae002 FROM tc90 t WHERE EXISTS (SELECT 1 FROM tc01 o WHERE o.atc900=t.atc900 AND nvl(o.bba001,0)>0) " +
            "AND ROWNUM <= 6 ORDER BY t.atc900");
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
                StringBuilder sb = new StringBuilder("{\"case\":\"xjj2\",\"atc900\":" + j(id[0]) + ",\"aae002\":" + j(id[1])
                    + ",\"code\":" + cs.getLong(3) + ",\"msg\":" + j(cs.getString(4)));
                for (int i = 5; i <= 37; i++) {
                    Object v = cs.getObject(i);
                    sb.append(",\"").append(fields[i - 5]).append("\":").append(v == null ? "null" : "\"" + v.toString() + "\"");
                }
                System.out.println(sb.append("}").toString());
                cs.close();
            } catch (SQLException e) {
                System.out.println("{\"case\":\"xjj2\",\"atc900\":" + j(id[0]) + ",\"error\":[" + e.getErrorCode() + "]}");
            }
        }
        c.close();
    }
    static String j(String s) {
        if (s == null) return "null";
        StringBuilder b = new StringBuilder("\"");
        for (char ch : s.toCharArray()) {
            if (ch == '\\') b.append("\\\\");
            else if (ch == '"') b.append("\\\"");
            else b.append(ch);
        }
        return b.append('"').toString();
    }
}
