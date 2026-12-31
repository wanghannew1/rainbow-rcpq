-- 单575 权限面 DDL(补丁册件·幂等 IF NOT EXISTS): 用户登录+用户分权限+角色分权限。
-- 模型=旧东软角色模型转译: UP_ORG_BUSIROLE(29 角色)→wb_auth_role; UP_ORG_USER_BUSIROLE
-- (绑定)→wb_auth_user_role; UP_ORG_RESOURCE_AUTHORITY(role×菜单叶 available)→wb_auth_role_page
-- (role×页组); UP_ORG_USER(63 账号)→wb_auth_user(仅 sys_org_user_unit 43 账号宇宙·t_* 旧测试
-- 账号不入)。旧"菜单"=新侧工作台页组(26 简洁菜单键+funds 仿旧可达页·27 键域)。
-- 同步引擎不触本四表(同步表=旧库原始表·此为新侧自管面)。
-- 种子: 575_auth_seed.sql(derive_role_pages.py 机械推导 + seed_accounts_575.py 口令哈希)。

CREATE TABLE IF NOT EXISTS wb_auth_user (
  account       varchar(64)  PRIMARY KEY,
  aae011        varchar(32)  NOT NULL,
  aae019        varchar(64),
  password_hash varchar(128) NOT NULL,
  enabled       char(1)      NOT NULL DEFAULT '1',
  created_at    timestamp    NOT NULL DEFAULT now()
);

CREATE TABLE IF NOT EXISTS wb_auth_role (
  role_name   varchar(64)  PRIMARY KEY,
  role_desc   varchar(255),
  active      char(1)      NOT NULL DEFAULT '1',
  menu_leaves integer
);

CREATE TABLE IF NOT EXISTS wb_auth_user_role (
  account   varchar(64) NOT NULL,
  role_name varchar(64) NOT NULL,
  PRIMARY KEY (account, role_name)
);

CREATE TABLE IF NOT EXISTS wb_auth_role_page (
  role_name varchar(64) NOT NULL,
  page_key  varchar(32) NOT NULL,
  PRIMARY KEY (role_name, page_key)
);

CREATE INDEX IF NOT EXISTS idx_wb_auth_user_role_role ON wb_auth_user_role (role_name);

COMMENT ON TABLE wb_auth_user IS '登录账号面(单575·43 账号=sys_org_user_unit 全量·新侧自管非同步表)';
COMMENT ON COLUMN wb_auth_user.account IS '登录账号=sys_org_user_unit.account(登录名, 旧 UP_ORG_USER.USER_ACCOUNT 同域)';
COMMENT ON COLUMN wb_auth_user.aae011 IS '经办人编号=sys_org_user_unit.aae011(业务五要素随行键, 与登录号个别不同如 huol→zhangjh)';
COMMENT ON COLUMN wb_auth_user.password_hash IS '口令哈希 形 pbkdf2$120000$<saltB64>$<hashB64>=PBKDF2WithHmacSHA256/120000 迭代/16B 盐/32B 键(单575 候否决点 A 申报形·不复刻旧侧存储形)';
COMMENT ON COLUMN wb_auth_user.enabled IS '账号状态: 1=在册可用 0=停用(停用拒绝登录)';
COMMENT ON TABLE wb_auth_role IS '业务角色面(单575·29 角色=.60 UP_ORG_BUSIROLE 全量转译)';
COMMENT ON COLUMN wb_auth_role.active IS '角色活性: 1=在用(43 账号宇宙有绑定) 0=零绑定死角色(规格11 §四.5 忽略·仅登记保全 29 总账)';
COMMENT ON COLUMN wb_auth_role.menu_leaves IS '旧侧叶菜单数(.60 UP_ORG_RESOURCE_AUTHORITY×UP_LEMIS_MENU location NOT NULL 考据值·只读参照)';
COMMENT ON TABLE wb_auth_user_role IS '账号-角色绑定(单575·.60 UP_ORG_USER_BUSIROLE 43 宇宙内 223 行转译·t_* 旧测试账号 20 行不入)';
COMMENT ON TABLE wb_auth_role_page IS '角色-页组授权(单575·页组=新侧工作台页·页键域=26 简洁菜单键+funds 仿旧可达页)';
COMMENT ON COLUMN wb_auth_role_page.page_key IS '页键: unitagr/audit/unitfile/hire/imports/emplq/change/report/social/hz/insure/jishu/yue/yy/tax/special/salary/fees/tddy/calc/money/finq/tdla/approval/query/matters/funds(27 域·index.html MENU+legacy 树 target)';
