import java.sql.*;

/** 查 SYS_IMPORT.import_id→template_url 权威映射(.60 生产备份库), 核对新模板生成器的旧模板真身。 */
public class QImpTpl {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER","ccrcpq"), System.getenv("ORA_PASS"));
        String ids = "tb97_bp,tb97_bp01,tb97_bp02,tc04_bp,tc05_bp,tc06_bp,tc07_bp,tc30_bp,tc30_bp04," +
            "tc31_bp,tc32_bp,tc90_bp,tc90_bp2,tc90_bp3,tc90_bp4,tc93_ssbp01,td04_bp";
        StringBuilder in = new StringBuilder();
        for (String s : ids.split(",")) { if (in.length()>0) in.append(","); in.append("'").append(s).append("'"); }
        PreparedStatement ps = c.prepareStatement(
            "SELECT import_id, template_id, sheet_index, data_from, template_url, description " +
            "FROM sys_import WHERE import_id IN (" + in + ") ORDER BY import_id, sheet_index");
        ResultSet r = ps.executeQuery();
        while (r.next())
            System.out.println(r.getString(1) + " | tpl=" + r.getString(2) + " | sheet=" + r.getBigDecimal(3)
                + " | data_from=" + r.getBigDecimal(4) + " | url=" + r.getString(5) + " | desc=" + r.getString(6));
        c.close();
    }
}
