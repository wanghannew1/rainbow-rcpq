import java.sql.*;
import java.io.*;
import java.net.*;
import java.util.*;

/** 单575 v5: POST 响应体 NPE 修(getErrorStream null=200 正常体) + 全 cookie 链观察。 */
public class Db575LoginProbe5 {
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
        String body = "hidden_j_username=jiaq&hidden_j_password=" + URLEncoder.encode(pw, "UTF-8");
        con.setRequestProperty("Content-Type", "application/x-www-form-urlencoded");
        try (OutputStream os = con.getOutputStream()) { os.write(body.getBytes("UTF-8")); }
        System.out.println("code=" + con.getResponseCode());
        InputStream is = con.getInputStream();
        try (BufferedReader br = new BufferedReader(new InputStreamReader(is, "UTF-8"))) {
            StringBuilder sb = new StringBuilder();
            char[] buf = new char[2000]; int n;
            while ((n = br.read(buf)) > 0 && sb.length() < 2000) sb.append(buf, 0, n);
            String s = sb.toString().replaceAll("\\s+", " ");
            System.out.println("BODY=" + s.substring(0, Math.min(900, s.length())));
        }
        System.out.println("COOKIES=" + cm.getCookieStore().getCookies().stream()
            .map(k -> k.getName() + "(len" + k.getValue().length() + ")").collect(java.util.stream.Collectors.joining(",")));
    }
}
