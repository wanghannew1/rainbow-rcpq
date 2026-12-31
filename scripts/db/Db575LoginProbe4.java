import java.sql.*;
import java.io.*;
import java.net.*;
import java.util.*;

/** 单575 v4: dump POST 响应体前 800 字节定谳落点。 */
public class Db575LoginProbe4 {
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
        for (Map.Entry<String, java.util.List<String>> e : con.getHeaderFields().entrySet())
            if (!e.getKey().equalsIgnoreCase("Set-Cookie")) System.out.println("H " + e.getKey() + ": " + e.getValue());
        try (BufferedReader br = new BufferedReader(new InputStreamReader(
            con.getErrorStream() != null ? con.getErrorStream() : con.getInputStream(), "UTF-8"))) {
            char[] buf = new char[800];
            int n = br.read(buf);
            System.out.println("BODY[:800]=\n" + (n > 0 ? new String(buf, 0, n) : "(empty)"));
        }
    }
}
