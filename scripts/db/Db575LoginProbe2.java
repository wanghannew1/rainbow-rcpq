import java.sql.*;
import java.io.*;
import java.net.*;
import java.util.*;

/** 单575 决定性实验 v2: 带 JSESSIONID 会话链(先 GET login.do?method=begin 取 cookie)
 *  后 POST j_unieap_security_check.do。只出 cookie 状态/跳转目标/页面标记, 明文零落盘。 */
public class Db575LoginProbe2 {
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
        System.out.println("leg1_stored=" + tryLogin("jiaq", pw, false));
        System.out.println("leg2_wrong=" + tryLogin("jiaq", pw + "x", false));
        System.out.println("leg3_unknown=" + tryLogin("no_such_user_575", pw, false));
    }
    static String tryLogin(String user, String pw, boolean dumpBody) throws Exception {
        CookieManager cm = new CookieManager();
        CookieHandler.setDefault(cm);
        // ① 会话前置
        HttpURLConnection s1 = (HttpURLConnection) new URL(
            "http://localhost:8091/rcpq/login.do?method=begin").openConnection();
        int c1 = s1.getResponseCode();
        s1.getHeaderFields(); // 触发 cookie 存入
        // ② 认证 POST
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
        String verdict = "http=" + code + " loc=" + (loc == null ? "null" :
            (loc.contains("method=error") ? "ERROR" : (loc.contains("method=login") ? "LOGIN_OK" : loc)));
        // ③ 成功腿跟一步到 method=login 看落地页标记(只取 title 行)
        if (loc != null && loc.contains("method=login")) {
            HttpURLConnection s2 = (HttpURLConnection) new URL(loc.startsWith("http") ? loc :
                "http://localhost:8091/rcpq" + (loc.startsWith("/") ? loc : "/" + loc)).openConnection();
            try (BufferedReader br = new BufferedReader(new InputStreamReader(
                s2.getInputStream(), "UTF-8"))) {
                String ln; int n = 0;
                while ((ln = br.readLine()) != null && n++ < 200)
                    if (ln.contains("<title>") || ln.contains("SESSION-TIMEOUT") || ln.contains("主页") || ln.contains("菜单"))
                        verdict += " body[" + ln.trim().substring(0, Math.min(80, ln.trim().length())) + "]";
            }
        }
        return verdict;
    }
}
