import java.sql.*;
import java.io.*;

/**
 * 桥单 20261201-067 B6-6 统计报表族 13 件 旧侧黄金探针 (rcpq_test@172.16.0.60).
 * 单事务 + 结尾 ROLLBACK (被调 PRC 均无内部 COMMIT; 月报有 COMMIT 但只探异常面, 提交前即抛).
 * 隔离带: aab001 20991001-20991004 / atb900 209920001-6 / atb930 20993001-6 /
 *         atc900 209940001-10 / atc930 209950001-6 / ac10.id 209980001+ /
 *         tc9l1 209960001+ / tb960(ukey) 209970001+ / tb970 209980001+ /
 *         tb91.aae036>=2099-01-01 / tj0z* aae002='209901' / tj016 经办人 zhuoht,yangww
 * 输出: work/bc67_old.txt (SNAP1=夹具前全局面, SNAP2=夹具后面; e2e 按 delta 对判)
 */
public class SupStatOld {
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

  /** 调 PRC(OUT code,msg) — 形参序按 user_arguments */
  static void call2(String name, String[][] variants) throws SQLException {
    for (String[] v : variants) {
      StringBuilder ph = new StringBuilder();
      for (int i = 0; i < v.length + 2; i++) ph.append(i == 0 ? "?" : ",?");
      CallableStatement cs = C.prepareCall("{call " + name + "(" + ph + ")}");
      for (int i = 0; i < v.length; i++) cs.setString(i + 1, v[i]);
      cs.registerOutParameter(v.length + 1, Types.NUMERIC);
      cs.registerOutParameter(v.length + 2, Types.VARCHAR);
      try {
        cs.execute();
        p("[CALL] " + name + " args=" + java.util.Arrays.toString(v) +
            " => code=" + cs.getInt(v.length + 1) + " msg=" + cs.getString(v.length + 2));
      } catch (SQLException e) {
        p("[CALL] " + name + " args=" + java.util.Arrays.toString(v) +
            " => EXC " + e.getMessage().replace("\n", " / "));
      }
      cs.close();
    }
  }

  /** 调 pipelined FUN: SELECT * FROM TABLE(fun(args)) [WHERE extra] */
  static void fun(String name, String[] args, String extraWhere) throws SQLException {
    StringBuilder sb = new StringBuilder("SELECT * FROM TABLE(" + name);
    for (int i = 0; i < args.length; i++) sb.append(i == 0 ? "(?" : ",?");
    sb.append("))");
    if (extraWhere != null) sb.append(" WHERE ").append(extraWhere);
    PreparedStatement ps = C.prepareStatement(sb.toString());
    for (int i = 0; i < args.length; i++) ps.setString(i + 1, args[i]);
    try {
      dumpRs("[FUN] " + name + " " + java.util.Arrays.toString(args) +
          (extraWhere == null ? "" : " /* " + extraWhere + " */"), ps.executeQuery());
    } catch (SQLException e) {
      p("[FUN] " + name + " " + java.util.Arrays.toString(args) + " => EXC " +
          e.getMessage().replace("\n", " / "));
    }
    ps.close();
  }

