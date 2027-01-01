/* 权限管理页(单583·用户首令): 账号↔角色绑定 / 角色↔页组授权 / 账号停用启用 / 口令重置。
   新侧新增页——无旧系统对应叶(旧侧权限=SQL 直改无界面), wb-dsf-tip 旧锚标注不适用(如实申报)。
   后端 /wb/authadmin 族(AuthAdminController); 防自锁=前端禁用+后端守卫双门。 */
(() => {
  const { reactive, ref, onMounted } = Vue;

  // 授权页键 28 域白名单(与 AuthAdminController.PAGE_KEYS 同表: 26 简洁菜单键+funds+authadmin)
  const PAGE_LABELS = {
    unitagr: "单位协议申请", audit: "审核台", unitfile: "单位与个人档案",
    hire: "新签导入", imports: "合同批量导入", emplq: "员工查询与调转", change: "续签 / 终止",
    report: "异动申请", social: "社保 / 医保报盘", hz: "社保报增回盘", insure: "参保变更 / 停保",
    jishu: "基数申报(年度)", yue: "月转款对账", yy: "异议处理", tax: "税务回盘 / 报盘",
    special: "专项登记导入", salary: "工资核对", fees: "费用查询与模板", tddy: "经济补偿金清单",
    calc: "险金测算", money: "到账 / 发票", finq: "发票查询与申请", tdla: "工资发放",
    approval: "参数管理", query: "统计查询", matters: "事项与提醒",
    funds: "资金四叶(tdls/tdld/tdlw/tdlc 仿旧可达)", authadmin: "权限管理(本页)",
  };
  const PAGE_KEYS = Object.keys(PAGE_LABELS);

  WB.pages.authadmin = {
    template: `
    <div class="page">
      <el-alert type="info" :closable="false" style="margin-bottom:10px"
        title="角色 / 绑定 / 页组变更对该账号【下次登录】生效(会话页组=登录时算好); 口令重置后该账号须用新口令重新登录。所有变更留痕 wb_audit_log(authadmin:* 动作)。" />
      <el-tabs v-model="tab">
        <el-tab-pane name="users" label="账号与角色">
          <el-table :data="u.rows" size="small" border stripe style="width:100%" height="560">
            <el-table-column prop="account" label="账号" width="130"/>
            <el-table-column prop="aae019" label="姓名" width="110"/>
            <el-table-column prop="aae011" label="经办号" width="110"/>
            <el-table-column label="角色" min-width="240">
              <template #default="s">{{ (s.row.roles || []).join('、') || '—' }}</template>
            </el-table-column>
            <el-table-column label="状态" width="80">
              <template #default="s">
                <el-tag :type="s.row.enabled === '1' ? 'success' : 'danger'" size="small">
                  {{ s.row.enabled === '1' ? '启用' : '停用' }}</el-tag>
              </template>
            </el-table-column>
            <el-table-column label="操作" width="230">
              <template #default="s">
                <el-button size="small" type="primary" plain @click="openBind(s.row)">绑定角色</el-button>
                <el-button size="small" :type="s.row.enabled === '1' ? 'danger' : 'success'" plain
                  :disabled="isSelf(s.row)" @click="doEnable(s.row)">
                  {{ isSelf(s.row) ? '当前账号' : (s.row.enabled === '1' ? '停用' : '启用') }}</el-button>
                <el-button size="small" plain @click="openPw(s.row)">重置口令</el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-tab-pane>
        <el-tab-pane name="roles" label="角色与页组">
          <el-table :data="r.rows" size="small" border stripe style="width:100%" height="560">
            <el-table-column prop="role_name" label="角色" width="200"/>
            <el-table-column prop="role_desc" label="说明" min-width="200"/>
            <el-table-column label="活性" width="80">
              <template #default="s">
                <el-tag :type="s.row.active === '1' ? 'success' : 'info'" size="small">
                  {{ s.row.active === '1' ? '在用' : '零绑定' }}</el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="menu_leaves" label="旧叶数" width="80"/>
            <el-table-column label="页组" min-width="280">
              <template #default="s">{{ (s.row.pages || []).join('、') || '—' }}</template>
            </el-table-column>
            <el-table-column label="操作" width="110">
              <template #default="s">
                <el-button size="small" type="primary" plain @click="openPages(s.row)">页组授权</el-button>
              </template>
            </el-table-column>
          </el-table>
        </el-tab-pane>
      </el-tabs>

      <el-dialog v-model="bind.vis" title="绑定角色" width="480" append-to-body>
        <div style="margin-bottom:6px;color:#606266">账号: {{ bind.account }}
          <span v-if="isSelfRow(bind.account)" style="color:#c0c4cc">(当前登录账号)</span></div>
        <el-checkbox-group v-model="bind.sel">
          <el-checkbox v-for="o in roleOpts" :key="o" :value="o" :label="o"
            :disabled="isSelfRow(bind.account) && bind.sel.length === 1 && bind.sel[0] === o"
            style="margin:0 14px 6px 0;width:200px"/>
        </el-checkbox-group>
        <template #footer>
          <el-button @click="bind.vis = false">取消</el-button>
          <el-button type="primary" :loading="bind.busy" @click="saveBind">保存绑定</el-button>
        </template>
      </el-dialog>

      <el-dialog v-model="pw.vis" title="重置口令" width="440" append-to-body @closed="pwClosed">
        <div style="margin-bottom:8px;color:#606266">账号: {{ pw.account }}</div>
        <el-radio-group v-model="pw.mode" style="margin-bottom:10px">
          <el-radio value="gen">随机生成(服务端·仅显示一次)</el-radio>
          <el-radio value="input">手输新口令</el-radio>
        </el-radio-group>
        <el-input v-if="pw.mode === 'input'" v-model="pw.input" type="password" show-password
          placeholder="新口令(下限 8 字符)" style="margin-bottom:10px"/>
        <el-alert v-if="pw.result" type="warning" :closable="false"
          :title="'新口令(仅此一次显示, 关闭后不可再查看): ' + pw.result"/>
        <template #footer>
          <el-button @click="pw.vis = false">关闭</el-button>
          <el-button type="primary" :loading="pw.busy" @click="savePw">
            {{ pw.result ? '已重置' : '确认重置' }}</el-button>
        </template>
      </el-dialog>

      <el-dialog v-model="pg.vis" title="页组授权" width="560" append-to-body>
        <div style="margin-bottom:6px;color:#606266">角色: {{ pg.role }}</div>
        <el-checkbox-group v-model="pg.sel">
          <el-checkbox v-for="k in pageKeys" :key="k" :value="k" :label="k"
            :disabled="pg.role === '系统管理' && k === 'authadmin'"
            style="margin:0 14px 6px 0;width:240px">{{ k }} {{ PAGE_LABELS[k] }}</el-checkbox>
        </el-checkbox-group>
        <template #footer>
          <el-button @click="pg.vis = false">取消</el-button>
          <el-button type="primary" :loading="pg.busy" @click="savePages">保存授权</el-button>
        </template>
      </el-dialog>
    </div>
    `,
    setup() {
      const api = window.WB.api;
      const tab = ref("users");
      const u = reactive({ rows: [] });
      const r = reactive({ rows: [] });
      const bind = reactive({ vis: false, busy: false, account: "", sel: [] });
      const pw = reactive({ vis: false, busy: false, account: "", mode: "gen", input: "", result: "" });
      const pg = reactive({ vis: false, busy: false, role: "", sel: [] });
      const isSelf = (row) => WB.session && WB.session.account === row.account;
      const isSelfRow = (account) => WB.session && WB.session.account === account;
      const roleOpts = ref([]);
      const pageKeys = PAGE_KEYS;

      async function load() {
        u.rows = (await api.wb("/authadmin/users")) || [];
        r.rows = (await api.wb("/authadmin/roles")) || [];
        roleOpts.value = r.rows.filter(x => x.active === "1").map(x => x.role_name);
      }
      function openBind(row) {
        bind.account = row.account; bind.sel = [...(row.roles || [])]; bind.vis = true;
      }
      async function saveBind() {
        bind.busy = true;
        try {
          const res = await api.wb("/authadmin/bind", { account: bind.account, roles: bind.sel });
          ElementPlus.ElMessage.success("绑定已保存(变更 " + res.updated + " 项·下次登录生效)");
          bind.vis = false; await load();
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { bind.busy = false; }
      }
      async function doEnable(row) {
        const to = row.enabled === "1" ? "0" : "1";
        const verb = to === "0" ? "停用" : "启用";
        try { await ElementPlus.ElMessageBox.confirm(
          "确认" + verb + "账号 " + row.account + " ?" + (to === "0" ? " 停用后该账号将无法登录。" : ""),
          "提示", { type: "warning" }); } catch (e) { return; }
        try {
          await api.wb("/authadmin/enable", { account: row.account, enabled: to });
          ElementPlus.ElMessage.success("已" + verb);
          await load();
        } catch (e) { ElementPlus.ElMessage.error(e.message); }
      }
      function openPw(row) {
        pw.account = row.account; pw.mode = "gen"; pw.input = ""; pw.result = ""; pw.vis = true;
      }
      async function savePw() {
        pw.busy = true;
        try {
          const res = await api.wb("/authadmin/password",
            { account: pw.account, password: pw.mode === "input" ? pw.input : "" });
          if (res.generated) { pw.result = res.password; pw.busy = false; }
          else {
            ElementPlus.ElMessage.success("口令已重置");
            pw.vis = false; pw.busy = false;
          }
        } catch (e) { ElementPlus.ElMessage.error(e.message); pw.busy = false; }
      }
      function pwClosed() { pw.result = ""; pw.input = ""; }
      function openPages(row) {
        pg.role = row.role_name; pg.sel = [...(row.pages || [])]; pg.vis = true;
      }
      async function savePages() {
        pg.busy = true;
        try {
          const res = await api.wb("/authadmin/pages", { role: pg.role, pages: pg.sel });
          ElementPlus.ElMessage.success("授权已保存(变更 " + res.updated + " 项·下次登录生效)");
          pg.vis = false; await load();
        } catch (e) { ElementPlus.ElMessage.error(e.message); } finally { pg.busy = false; }
      }

      onMounted(load);
      return { tab, u, r, bind, pw, pg, isSelf, isSelfRow, roleOpts, pageKeys, PAGE_LABELS,
               load, openBind, saveBind, doEnable, openPw, savePw, pwClosed, openPages, savePages };
    },
  };
})();
