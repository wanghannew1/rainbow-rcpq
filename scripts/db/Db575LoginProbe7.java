import java.sql.*;
import java.io.*;
import java.net.*;
import java.util.*;

/** 单575 v7: 会话身份三路判据——index.jsp body 头 400 字 + RootMenu.jsp + menu Servlet。
 *  目标=找到登录后才会渲染的 userunit_aae011 面。明文零落盘。 */
public class Db575LoginProbe7 {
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
        System.out.println("leg1_stored_pw : " + run("jiaq", pw));
        System.out.println("leg2_wrong_pw  : " + run("jiaq", pw + "x"));
    }
    static String run(String user, String pw) throws Exception {
        CookieManager cm = new CookieManager();
        CookieHandler.setDefault(cm);
        postCheck("http://localhost:8091/rcpq/j_unieap_security_check.do",
            "j_username=" + URLEncoder.encode(user, "UTF-8") + "&j_password=" + URLEncoder.encode(pw, "UTF-8"));
        String[] paths = {"http://localhost:8091/rcpq/console/pages/index.jsp",
                          "http://localhost:8091/rcpq/lemis/pages/menu/RootMenu.jsp"};
        StringBuilder sb = new StringBuilder();
        for (String p : paths) {
            HttpURLConnection idx = (HttpURLConnection) new URL(p).openConnection();
            int code = idx.getResponseCode();
            StringBuilder body = new StringBuilder();
            try (BufferedReader br = new BufferedReader(new InputStreamReader(idx.getInputStream(), "UTF-8"))) {
                String ln; int n = 0;
                while ((ln = br.readLine()) != null && n++ < 120) {
                    if (ln.contains("userunit_aae011")) body.append(" MARKER[").append(ln.trim().substring(0, Math.min(100, ln.trim().length()))).append("]");
                }
            }
            sb.append(p.substring(24)).append(" -> ").append(code).append(body);
        }
        return sb.toString();
    }
    static void postCheck(String url, String body) throws Exception {
        HttpURLConnection con = (HttpURLConnection) new URL(url).openConnection();
        con.setRequestMethod("POST");
        con.setInstanceFollowRedirects(true);
        con.setDoOutput(true);
        con.setRequestProperty("Content-Type", "application/x-www-form-urlencoded");
        try (OutputStream os = con.getOutputStream()) { os.write(body.getBytes("UTF-8")); }
        con.getResponseCode();
        InputStream is = con.getInputStream();
        byte[] b = new byte[4096]; while (is.read(b) > 0) {}
    }
}
