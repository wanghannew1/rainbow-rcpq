package com.jlrc.rcpq.entity

import jakarta.persistence.*
import org.hibernate.annotations.DynamicInsert
import org.hibernate.annotations.DynamicUpdate
import java.io.Serializable
import java.math.BigDecimal
import java.time.LocalDate
import java.time.LocalDateTime

@Entity
@Table(name = "TB90")
@DynamicInsert  // 261 修复批(默认值 6 处·裁1): 旧库 TB90.ATB90A/B/C DEFAULT 0+ATB90AD DEFAULT '1'
                // (user_tab_columns 实锚·ATB90AD '1'=900 行铁证)——非动态 INSERT 全列含 NULL 会覆盖
                // DEFAULT; 加注解后 NULL 字段不进 INSERT→四列吃 PG DEFAULT(与旧侧行为对齐)。
                // 证据=work/ddcp257/defaults_fix_evidence.md·副作用评估在册(显式 set null 仍写 NULL
                // =旧侧显式 NULL 同语义·merge/update 不受影响·PG 无其他 DEFAULT 列=行为差异面零)
@DynamicUpdate  // 261 修复批复验实弹课: saveAgreement INSERT 吃 DEFAULT 后, atb910 回写
                // em.merge(tb90) 触发全列 UPDATE 把 DEFAULT 列用内存 NULL 盖回(修后重放
                // atb90a/b/c/ad=N|N|N|N 实锚)——动态 UPDATE 只写脏列(atb910)保住 DEFAULT;
                // merge 脏检对比加载态快照, 显式改值/置 NULL 仍照写=整行保存语义不变
open class TB90 {
    @Id
    @GeneratedValue(strategy = GenerationType.SEQUENCE, generator = "SEQ_TB90_ATB900")
    @SequenceGenerator(name = "SEQ_TB90_ATB900", sequenceName = "SEQ_TB90_ATB900", allocationSize = 1)
    @Column(name = "ATB900")
    var atb900: Long? = null

    @Column(name = "BAZ001")
    var baz001: Long? = null

    @Column(name = "BAZ002")
    var baz002: Long? = null

    @Column(name = "AAB001")
    var aab001: Long? = null

    @Column(name = "AAB004")
    var aab004: String? = null

    @Column(name = "ATB903")
    var atb903: String? = null

    @Column(name = "ATB904")
    var atb904: String? = null

    @Column(name = "ATB905")
    var atb905: LocalDate? = null

    @Column(name = "ATB906")
    var atb906: LocalDate? = null

    @Column(name = "ATB907")
    var atb907: LocalDate? = null

    @Column(name = "ATB908")
    var atb908: String? = null

    @Column(name = "ATB909")
    var atb909: String? = null

    @Column(name = "ATB90A")
    var atb90a: BigDecimal? = null

    @Column(name = "ATB90B")
    var atb90b: BigDecimal? = null

    @Column(name = "ATB90C")
    var atb90c: String? = null

    @Column(name = "AAE100")
    var aae100: String? = null

    @Column(name = "AAE013")
    var aae013: String? = null

    @Column(name = "ATB90D")
    var atb90d: String? = null

    @Column(name = "ATB90E")
    var atb90e: String? = null

    @Column(name = "ATB90F")
    var atb90f: String? = null

    @Column(name = "ATB90G")
    var atb90g: String? = null

    @Column(name = "ATB90H")
    var atb90h: String? = null

    @Column(name = "ATB90I")
    var atb90i: String? = null

    @Column(name = "ATB90J")
    var atb90j: String? = null

    @Column(name = "AAB301")
    var aab301: String? = null

    @Column(name = "AAA021")
    var aaa021: String? = null

    @Column(name = "ATB90K")
    var atb90k: BigDecimal? = null

    @Column(name = "ATB90L")
    var atb90l: BigDecimal? = null

    @Column(name = "ATB90M")
    var atb90m: BigDecimal? = null

    @Column(name = "ATB90N")
    var atb90n: BigDecimal? = null

    @Column(name = "ATB90O")
    var atb90o: BigDecimal? = null

    @Column(name = "ATB90P")
    var atb90p: String? = null

    @Column(name = "AAE011")
    var aae011: String? = null

    @Column(name = "AAE017")
    var aae017: String? = null

    @Column(name = "AAE036")
    var aae036: LocalDateTime? = null

    @Column(name = "AAE019")
    var aae019: String? = null

    @Column(name = "AAE020")
    var aae020: String? = null

    @Column(name = "AAE022")
    var aae022: String? = null

    @Column(name = "ATB90R")
    var atb90r: String? = null

    @Column(name = "ATB90S")
    var atb90s: BigDecimal? = null

    @Column(name = "ATB90T")
    var atb90t: String? = null

    @Column(name = "ATB90U")
    var atb90u: LocalDate? = null

    @Column(name = "ATB90V")
    var atb90v: String? = null

    @Column(name = "BAE011")
    var bae011: String? = null

    @Column(name = "BAE017")
    var bae017: String? = null

    @Column(name = "BAE036")
    var bae036: LocalDate? = null

    @Column(name = "BAE019")
    var bae019: String? = null

    @Column(name = "BAE020")
    var bae020: String? = null

    @Column(name = "BAE022")
    var bae022: String? = null

    @Column(name = "ATB910")
    var atb910: Long? = null

    @Column(name = "ATB90W")
    var atb90w: String? = null

    @Column(name = "ATB90Y")
    var atb90y: String? = null

    @Column(name = "ATB90Q")
    var atb90q: String? = null

    @Column(name = "ATB90Z")
    var atb90z: BigDecimal? = null

    @Column(name = "AAB00A")
    var aab00a: String? = null

    @Column(name = "ATB90AA")
    var atb90aa: String? = null

    @Column(name = "ATB90AB")
    var atb90ab: Long? = null

    @Column(name = "ATB90AC")
    var atb90ac: String? = null

    @Column(name = "ATB90AD")
    var atb90ad: String? = null

    @Column(name = "AAB311")
    var aab311: String? = null

    @Column(name = "AAA121")
    var aaa121: String? = null

    @Column(name = "AAB321")
    var aab321: String? = null

    @Column(name = "AAA221")
    var aaa221: String? = null

}
