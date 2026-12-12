import java.sql.*;
/** 384 扩面枚举: VALID 包体×其过程×新侧交集底料. 输出 TSV: 包名|类型|状态|子对象名|参数数 */
public class DbPkgs {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_USER", "ccrcpq"), System.getenv("ORA_PASS"));
        // 1) 全部包体状态
        System.out.println("== PACKAGE BODY 状态总表");
        ResultSet r = c.createStatement().executeQuery(
            "SELECT object_name, status FROM user_objects WHERE object_type='PACKAGE BODY' ORDER BY object_name");
        int v = 0, inv = 0;
        StringBuilder valid = new StringBuilder();
        while (r.next()) {
            String n = r.getString(1), s = r.getString(2);
            if ("VALID".equals(s)) { v++; valid.append(n).append('\n'); } else inv++;
        }
        System.out.println("VALID=" + v + " INVALID=" + inv);
        System.out.println(valid);
        // 2) VALID 包内过程清单(去重·参数个数)
        System.out.println("== VALID 包过程清单(名|参数数|首IN参型)");
        PreparedStatement p = c.prepareStatement(
            "SELECT DISTINCT argument_name FROM user_arguments WHERE package_name=? AND object_name=? AND in_out='IN' AND position>0 ORDER BY argument_name");
        PreparedStatement q = c.prepareStatement(
            "SELECT DISTINCT object_name FROM user_arguments WHERE package_name=? ORDER BY object_name");
        for (String line : valid.toString().split("\n")) {
            if (line.trim().isEmpty()) continue;
            q.setString(1, line);
            ResultSet rq = q.executeQuery();
            while (rq.next()) {
                String obj = rq.getString(1);
                p.setString(1, line); p.setString(2, obj);
                ResultSet rp = p.executeQuery();
                StringBuilder args = new StringBuilder();
                int n = 0;
                while (rp.next()) { if (n > 0) args.append(','); args.append(rp.getString(1)); n++; }
                System.out.println(line + "|" + obj + "|" + n + "|" + args);
            }
        }
        c.close();
    }
}
