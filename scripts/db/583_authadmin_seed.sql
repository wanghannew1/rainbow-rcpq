-- 单583 权限管理页种子(权限面数据增补·幂等重放): 新角色「系统管理」+ adminzh 绑定
-- (候否决点 E=对 2027-01-01「adminzh 维持现状零绑定」裁定的修订, 候用户追认) + authadmin
-- 页组授权。手工种子件(非 derive_role_pages.py 机械生成——该工具只推导 .60 旧角色 29 个,
-- 系统管理=新侧新增角色无旧叶对应; 本文件与 derive 产物无重跑冲突, ON CONFLICT DO NOTHING)。
-- 既有 43 账号/27 页键授权行零改动; wb_auth_user.adminzh 行 575 已在册(43 宇宙全量), 不重插。
-- 落库后: wb_auth_role 30 行 / wb_auth_user_role 224 行 / wb_auth_role_page 147+1 行。

INSERT INTO wb_auth_role (role_name, role_desc, active, menu_leaves)
VALUES ('系统管理', '权限管理页持权角色(单583·新侧新增·无旧叶对应)', '1', 0)
ON CONFLICT (role_name) DO NOTHING;

INSERT INTO wb_auth_user_role (account, role_name)
VALUES ('adminzh', '系统管理')
ON CONFLICT (account, role_name) DO NOTHING;

INSERT INTO wb_auth_role_page (role_name, page_key)
VALUES ('系统管理', 'authadmin')
ON CONFLICT (role_name, page_key) DO NOTHING;

-- 页键域 27→28(单583 增 authadmin): 重发 COMMENT(幂等)对齐 wb_auth_role_page.page_key 值域
COMMENT ON COLUMN wb_auth_role_page.page_key IS '页键: unitagr/audit/unitfile/hire/imports/emplq/change/report/social/hz/insure/jishu/yue/yy/tax/special/salary/fees/tddy/calc/money/finq/tdla/approval/query/matters/funds(27 域·单575)+authadmin(单583 权限管理页·28 域·index.html MENU+legacy 树 target)';
