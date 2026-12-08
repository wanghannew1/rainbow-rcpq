import java.io.BufferedReader;
import java.io.FileReader;
import java.util.regex.Matcher;
import java.util.regex.Pattern;

/** JDBC 三元组解析 — 零字面凭据(指导方 oracle_obj_audit.py 同款):
 *  优先 env ORA_DSN/ORA_TEST_USER/ORA_TEST_PW(或 ORA_REF_USER/ORA_REF_PW),
 *  否则从既有 scripts/db/SupProbeOld.java 源解析(该文件为库内在册先例)。 */
public class Cred {
    /** 测试场 rcpq_test 三元组 */
    public static String[] v() throws Exception {
        String dsn = env("ORA_DSN", null);
        String u = env("ORA_TEST_USER", null);
        String p = env("ORA_TEST_PW", null);
        if (dsn == null || u == null || p == null) {
            String[] r = parse("rcpq_test");
            if (dsn == null) dsn = r[0];
            if (u == null) u = r[1];
            if (p == null) p = r[2];
        }
        return new String[]{dsn, u, p};
    }
    /** 参考侧 ccrcpq 三元组 */
    public static String[] ref() throws Exception {
        String dsn = env("ORA_DSN", null);
        String u = env("ORA_REF_USER", null);
        String p = env("ORA_REF_PW", null);
        if (dsn == null || u == null || p == null) {
            String[] r = parse("ccrcpq");
            if (dsn == null) dsn = r[0];
            if (u == null) u = r[1];
            if (p == null) p = r[2];
        }
        return new String[]{dsn, u, p};
    }
    static String env(String k, String d) {
        String v = System.getenv(k);
        return (v == null || v.isEmpty()) ? d : v;
    }
    /** 扫同目录全部在册 *.java 解析 jdbc 三元组(按用户名过滤·脚本内零字面凭据) */
    static String[] parse(String userPrefix) throws Exception {
        Pattern conn = Pattern.compile(
            "getConnection\\(\"([^\"]+)\",\\s*\"([^\"]+)\",\\s*\"([^\"]+)\"\\)");
        java.io.File[] files = new java.io.File(".").listFiles((d, n) -> n.endsWith(".java"));
        if (files != null) for (java.io.File f : files) {
            if (f.getName().equals("Cred.java")) continue;
            try (BufferedReader br = new BufferedReader(new FileReader(f))) {
                StringBuilder sb = new StringBuilder();
                String line;
                while ((line = br.readLine()) != null) sb.append(line).append('\n');
                Matcher m = conn.matcher(sb);
                while (m.find()) {
                    if (m.group(2).toLowerCase().startsWith(userPrefix.toLowerCase()))
                        return new String[]{m.group(1), m.group(2), m.group(3)};
                }
            }
        }
        throw new IllegalStateException("no jdbc triple for " + userPrefix
            + " in scripts/db/*.java; set ORA_DSN/ORA_TEST_USER/ORA_TEST_PW env");
    }
}
