package com.jlrc.rcpq.service.td

import com.jlrc.rcpq.entity.TB90
import com.jlrc.rcpq.entity.TB91
import com.jlrc.rcpq.entity.TB92
import com.jlrc.rcpq.entity.TB93
import jakarta.persistence.EntityManager
import jakarta.persistence.PersistenceContext
import org.springframework.jdbc.core.JdbcTemplate
import org.springframework.stereotype.Component
import org.springframework.transaction.annotation.Transactional
import java.time.LocalDate
import java.time.LocalDateTime

/**
 * td/a 派遣协议用例（业务链起点）。
 * 语义来源：旧 tdaaService.doSave/doCommit + tdabService.doContinue（规格重写）。
 * 经办五要素=载荷/会话透传（占位族单508/512/516 已全池清零·回执561 A案裁定）。
 */
@Component
class TdaProtocolCases(
    /** 桥单 127: 统一走 Spring ObjectMapper(JavaTimeModule+update 通道容忍面,
     *  查询腿 +08:00 时间形状整行回传可入实体); 原 new ObjectMapper() 无 jsr310 模块,
     *  任何非空日期串必 IllegalArgumentException(转 unchecked 虽可回滚但属假缺口)。 */
    private val objectMapper: com.fasterxml.jackson.databind.ObjectMapper,
    private val jdbcTemplate: JdbcTemplate,
) {
    @PersistenceContext
    lateinit var em: EntityManager

    // 单516: TEST map 占位族本体删除(修前四键字面量·tb93 创建支唯一引用=commitAgreement
    // :148-151·回执561 A案透传裁定·单508 刀③/单512 同族先例=全池清零终态勿留半清态)

    /** 协议保存（tdaaService.doSave）：保存 TB90；TB91 无主键则新建日志并回写关联号 */
    @Transactional
    fun saveAgreement(
        tb90Row: Map<String, Any?>,
        tb91Row: Map<String, Any?>,
        aae011: String?,
        // 单521: 四键第 4-7 参透传(11 型 tb91 经办族出生 null 归真·单516 commitAgreement
        // 第 6-9 参同族形·旧端 doSave 暂存链框架注入 aae 五件满值=本地同步表 11 型暂存态
        // 2 行实拍锚)
        aae017: String?, aae019: String?, aae020: String?, aae022: String?,
    ): Map<String, Any?> {
        val tb90 = toEntity<TB90>(tb90Row)
        val tb91 = toEntity<TB91>(tb91Row)
        // 单494: tb91.aae011 经办兜底(修前 :38-66 全函数对 aae011 零触——前端载荷顶层键
        // unitagr.js :306-307 {tb90, tb91, aae011: oper.aae011} 被网关(修前 :590-595)拆行后丢弃
        // (只喂 audit.log)→toEntity 落 null persist=经办零落库)。旧行为=tb91.aae011 恒登录人:
        // 旧库同步表实值分布(真经办 zhangyy/wanghb/jiaq… 全库 ~12 万行·NULL 仅 155/'9999' 零行);
        // 考据勘正(铁律10·单文前提「旧 addRow 必带经办」与实文不符如实申报): 旧前端
        // tdaa_cont.js :75-81 addRow 只带 atb911/atb912/aae019/aae020/aae036 不带 aae011+
        // tdaa_cont.jsp form_2(:409) 全 readonly 四件(atb911/atb913/atb912/aae013)不含 aae011
        // →旧端经办系服务端保存通道(POJODS 框架通用服务·rowSetName
        // com.neusoft.lemis.apps.entities.baseDB.T.TB91)框架层落经办(运行时坐实·框架 jar 内)。
        // 新端同构=服务端显式兜底: 行内值优先(整行保存通道不覆盖·修前 :46-52 bae 五件回填/
        // 修前 :94-95 aab00e/aab004 兜底同形先例)·载荷空=维持 null 不造数(单文令·不引 TEST 占位)。
        if (tb91.aae011.isNullOrBlank()) tb91.aae011 = aae011?.takeIf { it.isNotBlank() }
        // 单521: 经办族四键兜底(单494 aae011 同形 takeIf·tb91Row 不含四键=前端 map 发 bae
        // 不发 aae·顶层 operAae() 五键在载荷但修前只喂 commitAgreement tb93 支=tb91 面零
        // 通道落 null。旧端锚=同步表 11 型生产行 559 行 aae 五件全满(框架注入)。载荷空=
        // 维持 null 不造数)。
        if (tb91.aae017.isNullOrBlank()) tb91.aae017 = aae017?.takeIf { it.isNotBlank() }
        if (tb91.aae019.isNullOrBlank()) tb91.aae019 = aae019?.takeIf { it.isNotBlank() }
        if (tb91.aae020.isNullOrBlank()) tb91.aae020 = aae020?.takeIf { it.isNotBlank() }
        if (tb91.aae022.isNullOrBlank()) tb91.aae022 = aae022?.takeIf { it.isNotBlank() }
        // 261 修复批裁2(tb90 bae 缺章): 旧 tdad_dialog_xinqsh.js resetForm(:62-69) 对 tb90
        // 整行预盖 BAE 六件(getUserInfo 实时取+BAE036=DB 时间)随 doSave 落表——新侧 API 面
        // 操作者仅由请求载荷携带(approval.js tdaaSave tb91 ...api.operBae()), 同构对值=
        // 从 tb91 取 bae 五件回填 tb90+bae036=当日(auditProtocol bae036=now() 同款);
        // tb91 无 bae 面的直连 API 腿不补=维持原状不越权。
        if (tb91.bae011 != null || tb91.bae017 != null || tb91.bae019 != null ||
            tb91.bae020 != null || tb91.bae022 != null) {
            tb90.bae011 = tb91.bae011; tb90.bae017 = tb91.bae017
            tb90.bae019 = tb91.bae019; tb90.bae020 = tb91.bae020
            tb90.bae022 = tb91.bae022
            if (tb90.bae036 == null) tb90.bae036 = LocalDate.now()
        }
        if (tb90.atb900 == null) em.persist(tb90) else em.merge(tb90)
        em.flush() // 使 SEQ_TB90_ATB900 生成协议号
        if (tb91.atb910 == null) {
            tb91.atb91z = tb90.atb900
            tb91.atb912 = "1"
            em.persist(tb91)
            em.flush()
            tb90.atb910 = tb91.atb910
            em.merge(tb90)
        } else {
            em.merge(tb91)
        }
        return mapOf("atb900" to tb90.atb900, "atb910" to tb90.atb910)
    }

    /** 协议提交（tdaaService.doCommit）：更新协议/日志；无批次时创建 TB93 派遣批次（状态 02/1）。
     *  桥单 155/T4 随迁：提交态三步收进服务端——①atb903 协议编号生成（旧 tdaa_cont.js:139
     *  HQL verbatim: to_char(sysdate,'yyyyMM')||lpad(nvl(max(substr(atb903,7))+1,1),4,'0')，
     *  行号以旧源实文为准；atb903 空时生成，已有值不覆盖=旧端整行保存语义）；
     *  ②atb90r='2'/atb912='2' 强制（旧 :140-141 setItemValue，前端表单不再依赖）；
     *  ③tb91.aab00e/aab004←AB01（旧 :142-143）+TB93.aab004(=atb931)/aab998 兜底
     *  （旧 :145-151 dc 参数=前端 ab01Store 代查转传，新侧服务端直查 AB01 同源同值，
     *  body 显式传参仍优先=透传面保留）。 */
    @Transactional
    fun commitAgreement(
        tb90Row: Map<String, Any?>,
        tb91Row: Map<String, Any?>,
        aab004: String?,
        aab998: String?,
        aae011: String?,
        // 单516: 四键第 6-9 参透传(tb93 创建支占位归真·缺键=null 落列 tb93 四键可空)
        aae017: String?, aae019: String?, aae020: String?, aae022: String?,
    ): Map<String, Any?> {
        val tb90 = toEntity<TB90>(tb90Row)
        val tb91 = toEntity<TB91>(tb91Row)
        val atb900 = tb90.atb900 ?: throw IllegalArgumentException("缺少协议号 atb900")
        // 单494: tb91.aae011 经办兜底(saveAgreement 同形·:45 注释块全锚在此不复述——
        // 修前 :77-131 两腿 persist/merge 前对 aae011 零触=同病灶)。载荷空=维持 null 不造数。
        if (tb91.aae011.isNullOrBlank()) tb91.aae011 = aae011?.takeIf { it.isNotBlank() }
        // 单521: 经办族四键兜底(saveAgreement 同形·tb91 面零通道病灶同源——载荷四键修前
        // 只落 tb93 创建支不落 tb91。旧端提交态无生产行样本(提交即审核)·审核态 557 行
        // aae 满值=注入语义在证。载荷空=维持 null 不造数。)
        if (tb91.aae017.isNullOrBlank()) tb91.aae017 = aae017?.takeIf { it.isNotBlank() }
        if (tb91.aae019.isNullOrBlank()) tb91.aae019 = aae019?.takeIf { it.isNotBlank() }
        if (tb91.aae020.isNullOrBlank()) tb91.aae020 = aae020?.takeIf { it.isNotBlank() }
        if (tb91.aae022.isNullOrBlank()) tb91.aae022 = aae022?.takeIf { it.isNotBlank() }
        if (tb90.atb903.isNullOrBlank()) tb90.atb903 = nextAtb903()
        tb90.atb90r = "2"
        if (tb90.atb900 == null) em.persist(tb90) else em.merge(tb90)
        if (tb91.atb91z == null) tb91.atb91z = atb900
        tb91.atb912 = "2"
        val ab01 = if (tb90.aab001 != null)
            jdbcTemplate.queryForList("SELECT aab00e, aab004, aab998 FROM ab01 WHERE aab001=?::numeric", tb90.aab001)
                .firstOrNull() else null
        if (tb91.aab00e == null) tb91.aab00e = ab01?.get("aab00e")?.toString()
        if (tb91.aab004 == null) tb91.aab004 = ab01?.get("aab004")?.toString()
        val effAab004 = aab004 ?: ab01?.get("aab004")?.toString()
        val effAab998 = aab998 ?: ab01?.get("aab998")?.toString() ?: ""
        if (tb91.atb910 == null) {
            em.persist(tb91)
        } else {
            // 单520: 定域点名写(单493 候裁①批·回执 569 §四)——修前 em.merge(tb91) 整对象写,
            // fresh 跨会话链载荷 atb913=""(前端 au 默认值显式带键·unitagr.js :32)覆写库原行
            // =跨会话清空病灶(atb913 全文件无守卫仅注释两现); bae 五件/其余载荷缺省列同理
            // 全列覆写面。改形=TdbeTdblCases.kt :82-83 verbatim 先例: em.find 取库原行+定域
            // 点名写——atb912 强制+atb91z/aab00e/aab004/aae011 四兜底(:105/:109/:114/:115
            // 原行续用)落库·atb913 不写+bae 五件不写(旧端 commit 不点名 bae 族·整行保存
            // 携带 DB 原值=定域不写语义对齐)+其余载荷列零反射=persist 支(新签腿)零变化。
            // find 未命中(载荷 atb910 库无行·异常链)保底 merge=修前行为。
            val db = em.find(TB91::class.java, tb91.atb910)
            if (db == null) em.merge(tb91) else {
                db.atb91z = tb91.atb91z
                db.atb912 = tb91.atb912
                db.aab00e = tb91.aab00e
                db.aab004 = tb91.aab004
                db.aae011 = tb91.aae011
            }
        }
        val existing = em.createQuery(
            "select t from TB93 t where t.atb900 = :atb900", TB93::class.java)
            .setParameter("atb900", atb900).resultList
        var tb93Created = false
        if (existing.isEmpty()) {
            val tb93 = TB93()
            tb93.atb900 = atb900
            tb93.atb900_1 = atb900
            tb93.aab001 = tb90.aab001
            tb93.atb931 = effAab004
            tb93.atb90ad = tb90.atb90ad
            tb93.aab998 = effAab998
            tb93.atb934 = "02"
            tb93.atb935 = "1"
            tb93.atb90ac = tb90.atb90ac
            tb93.atb90y = tb90.atb90y
            tb93.atb90aa = tb90.atb90aa
            tb93.atb90ab = tb90.atb90ab
            tb93.atb90a = tb90.atb90a
            tb93.atb90b = tb90.atb90b
            tb93.atb90z = tb90.atb90z
            tb93.atb90c = tb90.atb90c
            // 单508(回执552 验收§10 裁定①): tb93.aae011 占位→真经办——修前 :141 `TEST["aae011"]`
            // =TEST map '9999' 占位(旧库 tb93.aae011 值域硬证: 真经办 zhuoht 677/zhangx 167…分布+
            // NULL 365 行+'9999' 零行=占位纯新端造数·nullability 双侧 TB93.AAE011=Y varchar(20)
            // work/ddcp508/ora_nullable_tb93.log)。改形=commitAgreement 第 5 参 aae011 同源
            // (单494 :95 兜底同参·载荷空维持 null 不造数·旧端运行态 NULL 同形)。单516: TEST map
            // 其余四件占位归真=本类第 6-9 参透传(网关 REQ-tdaa_cont-Commit 顶层拆键)+TEST map
            // 本体同刀删除(全池清零终态)。
            tb93.aae011 = aae011?.takeIf { it.isNotBlank() }
            tb93.aae017 = aae017?.takeIf { it.isNotBlank() }
            tb93.aae020 = aae020?.takeIf { it.isNotBlank() }
            tb93.aae019 = aae019?.takeIf { it.isNotBlank() }
            tb93.aae022 = aae022?.takeIf { it.isNotBlank() }
            tb93.aae036 = LocalDateTime.now()
            em.persist(tb93)
            tb93Created = true
        }
        return mapOf("atb900" to atb900, "atb903" to tb90.atb903, "tb93Created" to tb93Created)
    }

    /** 协议编号生成。旧形=to_char(sysdate,'yyyyMM')||lpad(nvl(max(substr(atb903,7))+1,1),4,'0')
     *  from TB90（tdaa_cont.js:139 HQL verbatim·全表后缀 max+1 读时计算）。有意差异（单375 裁1
     *  案A 序列化·368 普查 A2② 竞态面）：并发同算同值=静默重号（375 修前 P2 实锚：双 '2026120555'）
     *  →序列 seq_tb90_atb903 取号（申报制通道 scripts/db/seq_cc3_375.sql·地板 554=旧形后缀 max 实拍·
     *  首发 555 与旧形逐数同形·取号语义=每次调用必新值）。月段照旧取 now() 前缀不按月重置
     *  （旧形 max 全表累计本就不按月重置·语义保持）。地板健康断言随批（floor_health353 CUSTOM 段）。 */
    private fun nextAtb903(): String =
        jdbcTemplate.queryForObject(
            "SELECT to_char(now(),'yyyyMM') || lpad(nextval('seq_tb90_atb903')::text, 4, '0')",
            String::class.java)!!

    /** 协议续签（tdabService.doContinue）：新协议落库；TB91 建新旧关联；TB93 批次迁移到新协议号；
     *  atb90w='1' 时同步 8 个批次字段到 atb900_1=原协议号 的历史行。
     *  桥单 155/T5 随迁：①新协议 atb903 编号生成（旧 tdab_dialog_xq.js:373 同款 HQL，
     *  atb903 空时生成）；②原协议 atb90p='0'（旧 :377-378 tb90Store_tmp.setItemValue("atb90p","0")
     *  整行随 saveWithOther 落库——原协议行置"续签审核中"冻结位，此前 tmp 行仅取 atb900 未落写为缺口）。 */
    @Transactional
    fun continueAgreement(
        newRow: Map<String, Any?>,
        tmpRow: Map<String, Any?>,
        tb91Row: Map<String, Any?>,
        atb90w: String?,
    ): Map<String, Any?> {
        val tb90new = toEntity<TB90>(newRow)
        val tb91 = toEntity<TB91>(tb91Row)
        val oldAtb900 = (tmpRow["atb900"] ?: throw IllegalArgumentException("缺少原协议号 atb900")).toString().toLong()
        val oldTb90 = em.find(TB90::class.java, oldAtb900)
            ?: throw IllegalArgumentException("原协议不存在: $oldAtb900")
        tb90new.atb90w = null // 原文: 续签标志清空
        if (tb90new.atb903.isNullOrBlank()) tb90new.atb903 = nextAtb903()
        if (oldTb90 != null) {
            oldTb90.atb90p = "0" // 旧 xq.js:377-378 tb90Store_tmp atb90p='0'
            em.merge(oldTb90)
        }
        if (tb90new.atb900 == null) em.persist(tb90new) else em.merge(tb90new)
        em.flush()
        tb91.atb91z = tb90new.atb900
        tb91.atb900 = oldAtb900.toString()
        if (tb91.atb910 == null) em.persist(tb91) else em.merge(tb91)
        em.flush()
        tb90new.atb910 = tb91.atb910
        em.merge(tb90new)
        // 批次迁移: TB93.atb900 旧→新
        em.createQuery("update TB93 t set t.atb900 = :newId where t.atb900 = :oldId")
            .setParameter("newId", tb90new.atb900)
            .setParameter("oldId", oldAtb900)
            .executeUpdate()
        if (atb90w == "1") {
            em.createQuery(
                """update TB93 t set t.atb90ac = :ac, t.atb90y = :y, t.atb90aa = :aa, t.atb90ab = :ab,
                   t.atb90a = :a, t.atb90b = :b, t.atb90z = :z, t.atb90ad = :ad
                   where t.atb900_1 = :oldId""".trimIndent())
                .setParameter("ac", tb90new.atb90ac)
                .setParameter("y", tb90new.atb90y)
                .setParameter("aa", tb90new.atb90aa)
                .setParameter("ab", tb90new.atb90ab)
                .setParameter("a", tb90new.atb90a)
                .setParameter("b", tb90new.atb90b)
                .setParameter("z", tb90new.atb90z)
                .setParameter("ad", tb90new.atb90ad)
                .setParameter("oldId", oldAtb900)
                .executeUpdate()
        }
        return mapOf(
            "newAtb900" to tb90new.atb900,
            "oldAtb900" to oldAtb900,
            "atb910" to tb90new.atb910,
        )
    }

    /** 终/中止申请（桥单 155/T1，旧 tdab_dialog_zz.js 亲读复刻）。旧端两段双存（doConfirm
     *  :74-82：第一段 TB90+TB91(atb91z=0) 存→回调取回 atb910→TB91.atb91z=atb900 再存第二段）
     *  的终态在本方法单事务内一次达成：TB91 atb91z=atb900 落定+TB90.atb910=atb910 回填
     *  （旧 :75-76 终态锚）。载入腿（旧 doQuery :43-49：atb90u=当前时间/atb90r='2'/bae 五要素
     *  /bae036）由前端弹窗打开即置（approval.js openZz），服务端对 atb90r/atb90p 兜底强制
     *  （atb90r='2' :44、atb90p='0' :72）。atb913 文案（旧 :19-25）由前端拼好传入。 */
    @Transactional
    fun terminateApply(
        tb90Row: Map<String, Any?>,
        tb91Row: Map<String, Any?>,
    ): Map<String, Any?> {
        val tb90 = toEntity<TB90>(tb90Row)
        val tb91 = toEntity<TB91>(tb91Row)
        val atb900 = tb90.atb900 ?: throw IllegalArgumentException("缺少协议号 atb900")
        val managed = em.find(TB90::class.java, atb900)
            ?: throw IllegalArgumentException("协议不存在: $atb900")
        // 475/L44① 校验前置=先验后改(loc-r1 F1b2/F2b 实拍课: managed 赋值在先时早退 return 仍随
        // 事务提交 flush 脏态——atb90r='2' 照置状态机跳步+合法 atb90u 半程落库; @Transactional 正常
        // return 不回滚, managed 脏态必落)。故日期两键先验, 验不过即在零赋值点退出=报错零写入。
        for (c in listOf("atb90u", "bae036")) {
            val v = tb90Row[c] ?: continue
            parseDate10(v) ?: return mapOf(
                "error" to (if (c == "atb90u") "终止日期格式不正确(ORA-01840)" else "经办日期格式不正确(ORA-01840)"),
                "code" to -30001,
            )
        }
        managed.atb90r = "2"   // 旧 zz.js:44
        managed.atb90p = "0"   // 旧 zz.js:72 doConfirm
        for (c in listOf("atb90u", "atb90v", "bae011", "bae017", "bae019", "bae020", "bae022", "bae036")) {
            val v = tb90Row[c] ?: continue
            when (c) {
                // 475/L44① 显式报错中止(原 runCatching 丢弃 Result=坏日期静默保旧值·atb90r='2' 照置
                // 状态机无声跳步·fb-r2 F1 坐实): 旧端日期转换在框架通用保存通道 Oracle 隐式 TO_DATE 层,
                // 坏日期出口=转换报错经框架回显(框架层推断·铁律10 如实标·L44 §7.0)——文案=档案 §7.1
                // 拟定形; 可达形=JSON 数组形(toEntity JavaTimeModule 数组形放行·纯字符串垃圾在 toEntity
                // 先炸 InvalidFormatException 400 不可达此路径)。下方 ?: return 出口=前置校验兜底
                // (防御保留·loc-r2 后应为不可达)。
                "atb90u" -> managed.atb90u = parseDate10(v)
                    ?: return mapOf("error" to "终止日期格式不正确(ORA-01840)", "code" to -30001)
                "atb90v" -> managed.atb90v = v.toString()
                "bae011" -> managed.bae011 = v.toString()
                "bae017" -> managed.bae017 = v.toString()
                "bae019" -> managed.bae019 = v.toString()
                "bae020" -> managed.bae020 = v.toString()
                "bae022" -> managed.bae022 = v.toString()
                "bae036" -> managed.bae036 = parseDate10(v)
                    ?: return mapOf("error" to "经办日期格式不正确(ORA-01840)", "code" to -30001)
                else -> {}
            }
        }
        em.merge(managed)
        tb91.atb911 = "14"     // 旧 zz.js:53 addRow
        tb91.atb912 = "2"      // 旧 zz.js:54
        if (tb91.atb91z == null) tb91.atb91z = atb900 // 旧 doConfirm :76 终态(第二段)
        if (tb91.atb910 == null) em.persist(tb91) else em.merge(tb91)
        em.flush() // SEQ_TB91_ATB910 取号(旧第一段保存的取号目的)
        managed.atb910 = tb91.atb910 // 旧 zz.js:75 终态回填
        em.merge(managed)
        return mapOf("atb900" to atb900, "atb910" to tb91.atb910)
    }

    /** 协议信息审核·单笔（桥单 155/T2，旧四 dialog doSave 逐行亲读复刻；废除旧 audit.js
     *  :315-316 一刀切 {atb90r:'3',aae100:'1',atb912:'3'}）。分支与写集：
     *  '11' 新签（xinqsh.js doSave :76-92）：通过 atb90r='3'+aae100='1'；不通过 atb90r='4'
     *       （两支均无第三列写，aae100 只在通过支出现）。
     *  '12' 续签（xuqsh.js doSave :123-155 纯过程调用 PRC_协议续签审核；过程体 dump
     *       scripts/db/work/audit_PKG_人才派遣.sql:916-966 亲读）：通过 新协议(atb91z)
     *       atb90r='3'+aae100='1' + 原协议(b91.atb900) atb90r='5'+aae100='0'；
     *       不通过 新协议 atb90r='4'（旧协议恢复块系源注释死码，不实现）；
     *       TB91 查无→appCode=-1 '未查询到审核信息'（:926-931 verbatim）。
     *  '13' 变更（bgsh.js doSave :190-237）：通过 TB92(atb920=atb91z) 十字段抄回 TB90
     *       +atb90r='3'，无 aae100 写；不通过 atb90r='4'。忠实保留旧 :198 缺陷——
     *       atb90aa 取 TB92.atb90aa 原值列（其余九列全取 `_` 变更列），抄回原值=空抄；
     *       批量通道 SH '13' 支取 atb90aa_ 与本单笔面不同源，两态并存如实登记。
     *  '14' 终/中止（zzsh.js doSave :68-84）：通过 atb90r='5'+aae100='0'；不通过 atb90r='4'。
     *  四支通过/不通过均 TB91 盖章（atb912=结果+aae013 意见+bae011/017/019/020/022+bae036=now；
     *  旧 resetForm :62-69 整行保存的变更列面）。 */
    @Transactional
    fun auditProtocol(
        atb911: String,
        atb912: String,
        aae013: String?,
        atb910: Long?,
        atb91z: Long?,
        aae011: String?, aae017: String?, aae019: String?, aae020: String?, aae022: String?,
    ): Map<String, Any?> {
        if (atb912 == "4" && aae013.isNullOrBlank())
            throw IllegalArgumentException("审核不通过必须录入审核意见") // 旧 doChange :56-65 '4'→aae013 必录
        // 475/L44② 必录门(L39 同族·沿 :272 旧锚必录语义): atb91z=行定位键('11'/'12'/'14'=协议号
        // atb900·'13'=变更号 atb920)——旧端保存走行实体通道按主键定位必录(框架层推断锚·L44 §5);
        // 新端 null 绑 `?::numeric` 谓词 UNKNOWN→UPDATE 零行→appCode=1 假成功(fb-r2 F4/F5 坐实)。
        // 门形 appCode=-1+errMsg=:283 既有失败出口同款(网关 :630 转顶层 error 信封)。
        val b91z: Long = atb91z
            ?: return mapOf("appCode" to -1, "errMsg" to "缺少协议号, 无法审核",
                "atb911" to atb911, "atb912" to atb912)
        var appCode = 1
        var errMsg: String? = null
        when (atb911) {
            "11" -> if (atb912 == "3")
                jdbcTemplate.update("UPDATE tb90 SET atb90r='3', aae100='1' WHERE atb900=?::numeric", b91z.toString())
            else
                jdbcTemplate.update("UPDATE tb90 SET atb90r='4' WHERE atb900=?::numeric", b91z.toString())
            "12" -> {
                val b91 = jdbcTemplate.queryForList("SELECT * FROM tb91 WHERE atb910=?::numeric", atb910).firstOrNull()
                if (b91 == null) {
                    appCode = -1; errMsg = "未查询到审核信息"
                } else if (atb912 == "3") {
                    jdbcTemplate.update("UPDATE tb90 SET atb90r='3', aae100='1' WHERE atb900=?::numeric", b91z.toString())
                    jdbcTemplate.update("UPDATE tb90 SET atb90r='5', aae100='0' WHERE atb900=?::numeric", b91["atb900"]?.toString())
                } else {
                    jdbcTemplate.update("UPDATE tb90 SET atb90r='4' WHERE atb900=?::numeric", b91z.toString())
                }
            }
            "13" -> if (atb912 == "3") {
                val b92 = jdbcTemplate.queryForList("SELECT * FROM tb92 WHERE atb920=?::numeric", b91z).firstOrNull()
                    ?: throw IllegalArgumentException("未查询到变更信息 atb920=$b91z")
                jdbcTemplate.update(
                    """UPDATE tb90 SET aab004=?, atb90y=?, atb90aa=?, atb90ab=?, atb905=?,
                       atb906=?, atb907=?, atb90a=?, atb90b=?, atb90z=?, atb90r='3'
                       WHERE atb900=?::numeric""",
                    b92["aab004_"], b92["atb90y_"], b92["atb90aa"] /* 旧 bgsh.js:198 忠实: 原值列非 atb90aa_ */,
                    b92["atb90ab_"], b92["atb905_"], b92["atb906_"], b92["atb907_"],
                    b92["atb90a_"], b92["atb90b_"], b92["atb90z_"], b92["atb900"])
            } else
                jdbcTemplate.update("UPDATE tb90 SET atb90r='4' WHERE atb900=?::numeric", b91z.toString())
            "14" -> if (atb912 == "3")
                jdbcTemplate.update("UPDATE tb90 SET atb90r='5', aae100='0' WHERE atb900=?::numeric", b91z.toString())
            else
                jdbcTemplate.update("UPDATE tb90 SET atb90r='4' WHERE atb900=?::numeric", b91z.toString())
            else -> throw IllegalArgumentException("未知审核类型 atb911=$atb911")
        }
        if (atb910 != null) jdbcTemplate.update(
            """UPDATE tb91 SET atb912=?, aae013=?, bae011=?, bae017=?, bae036=now(),
               bae019=?, bae020=?, bae022=? WHERE atb910=?::numeric""",
            atb912, aae013, aae011, aae017, aae019, aae020, aae022, atb910)
        return mapOf("appCode" to appCode, "errMsg" to errMsg, "atb911" to atb911, "atb912" to atb912)
    }

    /** 协议变更申请提交（桥单 155/T3，旧 tdac_cont.js doConfirm :341-365 亲读复刻）。
     *  旧端两段双存（第一段 TB92(atb910=0)+TB91(atb91z=0)+TB90tmp 存→回调 TB92.atb910=TB91.atb910
     *  +TB91.atb91z=TB92.atb920 再存）的终态单事务达成：TB92 persist→TB91 persist(atb91z=atb920)
     *  →TB90 atb90r='2'（:349）→flush 取 atb910→TB92.atb910 回填（:360 终态）。
     *  TB91.aab00e/aab004←AB01（旧 :352-356 getValueByHql 查 AB01，服务端直查同源）。 */
    @Transactional
    fun changeCommit(
        tb92Row: Map<String, Any?>,
        tb91Row: Map<String, Any?>,
        tb90Row: Map<String, Any?>,
    ): Map<String, Any?> {
        val tb92 = toEntity<TB92>(tb92Row)
        val tb91 = toEntity<TB91>(tb91Row)
        val tb90 = toEntity<TB90>(tb90Row)
        val atb900 = tb90.atb900 ?: throw IllegalArgumentException("缺少协议号 atb900")
        if (tb92.atb910 == null || tb92.atb910 == 0L) tb92.atb910 = 0L // 旧 :350 占位, 终态由 flush 后回填
        if (tb92.atb900 == null) tb92.atb900 = atb900
        em.persist(tb92)
        em.flush() // SEQ 取 atb920
        val managed = em.find(TB90::class.java, atb900)
            ?: throw IllegalArgumentException("协议不存在: $atb900")
        managed.atb90r = "2" // 旧 :349 TB90tmp atb90r='2'
        em.merge(managed)
        tb91.atb911 = "13"   // 旧 resetForm :63 addRow
        tb91.atb912 = "2"    // 旧 resetForm :64
        if (tb91.atb91z == null || tb91.atb91z == 0L) tb91.atb91z = tb92.atb920 // 旧 :361 终态
        val ab01 = if (managed.aab001 != null)
            jdbcTemplate.queryForList("SELECT aab00e, aab004 FROM ab01 WHERE aab001=?::numeric", managed.aab001)
                .firstOrNull() else null
        tb91.aab00e = ab01?.get("aab00e")?.toString() // 旧 :352-356
        tb91.aab004 = ab01?.get("aab004")?.toString()
        if (tb91.atb910 == null) em.persist(tb91) else em.merge(tb91)
        em.flush() // SEQ 取 atb910
        tb92.atb910 = tb91.atb910 // 旧 :360 终态回填
        em.merge(tb92)
        return mapOf("atb920" to tb92.atb920, "atb910" to tb91.atb910, "atb900" to atb900)
    }

    /** 475/L44①: take(10) 截取语义保持(旧 JS 全串传·截日期位·ISO 前 10 字符); 失败返 null
     *  =显式报错由调用臂转 error/code=-30001 信封(472⑤/475② 先例形)——原 runCatching 丢弃
     *  Result 形的吞错面即此处 getOrNull 与丢弃之别: 前者必有出口承接, 后者静默。 */
    private fun parseDate10(v: Any?): LocalDate? =
        runCatching { LocalDate.parse(v.toString().take(10)) }.getOrNull()

    @Suppress("UNCHECKED_CAST")
    private inline fun <reified T : Any> toEntity(row: Map<String, Any?>): T =
        objectMapper.convertValue(
            row.filterKeys { it != "__state" }, T::class.java)
}
