import java.sql.*;
/** 384 数据面对拍: argv[0]=SQL, 打印制表分行 */
public class DbQ2 { public static void main(String[] a) throws Exception {
  Class.forName("oracle.jdbc.driver.OracleDriver");
  Connection c = DriverManager.getConnection("jdbc:oracle:thin:@172.16.0.60:1521:orcl",
    System.getenv().getOrDefault("ORA_USER","ccrcpq"), System.getenv("ORA_PASS"));
  ResultSet r = c.createStatement().executeQuery(a[0]);
  ResultSetMetaData m = r.getMetaData();
  while(r.next()){ StringBuilder sb=new StringBuilder();
    for(int i=1;i<=m.getColumnCount();i++){ if(i>1)sb.append('|'); sb.append(r.getString(i)); }
    System.out.println(sb); }
  c.close(); } }
