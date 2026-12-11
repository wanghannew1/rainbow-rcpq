import java.sql.*;
/** 触发自动重编译试探: java DbTry <which>  (1=计算险金 2=FUN工资表 3=FUN管理费) */
public class DbTry {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv("ORA_PASS"));
        int w = Integer.parseInt(a[1]);
        try {
            CallableStatement cs;
            if (w == 1) {
                cs = c.prepareCall(
                    "DECLARE v_atc900 number := 69880; r_tc90 tc90%rowtype; r_xjbl tc01%rowtype; r_out tc01%rowtype; " +
                    " p_code number; p_msg varchar2(500); " +
                    "BEGIN SELECT * INTO r_tc90 FROM tc90 WHERE atc900 = v_atc900; " +
                    " PKG_人才派遣公共.PRC_计算险金(r_tc90, '202611', r_xjbl, r_out, p_code, p_msg); " +
                    " ? := p_code || '|' || p_msg; END;");
                cs.registerOutParameter(1, Types.VARCHAR);
                cs.execute();
                System.out.println("OK 计算险金 -> " + cs.getString(1));
            } else if (w == 2) {
                cs = c.prepareCall("{? = call PKG_RCPQ_TJ.FUN_工资表(?,?)}");
                cs.registerOutParameter(1, -10);
                cs.setString(2, "38973"); cs.setString(3, "202611");
                cs.execute();
                ResultSet r = (ResultSet) cs.getObject(1);
                int n = 0;
                while (r.next() && n < 3) n++;
                while (r.next()) n++;
                System.out.println("OK FUN_工资表 rows=" + n);
            } else {
                cs = c.prepareCall("{? = call PKG_RCPQ_TJ.FUN_管理费分项明细汇总(?)}");
                cs.registerOutParameter(1, -10);
                cs.setString(2, "202611");
                cs.execute();
                ResultSet r = (ResultSet) cs.getObject(1);
                int n = 0;
                while (r.next()) n++;
                System.out.println("OK FUN_管理费分项明细汇总 rows=" + n);
            }
        } catch (SQLException e) {
            System.out.println("FAIL [" + e.getErrorCode() + "] " + String.valueOf(e.getMessage()).trim().substring(0, Math.min(160, String.valueOf(e.getMessage()).trim().length())));
        }
        c.close();
    }
}
