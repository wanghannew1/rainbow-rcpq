import java.sql.*;
import java.io.*;

/** 259 〇3 考据件: BAZ001/BAZ002 消费方全仓扫描(PL/SQL 面·只读)。
 *  三面: user_source(包体/过程/函数) + user_views(视图投影) + user_triggers(触发器)。
 *  输出到指定文件, 逐行 type|name|line|text 供读/写分类。 */
public class ScanBaz {
    public static void main(String[] a) throws Exception {
        String[] cred = Cred.v();
        Class.forName("oracle.jdbc.driver.OracleDriver");
        PrintWriter out = new PrintWriter(new OutputStreamWriter(
            new FileOutputStream(a[0]), "UTF-8"));
        Connection c = DriverManager.getConnection(cred[0], cred[1], cred[2]);
        Statement s = c.createStatement();

        out.println("== A. user_source (UPPER(text) LIKE '%BAZ00%') ==");
        ResultSet r = s.executeQuery(
            "SELECT type, name, line, text FROM user_source " +
            "WHERE UPPER(text) LIKE '%BAZ00%' ORDER BY type, name, line");
        while (r.next())
            out.println(r.getString(1) + "|" + r.getString(2) + "|" + r.getInt(3)
                + "|" + r.getString(4).replaceAll("\r", "").trim());
        r.close();

        out.println();
        out.println("== B. user_views (text LIKE '%BAZ00%'·Java 侧过滤·LONG 不可进 WHERE) ==");
        r = s.executeQuery("SELECT view_name, text FROM user_views ORDER BY view_name");
        while (r.next()) {
            String t = r.getString(2);
            if (t != null && t.toUpperCase().contains("BAZ00"))
                out.println("VIEW|" + r.getString(1));
        }
        r.close();

        out.println();
        out.println("== C. user_triggers (body LIKE '%BAZ00%'·Java 侧过滤) ==");
        r = s.executeQuery(
            "SELECT trigger_name, table_name, trigger_body FROM user_triggers " +
            "ORDER BY trigger_name");
        while (r.next()) {
            String t = r.getString(3);
            if (t != null && t.toUpperCase().contains("BAZ00"))
                out.println("TRIGGER|" + r.getString(1) + "|" + r.getString(2));
        }
        r.close();

        out.close(); s.close(); c.close();
        System.out.println("done -> " + a[0]);
    }
}