  public static void main(String[] a) throws Exception {
    Class.forName("oracle.jdbc.driver.OracleDriver");
    C = DriverManager.getConnection(
        "jdbc:oracle:thin:@172.16.0.60:1521:orcl", "rcpq_test", System.getenv("ORA_PASS"));
    C.setAutoCommit(false);
    W = new PrintWriter(new OutputStreamWriter(new FileOutputStream("work/bc67_old.txt"), "UTF-8"));

    p("======== P0 基线 ========");
    q("SELECT COUNT(1) VAB01LV1 FROM V_AB01 WHERE LV=1");
    q("SELECT aaa991, aaa993, aaa994 FROM AA99 WHERE AAA991='2'");
    q("SELECT COUNT(1) Tj016Zhuoht FROM TJ016 WHERE AAE011 IN ('zhuoht','yangww')");
    q("SELECT COUNT(1) Fxtj0z1 FROM TJ0Z1 WHERE AAE002='209901'");
    q("SELECT COUNT(1) Fxtj0z2 FROM TJ0Z2 WHERE AAE002='209901'");
    q("SELECT COUNT(1) Fxtj0z3 FROM TJ0Z3 WHERE AAE002='209901'");
    q("SELECT COUNT(1) Fxtj0z4 FROM TJ0Z4 WHERE AAE002='209901'");

    p("======== P1 清场 (事务内, 末尾 ROLLBACK) ========");
    upd("DELETE FROM AB01 WHERE AAB001 IN (20991001,20991002,20991003,20991004)");
    upd("DELETE FROM TB90 WHERE AAB001 IN (20991001,20991002,20991003,20991004)");
    upd("DELETE FROM TB93 WHERE ATB930 BETWEEN 20993001 AND 20993999 OR ATB900 BETWEEN 209920001 AND 209929999");
    upd("DELETE FROM TC90 WHERE AAB001 IN (20991001,20991002,20991003,20991004) OR ATB900 BETWEEN 209920001 AND 209929999");
    upd("DELETE FROM TC93 WHERE AAB001 IN (20991001,20991002,20991003,20991004) OR ATB930 BETWEEN 20993001 AND 20993999");
    upd("DELETE FROM AC10 WHERE ATC930 BETWEEN 209950001 AND 209959999");
    upd("DELETE FROM TC9L WHERE ATC9L0 BETWEEN 209960001 AND 209969999");
    upd("DELETE FROM TC94 WHERE ATC930 BETWEEN 209950001 AND 209959999");
    upd("DELETE FROM TB91 WHERE AAE036 >= TO_DATE('2099-01-01','yyyy-mm-dd')");
    upd("DELETE FROM TB96 WHERE ATB930 BETWEEN 20993001 AND 20993999");
    upd("DELETE FROM TB9A WHERE UKEY BETWEEN 209970001 AND 209979999");
    upd("DELETE FROM TB97 WHERE AAE136 >= TO_DATE('2099-01-01','yyyy-mm-dd')");
    upd("DELETE FROM TJ016 WHERE AAE011 IN ('zhuoht','yangww')");
    upd("DELETE FROM TJ0Z1 WHERE AAE002='209901'");
    upd("DELETE FROM TJ0Z2 WHERE AAE002='209901'");
    upd("DELETE FROM TJ0Z3 WHERE AAE002='209901'");
    upd("DELETE FROM TJ0Z4 WHERE AAE002='209901'");

    p("======== P1.5 SNAP1 夹具前运行 ========");
    p("-- 前台工作量统计 (zhuoht)");
    call2("PKG_统计报表.PRC_前台工作量统计",
        new String[][] {{"209901", "1", "zhuoht"}});
    dumpRs("SNAP1.tj0z2", C.createStatement().executeQuery(
        "SELECT * FROM TJ0Z2 WHERE AAE002='209901' ORDER BY ACCOUNT, AAA030"));
    p("-- 经营情况统计表 leader(zhuoht)/非leader(yangww,account=zhuoht)");
    call2("PKG_统计报表.PRC_劳务派遣单位经营情况统计表",
        new String[][] {{"209901", "1", null, "zhuoht"}, {"209901", "1", "zhuoht", "yangww"}});
    dumpRs("SNAP1.tj0z1d1", C.createStatement().executeQuery(
        "SELECT * FROM TJ0Z1 WHERE DTYPE='1' AND AAE002='209901' ORDER BY AAB001, TJID"));
    p("-- 结算汇总表");
    call2("PKG_统计报表.PRC_结算汇总表", new String[][] {{"209901"}});
    dumpRs("SNAP1.tj0z3", C.createStatement().executeQuery(
        "SELECT * FROM TJ0Z3 WHERE AAE002='209901'"));
    dumpRs("SNAP1.tj0z4", C.createStatement().executeQuery(
        "SELECT * FROM TJ0Z4 WHERE AAE002='209901' ORDER BY ATB930"));
    p("-- WARM_SUGGESTION SNAP1 (zhuoht/yangww)");
    call2("PKG_RCPQ_TJ.PRC_WARM_SUGGESTION",
        new String[][] {{"zhuoht"}, {"yangww"}});
    dumpRs("SNAP1.tj016", C.createStatement().executeQuery(
        "SELECT * FROM TJ016 WHERE AAE011 IN ('zhuoht','yangww') ORDER BY AAE011"));
    p("-- 管理费分类统计 SNAP1 (2099 窗口, 生产为 2026xx 数据应零贡献)");
    fun("PKG_RCPQ_TJ.FUN_管理费分类统计", new String[] {"209901", "209912"}, null);
    p("-- 年平均人数统计 SNAP1 (仅夹具单位)");
    fun("PKG_RCPQ_TJ.FUN_年平均人数统计", new String[] {"209901", "209912"},
        "AAB001 IN (20991001,20991002,20991003,20991004)");
    p("-- 人员统计 SNAP1 (all/all + sb/all, 仅夹具单位)");
    fun("PKG_RCPQ_TJ.FUN_人员统计", new String[] {"209901", "1", "all"},
        "AAB001 IN (20991001,20991002,20991003,20991004)");
    fun("PKG_RCPQ_TJ.FUN_人员统计", new String[] {"209901", "2", "all"},
        "AAB001 IN (20991001,20991002,20991003,20991004)");
    fun("PKG_RCPQ_TJ.FUN_人员统计", new String[] {"209901", "1", "sb"},
        "AAB001 IN (20991001,20991002,20991003,20991004)");
    fun("PKG_RCPQ_TJ.FUN_人员统计", new String[] {"209901", "2", "sb"},
        "AAB001 IN (20991001,20991002,20991003,20991004)");
    // 清 SNAP1 写面
    upd("DELETE FROM TJ0Z1 WHERE AAE002='209901'");
    upd("DELETE FROM TJ0Z2 WHERE AAE002='209901'");
    upd("DELETE FROM TJ0Z3 WHERE AAE002='209901'");
    upd("DELETE FROM TJ0Z4 WHERE AAE002='209901'");
    upd("DELETE FROM TJ016 WHERE AAE011 IN ('zhuoht','yangww')");

    p("======== P2 夹具 ========");
    // ab01: id/parentid 45 字符
    String Z45 = "000000000000000000000000000000000000000000000";
    String ID1 = pad45("99U1"), ID2 = pad45("99U2"), ID3 = pad45("99U3"), ID4 = pad45("99U4");
    ins("AB01", "AAB001,AAB00A,AAB004,AAB019,BAE011,AAA030,PARENTID,ID,AAE119",
        "20991001,'9901A','统计甲单位','10','zhuoht',1,'" + Z45 + "','" + ID1 + "','1'");
    ins("AB01", "AAB001,AAB00A,AAB004,AAB019,BAE011,AAA030,PARENTID,ID,AAE119",
        "20991002,'9902A','统计乙单位','11','yangww',2,'" + Z45 + "','" + ID2 + "','1'");
    ins("AB01", "AAB001,AAB00A,AAB004,AAB019,BAE011,AAA030,PARENTID,ID,AAE119",
        "20991003,'9903A','统计甲二级单位','90','zhuoht',1,'" + ID1 + "','" + ID3 + "','1'");
    ins("AB01", "AAB001,AAB00A,AAB004,AAB019,BAE011,AAA030,PARENTID,ID,AAE119",
        "20991004,'9904A','统计丙单位',NULL,'zhuoht',1,'" + Z45 + "','" + ID4 + "','1'");
    // tb90
    ins("TB90", "ATB900,AAB001,ATB904,ATB90R,ATB905,ATB906,ATB907,AAE100,ATB90A,ATB90B,ATB90Z,BAE036,ATB908",
        "209920001,20991001,'01','3',TO_DATE('2098-01-15','yyyy-mm-dd'),TO_DATE('2098-02-01','yyyy-mm-dd'),TO_DATE('2099-12-31','yyyy-mm-dd'),'1',100,10,5,TO_DATE('2099-01-10','yyyy-mm-dd'),'0'");
    ins("TB90", "ATB900,AAB001,ATB904,ATB90R,ATB905,ATB906,ATB907,AAE100,ATB90A,ATB90B,ATB90Z,BAE036,ATB908",
        "209920002,20991001,'02','3',TO_DATE('2098-03-01','yyyy-mm-dd'),TO_DATE('2098-04-01','yyyy-mm-dd'),TO_DATE('2099-06-30','yyyy-mm-dd'),'1',60,6,4,TO_DATE('2099-01-11','yyyy-mm-dd'),'0'");
    ins("TB90", "ATB900,AAB001,ATB904,ATB90R,ATB905,ATB906,ATB907,AAE100,ATB90A,ATB90B,ATB90Z,BAE036,ATB908",
        "209920003,20991002,'01','5',TO_DATE('2097-01-01','yyyy-mm-dd'),TO_DATE('2097-02-01','yyyy-mm-dd'),TO_DATE('2098-12-31','yyyy-mm-dd'),'0',70,7,3,TO_DATE('2099-01-12','yyyy-mm-dd'),'0'");
    ins("TB90", "ATB900,AAB001,ATB904,ATB90R,ATB905,ATB906,ATB907,AAE100,ATB90A,ATB90B,ATB90Z,BAE036,ATB908",
        "209920004,20991003,'01','3',TO_DATE('2098-05-05','yyyy-mm-dd'),TO_DATE('2098-06-01','yyyy-mm-dd'),TO_DATE('2099-08-31','yyyy-mm-dd'),'1',80,8,2,TO_DATE('2099-01-13','yyyy-mm-dd'),'0'");
    ins("TB90", "ATB900,AAB001,ATB904,ATB90R,ATB905,ATB906,ATB907,AAE100,ATB90A,ATB90B,ATB90Z,BAE036,ATB908",
        "209920005,20991003,'04','5',TO_DATE('2098-06-06','yyyy-mm-dd'),TO_DATE('2098-07-01','yyyy-mm-dd'),TO_DATE('2099-05-31','yyyy-mm-dd'),'0',90,9,1,TO_DATE('2099-02-14','yyyy-mm-dd'),'0'");
    ins("TB90", "ATB900,AAB001,ATB904,ATB90R,ATB905,ATB906,ATB907,AAE100,ATB90A,ATB90B,ATB90Z,BAE036,ATB908",
        "209920006,20991004,'05','3',TO_DATE('2098-08-08','yyyy-mm-dd'),TO_DATE('2098-09-01','yyyy-mm-dd'),TO_DATE('2099-11-30','yyyy-mm-dd'),'1',110,11,7,TO_DATE('2099-03-16','yyyy-mm-dd'),'0'");
    // tb93
    ins("TB93", "ATB930,ATB900,AAB001,ATB931,ATB93T,BBB002",
        "20993001,209920001,20991001,'甲结算单元','1','001'");
    ins("TB93", "ATB930,ATB900,AAB001,ATB931,ATB93T,BBB002",
        "20993002,209920002,20991001,'乙结算单元','5','001'");
    ins("TB93", "ATB930,ATB900,AAB001,ATB931,ATB93T,BBB002",
        "20993003,209920003,20991002,'丙结算单元','2','001'");
    ins("TB93", "ATB930,ATB900,AAB001,ATB931,ATB93T,BBB002",
        "20993004,209920004,20991003,'丁结算单元','5','001'");
    ins("TB93", "ATB930,ATB900,AAB001,ATB931,ATB93T,BBB002",
        "20993005,209920005,20991003,'戊结算单元','1','001'");
    ins("TB93", "ATB930,ATB900,AAB001,ATB931,ATB93T,BBB002",
        "20993006,209920006,20991004,'己结算单元','3','001'");
    // tc90 (C1..C10)
    ins90("209940001", "20991001", "209920001", "20993001", "1", "3", "209901", null, "1",
        "2098-02-15", "2098-03-01", "2099-03-31", null, "1", "1", "0", "209901", null);
    ins90("209940002", "20991001", "209920001", "20993001", "1", "3", "209902", null, "1",
        "2099-02-20", "2099-02-20", null, null, "2", "1", "0", "209902", null);
    ins90("209940003", "20991001", "209920001", "20993001", "2", "3", "209901", null, "1",
        "2097-01-01", "2097-01-01", "2099-05-31", null, "1", "1", "0", "209701", null);
    ins90("209940004", "20991002", "209920003", "20993003", "1", "5", "209801", "209903", "0",
        "2097-01-01", "2097-01-01", null, "2099-03-15", "1", "1", "1", "209701", "209903");
    ins90("209940005", "20991003", "209920004", "20993004", "1", "3", "209901", null, "1",
        "2098-06-15", "2098-07-01", "2099-09-30", null, "1", "1", "0", "209807", null);
    ins90("209940006", "20991003", "209920004", "20993004", "4", "3", "209901", null, "1",
        "2098-06-15", "2098-07-01", "2099-09-30", null, "1", "1", "0", "209807", null);
    ins90("209940007", "20991004", "209920006", "20993006", "6", "3", "209901", null, "1",
        "2098-09-15", "2098-10-01", "2099-12-31", null, "1", "1", "0", "209810", null);
    ins90("209940008", "20991004", "209920006", "20993006", "5", "5", "209801", "209906", "0",
        "2098-09-15", "2098-10-01", null, "2099-06-20", "1", "1", "1", "209810", "209906");
    ins90("209940009", "20991004", "209920006", "20993006", "4", "3", "209901", null, "1",
        "2098-09-15", "2098-10-01", "2099-12-31", null, "1", "1", "0", "209810", null);
    ins90("209940010", "20991001", "209920001", "20993001", "1", "3", "209901", null, "1",
        "2098-02-15", "2098-03-01", "2099-03-31", null, "1", "1", "0", "209901", null);
    upd("UPDATE TC90 SET AAC004='1', AAC006=TO_DATE('1950-01-01','yyyy-mm-dd') WHERE ATC900=209940010");
    upd("UPDATE TC90 SET AAC004='1', AAC006=TO_DATE('1990-06-15','yyyy-mm-dd') WHERE ATC900=209940001");
    // tc93 (S1..S6)
    ins93("209950001", "209940001", "209920001", "20993001", "20991001", "209901", "220183199901013019", "甲一",
        "1000", "100", "50", "30", "1020", "622999", "001", "209901", "10", "100", "5");
    ins93("209950002", "209940001", "209920001", "20993001", "20991001", "209902", "220183199901013027", "甲二",
        "2000", "0", null, null, null, "622998", "001", "209902", null, "100", "5");
    ins93("209950003", "209940004", "209920003", "20993003", "20991002", "209903", "220183199901013043", "丁一",
        "3000", "0", null, null, null, "622997", "001", "209903", "20", "200", "10");
    ins93("209950004", "209940005", "209920004", "20993004", "20991003", "209901", "220183199901013035", "丙一",
        "1500", "0", null, null, null, "622996", "001", "209901", null, "150", "8");
    ins93("209950005", "209940006", "209920004", "20993004", "20991003", "209904", "220183199901013078", "戊一",
        "800", "0", null, null, null, "622995", "001", "209904", null, "80", "4");
    ins93("209950006", "209940001", "209920001", "20993001", "20991001", "209903", "220183199901013019", "甲一",
        "500", "0", null, null, null, "622999", "001", "209903", null, "66", "6");
    // ac10 (A1..A6)
    insAc10("209980001", "209950001", "209940001", "3", "3", "100", "50", "10", "30", null, null, null, null, null, null);
    insAc10("209980002", "209950001", "209940001", "3", "1", "20", "8", "3", "6", "10", "5", "2", "1", "2", "5");
    insAc10("209980003", "209950002", "209940001", "3", "3", "200", "100", "20", "60", null, null, null, null, null, null);
    insAc10("209980004", "209950003", "209940004", "3", "3", "300", "150", "30", "90", null, null, null, null, null, null);
    insAc10("209980005", "209950004", "209940005", "3", "3", "150", "75", "15", "45", null, null, null, null, null, null);
    insAc10("209980006", "209950005", "209940006", "3", "3", "80", "40", "8", "24", null, null, null, null, null, null);
    // tc9l
    ins("TC9L", "ATC9L0,ATC9L2,ATC9L3,ATC9L4", "209960001,'01',TO_DATE('2099-01-15','yyyy-mm-dd'),111");
    ins("TC9L", "ATC9L0,ATC9L2,ATC9L3,ATC9L4", "209960002,'02',TO_DATE('2099-01-20','yyyy-mm-dd'),222");
    ins("TC9L", "ATC9L0,ATC9L2,ATC9L3,ATC9L4", "209960003,'03',TO_DATE('2099-02-15','yyyy-mm-dd'),333");
    ins("TC9L", "ATC9L0,ATC9L2,ATC9L3,ATC9L4", "209960004,'10',TO_DATE('2099-02-20','yyyy-mm-dd'),1010");
    ins("TC9L", "ATC9L0,ATC9L2,ATC9L3,ATC9L4", "209960005,'01',TO_DATE('2098-01-15','yyyy-mm-dd'),9999");
    ins("TC9L", "ATC9L0,ATC9L2,ATC9L3,ATC9L4", "209960006,'06',TO_DATE('2099-03-25','yyyy-mm-dd'),606");
    // tc94
    ins("TC94", "ATC940,ATC930,AAA902,ATC941", "209990001,209950001,'高温补贴',200");
    ins("TC94", "ATC940,ATC930,AAA902,ATC941", "209990002,209950002,'高温补贴',100");
    ins("TC94", "ATC940,ATC930,AAA902,ATC941", "209990003,209950003,'取暖费',50");
    // tb91
    ins("TB91", "ATB910,ATB911,ATB912,AAE036,ATB900",
        "'209990001','24','3',TO_DATE('2099-05-10','yyyy-mm-dd'),'x20991001y'");
    ins("TB91", "ATB910,ATB911,ATB912,AAE036,ATB900",
        "'209990002','24','3',TO_DATE('2099-05-11','yyyy-mm-dd'),'20991003zz'");
    ins("TB91", "ATB910,ATB911,ATB912,AAE036,ATB900",
        "'209990003','24','1',TO_DATE('2099-05-12','yyyy-mm-dd'),'x20991001z'");
    ins("TB91", "ATB910,ATB911,ATB912,AAE036,ATB900",
        "'209990004','25','3',TO_DATE('2099-05-13','yyyy-mm-dd'),'x20991001w'");
    // tb96
    ins("TB96", "ATB960,ATB930,AAE002,ATB96Z,ATB961,ATC937",
        "209970001,20993001,'209901','1',1000,'9A1'");
    ins("TB96", "ATB960,ATB930,AAE002,ATB96Z,ATB961,ATC937",
        "209970002,20993005,'209901','0',500,'9A2'");
    ins("TB96", "ATB960,ATB930,AAE002,ATB96Z,ATB961,ATC937",
        "209970003,20993003,'209902','1',300,'9B1'");
    // tb9a
    ins("TB9A", "ATB970,ATB9A0,UKEY,ATB9A1", "209980001,209980001,209970001,50");
    ins("TB9A", "ATB970,ATB9A0,UKEY,ATB9A1", "209980002,209980002,209970002,25");
    // tb97
    ins("TB97", "ATB970,AAE136,DSTATUS,ATB971", "209980011,TO_DATE('2099-01-15','yyyy-mm-dd'),'1',500");
    ins("TB97", "ATB970,AAE136,DSTATUS,ATB971", "209980012,TO_DATE('2099-01-20','yyyy-mm-dd'),'1',250");
    ins("TB97", "ATB970,AAE136,DSTATUS,ATB971", "209980013,TO_DATE('2099-02-01','yyyy-mm-dd'),'1',99");
    ins("TB97", "ATB970,AAE136,DSTATUS,ATB971", "209980014,TO_DATE('2099-01-25','yyyy-mm-dd'),'0',777");

    p("======== P3 SNAP2 夹具后运行 ========");
    p("-- FUN_工资表 (20993001@209901 有 S1; 209903 有 S6; 20993002 空)");
    fun("PKG_RCPQ_TJ.FUN_工资表", new String[] {"20993001", "209901"}, null);
    fun("PKG_RCPQ_TJ.FUN_工资表", new String[] {"20993001", "209903"}, null);
    fun("PKG_RCPQ_TJ.FUN_工资表", new String[] {"20993002", "209903"}, null);
    p("-- FUN_员工年收入统计表 (U1 有; 无分号窗口=空; U2)");
    fun("PKG_RCPQ_TJ.FUN_员工年收入统计表", new String[] {"20991001", "209901;209912"}, null);
    fun("PKG_RCPQ_TJ.FUN_员工年收入统计表", new String[] {"20991001", "209901"}, null);
    fun("PKG_RCPQ_TJ.FUN_员工年收入统计表", new String[] {"20991002", "209901;209912"}, null);
    p("-- FUN_往来款分类统计 (U1 指定/U3 指定/null 分支全量夹具行)");
    fun("PKG_RCPQ_TJ.FUN_往来款分类统计", new String[] {"209901", "209912", "20991001"}, null);
    fun("PKG_RCPQ_TJ.FUN_往来款分类统计", new String[] {"209901", "209912", "20991003"}, null);
    fun("PKG_RCPQ_TJ.FUN_往来款分类统计", new String[] {"209901", "209912", "null"},
        "AAB001 IN (20991001,20991002,20991003,20991004)");
    p("-- FUN_年平均人数统计 (夹具单位)");
    fun("PKG_RCPQ_TJ.FUN_年平均人数统计", new String[] {"209901", "209912"},
        "AAB001 IN (20991001,20991002,20991003,20991004)");
    p("-- FUN_管理费分项明细汇总 (2099 全年)");
    fun("PKG_RCPQ_TJ.FUN_管理费分项明细汇总", new String[] {"2099"}, null);
    p("-- FUN_管理费分类统计 (夹具后)");
    fun("PKG_RCPQ_TJ.FUN_管理费分类统计", new String[] {"209901", "209912"}, null);
    p("-- FUN_人员统计 四支 (夹具单位)");
    fun("PKG_RCPQ_TJ.FUN_人员统计", new String[] {"209901", "1", "all"},
        "AAB001 IN (20991001,20991002,20991003,20991004)");
    fun("PKG_RCPQ_TJ.FUN_人员统计", new String[] {"209901", "2", "all"},
        "AAB001 IN (20991001,20991002,20991003,20991004)");
    fun("PKG_RCPQ_TJ.FUN_人员统计", new String[] {"209901", "1", "sb"},
        "AAB001 IN (20991001,20991002,20991003,20991004)");
    fun("PKG_RCPQ_TJ.FUN_人员统计", new String[] {"209901", "2", "sb"},
        "AAB001 IN (20991001,20991002,20991003,20991004)");
    p("-- PRC_WARM_SUGGESTION SNAP2 (zhuoht/yangww)");
    call2("PKG_RCPQ_TJ.PRC_WARM_SUGGESTION", new String[][] {{"zhuoht"}, {"yangww"}});
    dumpRs("SNAP2.tj016", C.createStatement().executeQuery(
        "SELECT * FROM TJ016 WHERE AAE011 IN ('zhuoht','yangww') ORDER BY AAE011"));
    p("-- 前台工作量统计 SNAP2");
    call2("PKG_统计报表.PRC_前台工作量统计", new String[][] {{"209901", "1", "zhuoht"}});
    dumpRs("SNAP2.tj0z2", C.createStatement().executeQuery(
        "SELECT * FROM TJ0Z2 WHERE AAE002='209901' ORDER BY ACCOUNT, AAA030"));
    p("-- 经营情况统计表 SNAP2 (leader/非leader两态)");
    call2("PKG_统计报表.PRC_劳务派遣单位经营情况统计表",
        new String[][] {{"209901", "1", null, "zhuoht"}, {"209901", "1", "zhuoht", "yangww"}});
    dumpRs("SNAP2.tj0z1d1", C.createStatement().executeQuery(
        "SELECT * FROM TJ0Z1 WHERE DTYPE='1' AND AAE002='209901' ORDER BY AAB001, TJID"));
    p("-- 经营情况统计表 异常面 (坏用户/坏机构/NULL 年月)");
    call2("PKG_统计报表.PRC_劳务派遣单位经营情况统计表",
        new String[][] {{"209901", "1", null, "ZZZZZZ"}, {"209901", "9999", null, "zhuoht"},
                        {null, "1", null, "zhuoht"}});
    p("-- 终止劳务派遣服务统计表 (TJID 必错面)");
    call2("PKG_统计报表.PRC_终止劳务派遣服务统计表", new String[][] {{"209901"}, {null}});
    p("-- 结算汇总表 SNAP2 + 异常面");
    call2("PKG_统计报表.PRC_结算汇总表", new String[][] {{"209901"}, {"99X"}, {null}});
    dumpRs("SNAP2.tj0z3", C.createStatement().executeQuery(
        "SELECT * FROM TJ0Z3 WHERE AAE002='209901'"));
    dumpRs("SNAP2.tj0z4", C.createStatement().executeQuery(
        "SELECT * FROM TJ0Z4 WHERE AAE002='209901' ORDER BY ATB930"));

    p("======== P4 职介_月报 面 ========");
    call2("PKG_职介_月报.PRC_职介_月报",
        new String[][] {{"11", "1", "2024", "12", "yangww"},
                        {"99", "1", "2024", "12", "yangww"},
                        {"11", "1", "2024", "12", "ZZZZZZ"}});
    q("SELECT COUNT(1) Tj202After FROM TJ202 WHERE YEAR='2024'");

    p("======== P5 落库核验 (事务内可见) ========");
    q("SELECT COUNT(1) Tj0z1d1 FROM TJ0Z1 WHERE DTYPE='1' AND AAE002='209901'");
    q("SELECT COUNT(1) Tj0z1d2 FROM TJ0Z1 WHERE DTYPE='2' AND AAE002='209901'");
    q("SELECT COUNT(1) Tj0z2 FROM TJ0Z2 WHERE AAE002='209901'");
    q("SELECT COUNT(1) Tj0z3 FROM TJ0Z3 WHERE AAE002='209901'");
    q("SELECT COUNT(1) Tj0z4 FROM TJ0Z4 WHERE AAE002='209901'");
    q("SELECT COUNT(1) Tj016 FROM TJ016 WHERE AAE011 IN ('zhuoht','yangww')");

    C.rollback();
    W.close();
    System.out.println("golden -> work/bc67_old.txt");
  }

