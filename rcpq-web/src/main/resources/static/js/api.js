/* 工作台共享基座: fetch 封装 / 全局状态 / 小工具。页面文件通过 window.WB 使用。 */
window.WB = window.WB || {};
WB.pages = WB.pages || {};
WB.ui = WB.ui || {};
(() => {
  const { reactive } = Vue;

  const DEFAULT_OPER = { account: "jiaq", aae011: "jiaq", aae017: "4101", aae019: "贾悫",
    aae020: "吉林省彩虹人才开发咨询服务有限公司", aae022: "410100000000", isleader: "0" };
  const store = reactive({ oper: DEFAULT_OPER, opers: [DEFAULT_OPER] });

  async function post(path, body) {
    const r = await fetch(path, { method: "POST",
      headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
    let b = null;
    try { b = await r.json(); } catch (e) { /* 非 JSON 错误体 */ }
    if (!r.ok) {
      // 桥单 127: 网关错误面 JSON {error,code} 透出为可读消息(原 "HTTP 500/400" 文案不可定位)
      throw new Error((b && b.error) || ("HTTP " + r.status));
    }
    // 249 批(探针 A92_reinsert_guard 实证): 网关业务错=HTTP 200+{error,code:-30001} 形态
    // (IllegalArgumentException 等)——只查 HTTP 状态会把业务错当成功返回(用户见「已保存
    // (改 0 增 0)」假成功)。对齐旧端 ds 失败弹错框语义: 200 响应体含 error 键同抛透出
    if (b && b.error) throw new Error(b.error);
    return b;
  }
  async function get(path) {
    const r = await fetch(path);
    if (!r.ok) throw new Error("HTTP " + r.status);
    return r.json();
  }
  /** /proc 过程网关: appCode!=1 视为失败抛错(errMsg 透出), 成功返回完整结果 */
  async function proc(name, body) {
    const r = await post("/proc/" + encodeURIComponent(name), body);
    if (r.appCode !== 1) {
      const e = new Error(r.errMsg || ("appCode=" + r.appCode));
      e.result = r;
      throw e;
    }
    return r;
  }
  /** /wb 工作台端点: 不带 body 走 GET, 带 body 走 POST; path 以 / 开头(自动加 /wb 前缀) */
  function wb(path, body) { return body === undefined ? get("/wb" + path) : post("/wb" + path, body); }
  /** 交互网关行编辑保存(整行提交) */
  function interaction(code, body) { return post("/interaction/" + encodeURIComponent(code), body); }
  /** 交互网关查询腿(GET → QueryExecutor 等值+模糊(单301: like=包含/rlike=前缀), 10 行/页); 桥单 071 审核台 */
  function iquery(code, params) {
    const u = new URLSearchParams();
    for (const [k, v] of Object.entries(params || {})) if (v !== "" && v != null) u.set(k, v);
    const q = u.toString();
    return get("/interaction/" + encodeURIComponent(code) + (q ? "?" + q : ""));
  }

  // ── 查询竞态序号令牌(单452 M16 窄化·v2 申报件裁定案 2026-12-17) ──
  // 通道无关两原语+iquery 糖纸: seqTag(state) 发请求前取号(state.__seq 自增);
  // isStale(state, tag) 号≠当前=慢响应后到→丢弃。**接线硬序: stale 判定必须置于
  // then/await 体首行**(先于一切状态写回——audit.js 空页回跳重入支/approval loadG
  // 循环逐格 await 双实证)。语义=「stale 丢弃」全仓一致(不混取消·AbortController
  // 二期候裁); busy 复位归新请求管(stale 响应不触 busy/不弹错——stale 必由新请求
  // 取号造成, 新请求自会复位)。复刻锚: 旧端同步提交/整页刷新=结构性「后点击者胜」,
  // 序号令牌=恢复旧运行态语义属复刻对齐非行为新增(桥日志【136】注记)。
  function seqTag(state) { state.__seq = (state.__seq || 0) + 1; return state.__seq; }
  function isStale(state, tag) { return state.__seq !== tag; }
  /** iquery 薄封装: 取号→请求→响应/错误注 __stale(then/catch 头判 r/e.__stale 丢弃) */
  function iqueryGuard(code, params, state) {
    const tag = seqTag(state);
    const stale = x => { x.__stale = isStale(state, tag); return x; };
    return iquery(code, params).then(stale, e => { throw stale(e); });
  }

  /** 码表缓存: codes('AAE00P') → Promise["1-派遣", ...] */
  const codeCache = {};
  function codes(category) {
    if (!codeCache[category]) {
      codeCache[category] = wb("/codes?category=" + encodeURIComponent(category))
        .then(rows => (rows || []).map(r => r.item))
        .catch(() => []);
    }
    return codeCache[category];
  }

  // ── 登录会话(单575): /auth/session 恒 200(auth:true=守卫形态 WB.session=me·经办人=
  //    登录身份·候否决点 C-甲形: 经办人下拉保留可切; auth:false=守卫关/未登录→
  //    WB.session=null·DEFAULT_OPER 原行为零变=既有探针电池零回归面)。
  //    走 /auth/session 而非 /auth/me 的原因: 每次进页自检在守卫关实例不得产生 401
  //    (电池「零 4xx」毯式腿兼容·r1 电池 ui497/ui494 Z 腿假红课); /auth/me 保留严格
  //    401 形供 API 消费者。AuthController 旗关时仍在册, 两形态同形工作。 ──
  async function loadSession() {
    try {
      const b = await get("/auth/session");
      if (b && b.auth) {
        WB.session = b;
        if (b.oper && b.oper.aae011) store.oper = b.oper;
      } else WB.session = null;
    } catch (e) { WB.session = null; }
    return WB.session;
  }
  /** 登出: 销毁会话→回登录页(LG-001 对照: 旧 /login.do;method=logout terminal_redirect
   *  404 缺陷不复刻·新侧合法销毁) */
  function logout() {
    return post("/auth/logout", {}).catch(() => { /* 会话已失效同视作登出 */ })
      .finally(() => { location.replace("/login.html"); });
  }
  /** 自助改密(单585·改③): POST /auth/password {oldPassword,newPassword}——须已登录会话;
   *  错误=Error(b.error)可读面(reason 原因码 old_wrong/too_short/same_as_old 挂 err.reason 形);
   *  audit 零明文恒行(服务端只记 hash_head·客户端不落任何存储)。 */
  async function changePassword(oldPw, newPw) {
    try {
      return await post("/auth/password", { oldPassword: oldPw, newPassword: newPw });
    } catch (e) {
      const m = /^(旧口令不正确|新口令下限 8 字符|新口令不得与旧口令相同)$/.exec(e && e.message || "");
      if (m) e.reason = m[1] === "旧口令不正确" ? "old_wrong"
                     : m[1] === "新口令下限 8 字符" ? "too_short" : "same_as_old";
      throw e;
    }
  }

  async function loadOpers() {
    // 单579(候否决点 C 落裁·用户 2027-01-01 当面令): 守卫开(WB.session 非空)=经办人锁定
    // 登录身份(loadSession 已绑 store.oper)——跳发 /wb/opers 省一发, 且下方 :109 reset 兜底
    // 不得覆盖 session 绑定(登录 oper 不在 DEFAULT_OPER 册时兜底会覆盖成 jiaq=锁显穿帮)。
    // 守卫关=原形保留(43 册自由选=电池 OPER=jiaq 零回归面)。
    if (WB.session) return;
    try {
      const rows = await wb("/opers");
      if (rows && rows.length) store.opers = rows;
      if (!store.opers.some(o => o.aae011 === store.oper.aae011)) store.oper = store.opers[0];
    } catch (e) { /* 保底默认经办人 */ }
  }

  /** 是否 leader(单299 池② 活过滤开关): /wb/opers 随行回 isleader
   *  (SYS_ORG_USER_EXT_LEMIS, 旧 common.js:2671 同键 aae011; 缺行='0'=非 leader 同旧语义);
   *  旧页 doQuery 非 leader zzz011/aae011 活过滤(hm/tdhaa/bc 族)与 QS 弹窗数据源收敛以此为开关 */
  function isLeader() { return store.oper.isleader === "1"; }

  /** 审核人五要素(bae011/17/19/20/22), 行编辑保存时随行提交 */
  function operBae() {
    const o = store.oper;
    return { bae011: o.aae011, bae017: o.aae017, bae019: o.aae019, bae020: o.aae020, bae022: o.aae022 };
  }
  /** 经办人五要素(aae011/17/19/20/22), /proc 过程网关用 */
  function operAae() {
    const o = store.oper;
    return { aae011: o.aae011, aae017: o.aae017, aae019: o.aae019, aae020: o.aae020, aae022: o.aae022 };
  }

  /** 批次行 ace10a 状态: 3 过 / 2 拒(带原因 ace10b) / 1 完成(已提交) */
  const BATCH_LABEL = { "3": "成功", "2": "拒绝", "1": "完成" };
  const BATCH_TYPE = { "3": "success", "2": "danger", "1": "info" };
  function batchLabel(s) { return BATCH_LABEL[s] || s || "未校验"; }
  function batchType(s) { return BATCH_TYPE[s] || "info"; }
  const CONTRACT_STATE = { "2": "待审", "3": "生效" };
  function contractState(r) { return CONTRACT_STATE[r] || (r || "-"); }
  function contractStateType(r) { return r === "3" ? "success" : (r === "2" ? "warning" : "info"); }
  /** 本地时间 yyyy-MM-ddTHH:mm:ss(交互网关 bae036 审核时间用) */
  function nowLocal() {
    return new Date(Date.now() - new Date().getTimezoneOffset() * 60000).toISOString().slice(0, 19);
  }
  /** ISO 串 → "yyyy-MM-dd HH:mm:ss" 显示(依赖后端 jackson 东八区序列化) */
  function fmtDT(s) { return s ? String(s).slice(0, 19).replace("T", " ") : ""; }
  /** ISO 串 → 日期部分 */
  function fmtD(s) { return s ? String(s).slice(0, 10) : ""; }

  // ── 读面数据导出 CSV(295 批 T3·导出族读面 toolbar 键承接) ──
  // 形状=旧 LemisGridExportMgr.doServerExport 逐支同形(cp33src :80-179 亲读·295 T2 考据):
  // 表头=列名/中文·NULL→""·数值/带毫秒日期串→="..."(防 Excel 丢格式)·逗号/换行→引号包裹
  // ·行内 \r\n→\r·行尾 \r\n·文件名 verbatim=export.csv(PojoAction.jasm:436)。
  // 编码=UTF-8+BOM(有意差异申报: 旧 GBK/gb2312→新平台统一 UTF-8, BOM 保 Excel 中文)。
  const CSV_NUM_RE = /(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}\..*\d.*|-?\d*\.?\d*|-?\d+\.?\d*|\.\d+)/;
  function csvCell(v) {
    if (v == null) return '""';
    let s = String(v);
    if (s.indexOf(",") > -1 || s.indexOf("\n") > -1) s = '"' + s + '"';
    else if (CSV_NUM_RE.test(s)) s = '="' + s + '"';
    return s.replace(/\r\n/g, "\r").replace(/\n/g, "\r");
  }
  /** rows[{col:val}] → CSV 文本(含表头行; titles 缺省=物理列名, 传 WB.zh 译名数组须与 cols 等长;
   *  每行尾含 \r\n 含末行=旧 outputColumns 循环内 write("\r\n") 同形
   *  (LemisGridExportMgr.java:226-253 客户端与 :160/:177 服务端一致)) */
  function csvText(rows, cols, titles) {
    const head = (titles && titles.length === cols.length ? titles : cols).join(",");
    return [head].concat((rows || []).map(r => cols.map(c => csvCell(r[c])).join(","))).join("\r\n") + "\r\n";
  }
  function downloadBlob(blob, name) {
    const a = document.createElement("a");
    a.href = URL.createObjectURL(blob);
    a.download = name;
    a.click();
    URL.revokeObjectURL(a.href);
  }
  /** 客户端导出: 当前已载行 → CSV Blob(旧 doClientExport=上送已载数据 同语义) */
  function csvDownload(rows, cols, titles, name) {
    downloadBlob(new Blob(["\ufeff" + csvText(rows, cols, titles)], { type: "text/csv;charset=utf-8" }),
      name || "export.csv");
  }
  /** 服务端导出: GET /interaction/export-csv 后端按同条件分页拉全(旧 doServerExport 全量 同语义);
   *  空数据门前端拦(lemis/rpc.js:767-773 文案逐字, 由调用方判 total/rows 后调) */
  async function exportCsv(code, params, cols, titles) {
    const u = new URLSearchParams();
    for (const [k, v] of Object.entries(params || {})) if (v !== "" && v != null) u.set(k, v);
    u.set("code", code);
    if (cols && cols.length) u.set("cols", cols.join(","));
    if (titles && cols && titles.length === cols.length) u.set("titles", titles.join("|"));
    u.set("__exp_aae011", store.oper.aae011 || "");
    // POST 形(旧侧服务端导出=dc.setInteraction POST 交互非 GET; 全列+标题串可超 GET URL 8K 上限);
    // 审计键用 __exp_aae011(直接名 aae011 在含该列的 store 会泄漏成 WHERE 过滤·hm 实拍 5659/52701)
    const resp = await fetch("/interaction/export-csv", {
      method: "POST",
      headers: { "Content-Type": "application/x-www-form-urlencoded;charset=UTF-8" },
      body: u.toString()
    });
    if (!resp.ok) throw new Error("导出失败: " + resp.status);
    downloadBlob(await resp.blob(), "export.csv");
  }

  WB.api = { store, post, get, proc, wb, interaction, iquery, iqueryGuard, seqTag, isStale, codes, loadSession, logout, changePassword, loadOpers, operBae, operAae, isLeader,
    batchLabel, batchType, contractState, contractStateType, nowLocal, fmtDT, fmtD,
    csvText, csvDownload, downloadBlob, exportCsv,
    // 单511: 修前 `YMD: new Date().toISOString().slice(0,10)` =模块载入一次性求值 UTC 日期
    // ——两病: ①CST 00:00-08:00 时窗=昨天(toISOString 恒 UTC·单445 H9 族三现·单500 普查
    // 立案) ②模块载入后跨夜不刷新(SPA 壳一次载入长期驻留=陈旧)。修后=getter 每取值现算
    // 本地日期域(nowLocal :115 TZ 补偿同门·调用形 api.YMD 不变=六调用方零改动·两病同治)。
    get YMD() {
      return new Date(Date.now() - new Date().getTimezoneOffset() * 60000).toISOString().slice(0, 10);
    } };
})();
