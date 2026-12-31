import java.sql.*;
import java.io.*;
import java.net.*;
import java.util.*;

/** 单575 v3: replicate login.jsp:45-56 submit_form()——hidden_j_username=j_username值
 *  ('\b' join 单元素=纯账名) + hidden_j_password=j_password值, hidden_logonform 提交。 */
public class Db575LoginProbe3 {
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
        System.out.println("leg1_stored=" + tryLogin("jiaq", pw));
        System.out.println("leg2_wrong=" + tryLogin("jiaq", pw + "x"));
        System.out.println("leg3_unknown=" + tryLogin("no_such_user_575", pw));
    }
    static String tryLogin(String user, String pw) throws Exception {
        CookieManager cm = new CookieManager();
        CookieHandler.setDefault(cm);
        HttpURLConnection s1 = (HttpURLConnection) new URL(
            "http://localhost:8091/rcpq/login.do?method=begin").openConnection();
        s1.getResponseCode(); s1.getHeaderFields();
        HttpURLConnection con = (HttpURLConnection) new URL(
            "http://localhost:8091/rcpq/j_unieap_security_check.do").openConnection();
        con.setRequestMethod("POST");
        con.setInstanceFollowRedirects(false);
        con.setDoOutput(true);
        String body = "hidden_j_username=" + URLEncoder.encode(user, "UTF-8")
            + "&hidden_j_password=" + URLEncoder.encode(pw, "UTF-8");
        con.setRequestProperty("Content-Type", "application/x-www-form-urlencoded");
        byte[] b = body.getBytes("UTF-8");
        try (OutputStream os = con.getOutputStream()) { os.write(b); }
        int code = con.getResponseCode();
        String loc = con.getHeaderField("Location");
        String verdict = "http=" + code + " loc=" + (loc == null ? "null" :
            (loc.contains("method=error") ? "ERROR" : (loc.contains("method=login") ? "LOGIN_OK" : loc)));
        if (loc != null && !loc.contains("error")) {
            String u = loc.startsWith("http") ? loc : "http://localhost:8091" + (loc.startsWith("/") ? "" : "/rcpq/") + loc;
            HttpURLConnection s2 = (HttpURLConnection) new URL(u).openConnection();
            try (BufferedReader br = new BufferedReader(new InputStreamReader(
                s2.getInputStream(), "UTF-8"))) {
                String ln; int n = 0;
                while ((ln = br.readLine()) != null && n++ < 300)
                    if (ln.contains("<title>") || ln.contains("userunit_aae011"))
                        verdict += " body[" + ln.trim().substring(0, Math.min(60, ln.trim().length())) + "]";
            }
        }
        return verdict;
    }
}
