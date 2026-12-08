import java.sql.*;
public class Gate3RefCheck {
    public static void main(String[] a) throws Exception {
        Class.forName("oracle.jdbc.driver.OracleDriver");
        String[] cred = Cred.ref();
        Connection c = DriverManager.getConnection(cred[0], cred[1], cred[2]);
        String[] ps = {"PRC_协议终止中止审核","PRC_协议终止审核"};
        for (String p : ps) {
            PreparedStatement q = c.prepareStatement("SELECT owner, object_name, procedure_name FROM all_procedures WHERE procedure_name=?");
            q.setString(1, p.toUpperCase());
            ResultSet r = q.executeQuery();
            boolean f = false;
            while (r.next()) { System.out.println("REF " + p + " -> " + r.getString(1) + "." + r.getString(2) + "." + r.getString(3)); f = true; }
            if (!f) System.out.println("REF " + p + " -> ABSENT");
        }
        c.close();
    }
}