  static String pad45(String p) {
    StringBuilder b = new StringBuilder(p);
    while (b.length() < 45) b.append('0');
    return b.toString();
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

  /** tc90 夹具 (列序: atc900,aab001,atb900,atb930,aae00p,atb90r,aae002,aae003,aae100,atc90b,atc90c,atc90d,atc90i,atc90a,aaa401,atc90p,aaa201,aaa202) */
  static void ins90(String atc900, String aab001, String atb900, String atb930, String aep,
                    String r, String aae002, String aae003, String aae100,
                    String b, String c, String d, String i, String a, String f401,
                    String p90, String a201, String a202) throws SQLException {
    ins("TC90", "ATC900,AAC001,AAB001,ATB900,ATB930,AAE00P,ATB90R,AAE002,AAE003,AAE100,ATC90B,ATC90C,ATC90D,ATC90I,ATC90A,AAA401,ATC90P,AAA201,AAA202,ATC90G,ATC9WC",
        atc900 + "," + (Long.parseLong(atc900) + 509930000L) + "," + aab001 + "," + atb900 + "," + atb930 + ",'" + aep + "','" + r + "'," +
        aae002 + "," + (aae003 == null ? "NULL" : aae003) + ",'" + aae100 + "'," +
        dd(b) + "," + dd(c) + "," + dd(d) + "," + dd(i) + ",'" + a + "','" + f401 + "','" + p90 + "'," +
        a201 + "," + (a202 == null ? "NULL" : a202) + ",'1',NULL");
  }

  /** tc93 夹具 (atc930,atc900,atb900,atb930,aab001,atc931,aac002,aac003,atc93aa,atc93k,atc93s,atc93d,atc93c,bbb001,bbb002,aae002,atc9p3,atb90a,atb90z) */
  static void ins93(String atc930, String atc900, String atb900, String atb930, String aab001,
                    String atc931, String aac002, String aac003, String aa, String k, String s9,
                    String d93, String c93, String bbb001, String bbb002, String aae002,
                    String p3, String b90a, String b90z) throws SQLException {
    ins("TC93", "ATC930,ATC900,ATB900,ATB930,AAB001,ATC931,ATC932,AAC002,AAC003,ATC93AA,ATC93K,ATC93S,ATC93D,ATC93C,BBB001,BBB002,ATC93G,AAE002,ATC9P3,ATB90A,ATB90Z",
        atc930 + "," + atc900 + "," + atb900 + "," + atb930 + "," + aab001 + "," + atc931 + "," + atc931 +
        ",'" + aac002 + "','" + aac003 + "'," + aa + "," + num(k) + "," + num(s9) + "," + num(d93) + "," +
        num(c93) + ",'" + bbb001 + "','" + bbb002 + "','1'," + aae002 + "," + num(p3) + "," + b90a + "," + b90z);
  }

  /** ac10 夹具 */
  static void insAc10(String id, String atc930, String atc900, String t4, String en,
                      String baa1, String baa2, String baa3, String caa2,
                      String bba1, String bba2, String bba3, String bba4, String bba5,
                      String caa1) throws SQLException {
    ins("AC10", "ID,ATC930,ATC900,ATC9T4,ATC9EN,BAA001,BAA002,BAA003,CAA002,CAA001,BBA001,BBA002,BBA003,BBA004,BBA005",
        id + "," + atc930 + "," + atc900 + ",'" + t4 + "','" + en + "'," + num(baa1) + "," + num(baa2) + "," +
        num(baa3) + "," + num(caa2) + "," + num(caa1) + "," + num(bba1) + "," + num(bba2) + "," +
        num(bba3) + "," + num(bba4) + "," + num(bba5));
  }

  static String num(String v) { return v == null ? "NULL" : v; }
  static String dd(String d) { return d == null ? "NULL" : "TO_DATE('" + d + "','yyyy-mm-dd')"; }
}
