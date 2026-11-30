import java.sql.*;
import java.io.*;

/**
 * 桥单 20261201-069 B6-7 基建收官波 旧侧黄金探针 (rcpq_test@172.16.0.60).
 * 10 件: COMMON.SET_PARAM/F_ID/P_UPDATE_VALUE/P_DELETE + 基本信息.获取节点的路径/单位树维护
 *       + HM.GET_ATC90D/CHANGE_EJDW/CREATE_XQ + SYNCHR_UPDATE.变更结算单元名称
 *       (JOB.PRC_CHECK_TC90 死码结案不探).
 * 单事务 + 结尾 ROLLBACK. 隔离带: ab01 20991011/13/14 (数值段式 id 991xxx), tc90 209941001/2,
 * tb93 20993091, tj016 atj0160=209999991, tb97 dstatus='2099ZZ01'.
 */
public class SupInfraOld {
  static PrintWriter W;
  static Connection C;

  static void p(String s) { W.println(s); }

  static void dumpRs(String tag, ResultSet r) throws SQLException {
    ResultSetMetaData md = r.getMetaData();
    int n = md.getColumnCount();
    StringBuilder h = new StringBuilder(tag + " cols=");
    for (int i = 1; i <= n; i++) h.append(md.getColumnLabel(i)).append(i < n ? "," : "");
    p(h.toString());
    while (r.next()) {
      StringBuilder b = new StringBuilder("  ");
      for (int i = 1; i <= n; i++) {
        String v = r.getString(i);
        b.append(md.getColumnLabel(i)).append("=").append(v == null ? "~" : v.trim());
        if (i < n) b.append(" | ");
      }
      p(b.toString());
    }
  }

  static void q(String sql) throws SQLException {
    Statement s = C.createStatement();
    dumpRs(sql, s.executeQuery(sql));
    s.close();
  }

  static int upd(String sql) throws SQLException {
    Statement s = C.createStatement();
    int n = s.executeUpdate(sql);
    s.close();
    return n;
  }

  static void call(String name, String[] ins, int nOut) throws SQLException {
    StringBuilder ph = new StringBuilder();
    int total = ins.length + nOut;
    for (int i = 0; i < total; i++) ph.append(i == 0 ? "?" : ",?");
    CallableStatement cs = C.prepareCall("{call " + name + "(" + ph + ")}");
    for (int i = 0; i < ins.length; i++) cs.setString(i + 1, ins[i]);
    for (int i = 0; i < nOut; i++) {
      cs.registerOutParameter(ins.length + i + 1, Types.VARCHAR);
    }
    try {
      cs.execute();
      StringBuilder b = new StringBuilder("[CALL] " + name + " args=" + java.util.Arrays.toString(ins) + " =>");
      for (int i = 0; i < nOut; i++) b.append(" out" + (i + 1) + "=" + cs.getString(ins.length + i + 1));
      p(b.toString());
    } catch (SQLException e) {
      p("[CALL] " + name + " args=" + java.util.Arrays.toString(ins) + " => EXC " +
          e.getMessage().replace("\n", " / "));
    }
    cs.close();
  }

  /** 函数返回值型 (F_ID/SET_PARAM) */
  static void callFn(String name, String arg) throws SQLException {
    CallableStatement cs = C.prepareCall("{? = call " + name + "(?)}");
    cs.registerOutParameter(1, Types.VARCHAR);
    cs.setString(2, arg);
    try {
      cs.execute();
      p("[FN] " + name + "(" + arg + ") => " + cs.getString(1));
    } catch (SQLException e) {
      p("[FN] " + name + "(" + arg + ") => EXC " + e.getMessage().replace("\n", " / "));
    }
    cs.close();
  }

