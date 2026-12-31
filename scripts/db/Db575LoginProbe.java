import java.sql.*;
import java.io.*;
import java.net.*;
import java.util.*;

/** 单575 决定性实验: USER_PASSWORD 是否明文形态——以库内存储串原样 POST 8091
 *  j_unieap_security_check.do, 只出 PASS/FAIL, 明文零落盘零打印。 */
public class Db575LoginProbe {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        Connection c = DriverManager.getConnection(
            "jdbc:oracle:thin:@172.16.0.60:1521:orcl",
            System.getenv().getOrDefault("ORA_TEST_USER", "rcpq_test"),
            System.getenv("ORA_TEST_PW") != null ? System.getenv("ORA_TEST_PW") : "rcpq_test_2026");
        String pw = null;
        try (ResultSet r = c.createStatement().executeQuery(
            "SELECT user_password FROM up_org_user WHERE user_account='jiaq'")) {
            if (r.next()) pw = r.getString(1);
        }
        System.out.println("stored_len=" + pw.length());
        // 腿1: 存储串原样提交 → PASS 即明文形态(存储值=有效口令)
        System.out.println("leg1_stored_as_password=" + tryLogin("jiaq", pw));
        // 腿2: 错误口令 → 预期 FAIL(排除任何后门)
        System.out.println("leg2_wrong_password=" + tryLogin("jiaq", pw + "x"));
        // 腿3: 不存在账号 → 预期 FAIL
        System.out.println("leg3_unknown_account=" + tryLogin("no_such_user_575", "whatever"));
    }
    static String tryLogin(String user, String pw) throws Exception {
        HttpURLConnection con = (HttpURLConnection) new URL(
            "http://localhost:8091/rcpq/j_unieap_security_check.do").openConnection();
        con.setRequestMethod("POST");
        con.setInstanceFollowRedirects(false);
        con.setDoOutput(true);
        String body = "j_username=" + URLEncoder.encode(user, "UTF-8")
            + "&j_password=" + URLEncoder.encode(pw, "UTF-8");
        con.setRequestProperty("Content-Type", "application/x-www-form-urlencoded");
        byte[] b = body.getBytes("UTF-8");
        try (OutputStream os = con.getOutputStream()) { os.write(b); }
        int code = con.getResponseCode();
        String loc = con.getHeaderField("Location");
        return "http=" + code + " loc=" + (loc == null ? "null" : (loc.contains("error") || loc.contains("login.do?method=error") ? "ERROR_URL" : "OTHER"));
    }
}