  public static void main(String[] a) throws Exception {
    Class.forName("oracle.jdbc.driver.OracleDriver");
    C = DriverManager.getConnection(
        "jdbc:oracle:thin:@172.16.0.60:1521:orcl", "rcpq_test", System.getenv("ORA_PASS"));
    C.setAutoCommit(false);
    W = new PrintWriter(new OutputStreamWriter(new FileOutputStream("work/bc69_old.txt"), "UTF-8"));

    p("======== P0 基线 ========");
    q("SELECT COUNT(1) RootChildren FROM ab01 WHERE parentid='000000000000000000000000000000000000000000000'");
    q("SELECT max(substr(id,1,3)) MaxPrefix FROM ab01 WHERE parentid='000000000000000000000000000000000000000000000'");
    q("SELECT DISTINCT table_name FROM user_tab_columns WHERE column_name='DSTATUS' AND table_name IN (SELECT tname FROM tab WHERE tabtype='TABLE')");
    q("SELECT table_name, column_name, data_precision, data_length FROM user_tab_columns WHERE (table_name='TJ016' AND column_name IN ('ID','ATJ0160','ATJ0161')) OR (table_name='TB97' AND column_name IN ('ATB970','AAE136','DSTATUS','ATB971'))");
    q("SELECT table_name, COUNT(1) Cnt FROM user_tab_columns u JOIN tab t ON t.tname=u.table_name AND t.tabtype='TABLE' WHERE u.column_name='DSTATUS' GROUP BY table_name HAVING table_name IN ('TB97','TB98','TB99','TB9A') AND EXISTS (SELECT 1 FROM tab x WHERE x.tname=table_name)");
    for (String t : new String[]{"TB97","TB98","TB99","TB9A"})
      q("SELECT '" + t + "' T, COUNT(1) ZZ9 FROM " + t + " WHERE dstatus='ZZ9'");

    p("======== P1 清场 ========");
    upd("DELETE FROM ab01 WHERE aab001 IN (20991011,20991013,20991014)");
    upd("DELETE FROM tb90 WHERE aab001 IN (20991011,20991013,20991014)");
    upd("DELETE FROM tb93 WHERE atb930 BETWEEN 20993091 AND 20993099");
    upd("DELETE FROM tc90 WHERE aab001 IN (20991011,20991013,20991014) OR atb930 BETWEEN 20993091 AND 20993099");
    upd("DELETE FROM tc90_list WHERE atc900 IN (209941001,209941002)");
    upd("DELETE FROM tc93 WHERE atb930 BETWEEN 20993091 AND 20993099");
    upd("DELETE FROM tj016 WHERE atj0160=20990991");
    upd("DELETE FROM tb97 WHERE dstatus IN ('2099ZZ01','ZZG2')");

    p("======== P2 F_ID + SET_PARAM + GET_ATC90D (纯函数面) ========");
    callFn("PKG_COMMON.F_ID", "220183990101303");
    callFn("PKG_COMMON.F_ID", "220183199901013019");
    callFn("PKG_COMMON.F_ID", "99x");
    callFn("PKG_COMMON.F_ID", "22018a990101303");
    callFn("PKG_COMMON.F_ID", null);
    callFn("PKG_COMMON.SET_PARAM", "20999999");
    call("PKG_RCPQ_HM.PRC_GET_ATC90D", new String[] {"2099-01-15"}, 3);
    call("PKG_RCPQ_HM.PRC_GET_ATC90D", new String[] {"2099/01/31"}, 3);
    call("PKG_RCPQ_HM.PRC_GET_ATC90D", new String[] {"20990X01"}, 3);
    call("PKG_RCPQ_HM.PRC_GET_ATC90D", new String[] {null}, 3);

    p("======== P3 单位树/路径 夹具+运行 ========");
    String Z45 = "000000000000000000000000000000000000000000000";
    String ID1 = "991" + Z45.substring(3);
    String ID3 = "991001" + Z45.substring(6);
    String ID4 = "991002" + Z45.substring(6);
    // 夹具前路径/树面 (不存在单位)
    call("PKG_基本信息.PRC_获取节点的路径", new String[] {"20999999"}, 3);
    call("PKG_基本信息.PRC_单位树维护", new String[] {"999999998" + Z45.substring(9)}, 3);
    call("PKG_基本信息.PRC_单位树维护", new String[] {"99U1" + Z45.substring(4)}, 3);
    // 夹具
    ins("AB01", "AAB001,AAB00A,AAB004,AAB019,BAE011,AAA030,PARENTID,ID",
        "20991011,'9901B','统计甲单位B','10','zhuoht',1,'" + Z45 + "','" + ID1 + "'");
    ins("AB01", "AAB001,AAB00A,AAB004,AAB019,BAE011,AAA030,PARENTID,ID",
        "20991013,'9903B','统计甲二级B','90','zhuoht',1,'" + ID1 + "','" + ID3 + "'");
    ins("AB01", "AAB001,AAB00A,AAB004,AAB019,BAE011,AAA030,PARENTID,ID",
        "20991014,'9904B','统计甲三B','90','zhuoht',1,'" + ID1 + "','" + ID4 + "'");
    call("PKG_基本信息.PRC_获取节点的路径", new String[] {"20991013"}, 3);
    call("PKG_基本信息.PRC_获取节点的路径", new String[] {"20991011"}, 3);
    call("PKG_基本信息.PRC_单位树维护", new String[] {ID1}, 3);
    call("PKG_基本信息.PRC_单位树维护", new String[] {ID3}, 3); // 首子分支 (ID3 无子)

    p("======== P4 P_UPDATE_VALUE / P_DELETE ========");
    ins("TJ016", "ID,ATJ0160,ATJ0161,AAE011", "20990991,20990991,5,'旧经办'");
    call("PKG_COMMON.P_UPDATE_VALUE",
        new String[] {"ATJ0160", "20990991", "ATJ0161|AAE011", "123|ZZ改", ""}, 2);
    q("SELECT id, atj0160, atj0161, aae011 FROM tj016 WHERE atj0160=20990991");
    call("PKG_COMMON.P_UPDATE_VALUE",
        new String[] {"ATJ0160", "20990991", "ATJ0161|AAE011", "456|ZZ改2", "'TJ016'"}, 2);
    q("SELECT atj0161, aae011 FROM tj016 WHERE atj0160=20990991");
    call("PKG_COMMON.P_UPDATE_VALUE",
        new String[] {"ATJ0160", "20990991", "ATJ0161|AAE011", "123", ""}, 2);
    call("PKG_COMMON.P_UPDATE_VALUE",
        new String[] {"ATJ0160", "20990991", "AAE011", "2099-01-02 03:04:05.6789", ""}, 2);
    q("SELECT aae011 FROM tj016 WHERE atj0160=20990991");
    // DATE 分支: tb97 夹具 (dstatus 稀有键, 宽3)
    ins("TB97", "ATB970,AAE136,DSTATUS,ATB971", "209980091,TO_DATE('2099-01-01','yyyy-mm-dd'),'ZZ9',777");
    call("PKG_COMMON.P_UPDATE_VALUE",
        new String[] {"DSTATUS", "ZZ9", "AAE136|DSTATUS", "2099-01-02 03:04:05.6789|ZZ0", ""}, 2);
    q("SELECT dstatus, aae136, atb971 FROM tb97 WHERE atb970=209980091");
    call("PKG_COMMON.P_DELETE", new String[] {"ATJ0160", "20990991", ""}, 2);
    q("SELECT COUNT(1) Tj016After FROM tj016 WHERE atj0160=20990991");

    p("======== P5 CHANGE_EJDW / CREATE_XQ 夹具+运行 ========");
    String ID1U = ID1;
    ins("TC90", "ATC900,AAC001,AAB001,ATB930,AAE00P,ATB90R,AAE100,ATC90A,ATC90C,ATC90D,ATB900,AAB001_1,ID_1,AAB004_1",
        "209941001,209961001,20991011,20993091,'1','3','1','1',TO_DATE('2098-01-10','yyyy-mm-dd'),TO_DATE('2099-12-31','yyyy-mm-dd'),209920091,NULL,NULL,NULL");
    ins("TC90", "ATC900,AAC001,AAB001,ATB930,AAE00P,ATB90R,AAE100,ATC90A,ATC90C,ATC90D,ATB900,AAB001_1,ID_1,AAB004_1",
        "209941002,209961002,20991011,20993091,'1','3','1','2',TO_DATE('2098-02-10','yyyy-mm-dd'),TO_DATE('2099-11-30','yyyy-mm-dd'),209920091,NULL,NULL,NULL");
    // tc90_list 旧有效行 (C1/C2 各一)
    ResultSet rk = C.createStatement().executeQuery("SELECT seq_tc90_list_ikey.NEXTVAL FROM dual");
    rk.next(); long ik1 = rk.getLong(1);
    rk = C.createStatement().executeQuery("SELECT seq_tc90_list_ikey.NEXTVAL FROM dual");
    rk.next(); long ik2 = rk.getLong(1);
    ins("TC90_LIST", "IKEY,BAZ001,ATC900,ATB930,AAB001,AAC001,AAE100,ATB90R,ATC90A,ATC90C,ATC90D,AAE011",
        ik1 + ",209999001,209941001,20993091,20991011,209961001,'1','3','1',TO_DATE('2098-01-10','yyyy-mm-dd'),TO_DATE('2099-12-31','yyyy-mm-dd'),'yangww'");
    ins("TC90_LIST", "IKEY,BAZ001,ATC900,ATB930,AAB001,AAC001,AAE100,ATB90R,ATC90A,ATC90C,ATC90D,AAE011",
        ik2 + ",209999001,209941002,20993091,20991011,209961002,'1','3','2',TO_DATE('2098-02-10','yyyy-mm-dd'),TO_DATE('2099-11-30','yyyy-mm-dd'),'yangww'");
    call("PKG_RCPQ_HM.PRC_CHANGE_EJDW", new String[] {"20999999", "209941001"}, 2);
    call("PKG_RCPQ_HM.PRC_CHANGE_EJDW", new String[] {"20991011", "209941001,209941002"}, 2);
    q("SELECT atc900, atb90r, aab001_1, id_1, aab004_1 FROM tc90 WHERE atc900 IN (209941001,209941002) ORDER BY atc900");
    q("SELECT atc900, atb90r, aab001_1, id_1, aab004_1, aae100 FROM tc90_list WHERE atc900 IN (209941001,209941002) ORDER BY atc900, ikey");
    call("PKG_RCPQ_HM.PRC_CREATE_XQ",
        new String[] {"209941002", "2", "1", "2099-01-10", "2100-01-10", "zhuoht"}, 3);
    call("PKG_RCPQ_HM.PRC_CREATE_XQ",
        new String[] {"209941002", "2", "1", "2099-01-10", "2100-01-10", "ZZZZZZ"}, 3);
    call("PKG_RCPQ_HM.PRC_CREATE_XQ",
        new String[] {"209941002", "2", "1", "2099XX10", "2100-01-10", "zhuoht"}, 3);
    call("PKG_RCPQ_HM.PRC_CREATE_XQ",
        new String[] {"209949999", "2", "1", "2099-01-10", "2100-01-10", "zhuoht"}, 3);
    q("SELECT ikey, baz001, atc900, aae100, atb90r, atc90a, atc90c, atc90d, aae002, aae011, aae013 FROM tc90_list WHERE atc900=209941002 ORDER BY ikey");
    q("SELECT atc900, atc90a, atc90f, atc90c, atc90d, aae013 FROM tc90 WHERE atc900=209941002");
    call("PKG_基本信息.PRC_单位树维护", new String[] {"000000000000000000000000000000000000000000000"}, 3);

    p("======== P6 变更结算单元名称 ========");
    ins("TB93", "ATB930,ATB900,AAB001,ATB931,ATB93T,BBB002",
        "20993091,209920091,20991011,'旧名x','1','001'");
    ins("TC93", "ATC930,ATC900,ATB900,ATB930,AAB001,ATC931,AAC002,AAC003,ATC93AA,ATC93G,AAE002,ATB931,AAB004",
        "209950091,209941001,209920091,20993091,20991011,209901,'220183199901013019','改名人',1000,'1',209901,'旧名x','旧名x'");
    ins("TC90", "ATC900,AAC001,AAB001,ATB930,AAE00P,ATB90R,AAE100,AAB004,ATC90X",
        "209941003,209961003,20991011,20993091,'1','3','1','旧名x','旧名x'");
    call("PKG_SYNCHR_UPDATE.PRC_变更结算单元名称", new String[] {"20993091", "新名x"}, 2);
    q("SELECT atb930, atb931 FROM tb93 WHERE atb930=20993091");
    q("SELECT atb931, aab004 FROM tc93 WHERE atb930=20993091");
    q("SELECT aab004, atc90x FROM tc90 WHERE atb930=20993091");
    call("PKG_SYNCHR_UPDATE.PRC_变更结算单元名称", new String[] {"20993091", null}, 2);
    call("PKG_SYNCHR_UPDATE.PRC_变更结算单元名称", new String[] {"20999999", "x"}, 2);
    q("SELECT atb931 FROM tb93 WHERE atb930=20993091");

    C.rollback();
    W.close();
    System.out.println("golden -> work/bc69_old.txt");
  }

  static void ins(String tab, String cols, String vals) throws SQLException {
    Statement s = C.createStatement();
    try {
      s.executeUpdate("INSERT INTO " + tab + " (" + cols + ") VALUES (" + vals + ")");
      p("[INS] " + tab + " ok: " + vals.substring(0, Math.min(60, vals.length())));
    } catch (SQLException e) {
      p("[INS] " + tab + " FAIL: " + e.getMessage().replace("\n", " / ") + " vals=" + vals);
    }
    s.close();
  }
}
