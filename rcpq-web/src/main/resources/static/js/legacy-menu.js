/* 仿旧模式菜单数据(单391·单393 组序 v2): 旧系统左侧树 150 叶逐项深链映射——机读标准答案 verbatim 转制。
   产源=rainbowpq work/ddcp388_dir/legacy_menu_map_391_v2.json(指导方 f9 产出·自检账+单409 SUB_OVR
   +单433 REVIVE_OVR(子波1 五+子波2 四+子波3 二=十一叶复活·生成器侧持久源)+单413 AZAA_OVR
   生成器侧持久 override: 可点 133=tab 73+page 60·置灰 17=disabled 14+dead 2+hidden 1
   ·置灰 28→17 账=单433 十一叶复活递减(子波1五+子波2四+子波3二);
   组序=gseq asc·ORDERID 并列物理行序破列(人才派遣首组=单位协议管理·综合子组=系统参数→在线问题);
   人读版=rainbowpq docs/新旧菜单对照表-2026-12-14.md)。本文件由 scripts/ddcp_menu/gen391.py
   生成, 勿手改; 渲染/切换逻辑在 index.html(挂载点级·逐行申报), 本文件仅数据+纯函数。 */
(() => {
  const LEAVES =   [
    {
      "root": "人才派遣管理",
      "group": "单位协议管理",
      "seq": "1",
      "title": "新签单位协议申请",
      "code": "tdaa",
      "ledger": "I081·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "unitagr",
        "sub": "tdaa"
      },
      "gseq": 1
    },
    {
      "root": "人才派遣管理",
      "group": "单位协议管理",
      "seq": "2",
      "title": "协议续签终/中止申请",
      "code": "tdab",
      "ledger": "I082·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "unitagr",
        "sub": "tdab"
      },
      "gseq": 1
    },
    {
      "root": "人才派遣管理",
      "group": "单位协议管理",
      "seq": "3",
      "title": "协议信息变更申请",
      "code": "tdac",
      "ledger": "I083·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "unitagr",
        "sub": "tdac"
      },
      "gseq": 1
    },
    {
      "root": "人才派遣管理",
      "group": "单位协议管理",
      "seq": "4",
      "title": "协议信息审核",
      "code": "tdad",
      "ledger": "I084·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "audit",
        "sub": "tdad"
      },
      "gseq": 1
    },
    {
      "root": "人才派遣管理",
      "group": "单位协议管理",
      "seq": "5",
      "title": "审核信息处理",
      "code": "tdae",
      "ledger": "I085·已接候验",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "audit",
        "sub": "tdae"
      },
      "gseq": 1
    },
    {
      "root": "人才派遣管理",
      "group": "单位基本信息管理",
      "seq": "1",
      "title": "单位基本信息维护",
      "code": "azaa",
      "ledger": "I065·已接",
      "remark": "已复活可点(单413·2026-12-16 用户直令·azaaOn=true)",
      "state": "hidden",
      "badge": "已复活可点",
      "target": {
        "tab": "unitfile",
        "sub": "azaa"
      },
      "gseq": 2
    },
    {
      "root": "人才派遣管理",
      "group": "单位基本信息管理",
      "seq": "2",
      "title": "单位基本信息变更",
      "code": "azab",
      "ledger": "I066·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "unitfile",
        "sub": "azab"
      },
      "gseq": 2
    },
    {
      "root": "人才派遣管理",
      "group": "单位基本信息管理",
      "seq": "5",
      "title": "单位信息查询",
      "code": "azad",
      "ledger": "I067·部分接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "unitfile",
        "sub": "azad"
      },
      "gseq": 2
    },
    {
      "root": "人才派遣管理",
      "group": "个人基本信息管理",
      "seq": "1",
      "title": "个人基本信息维护",
      "code": "azba",
      "ledger": "I068·部分接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "unitfile",
        "sub": "azba"
      },
      "gseq": 3
    },
    {
      "root": "人才派遣管理",
      "group": "个人基本信息管理",
      "seq": "2",
      "title": "个人基本信息合并",
      "code": "azbe",
      "ledger": "I069·未接",
      "remark": "",
      "state": "disabled",
      "badge": "未迁移",
      "target": null,
      "gseq": 3
    },
    {
      "root": "人才派遣管理",
      "group": "个人基本信息管理",
      "seq": "3",
      "title": "个人基本信息删除",
      "code": "azbd",
      "ledger": "I070·已接",
      "remark": "变更腿/删除腿内嵌 azba 页签",
      "state": "tab",
      "target": {
        "tab": "unitfile",
        "sub": "azba"
      },
      "gseq": 3
    },
    {
      "root": "人才派遣管理",
      "group": "个人基本信息管理",
      "seq": "4",
      "title": "个人基本信息变更",
      "code": "azbb",
      "ledger": "I071·部分接",
      "remark": "变更腿/删除腿内嵌 azba 页签",
      "state": "tab",
      "target": {
        "tab": "unitfile",
        "sub": "azba"
      },
      "gseq": 3
    },
    {
      "root": "人才派遣管理",
      "group": "个人基本信息管理",
      "seq": "5",
      "title": "个人信息查询",
      "code": "azbc",
      "ledger": "I072·未接",
      "remark": "",
      "state": "tab",
      "badge": "",
      "target": {
        "tab": "unitfile",
        "sub": "azbc"
      },
      "gseq": 3
    },
    {
      "root": "人才派遣管理",
      "group": "员工管理",
      "seq": "1",
      "title": "新增员工信息申请",
      "code": "tdba",
      "ledger": "I003·未接",
      "remark": "工作台聚合面·台账未接候甄别",
      "state": "page",
      "target": {
        "tab": "hire",
        "sub": null
      },
      "gseq": 4
    },
    {
      "root": "人才派遣管理",
      "group": "员工管理",
      "seq": "2",
      "title": "合同终止或解除申请",
      "code": "tdbb",
      "ledger": "I004·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "emplq",
        "sub": "bb"
      },
      "gseq": 4
    },
    {
      "root": "人才派遣管理",
      "group": "员工管理",
      "seq": "3",
      "title": "员工信息变更申请",
      "code": "tdbc",
      "ledger": "I005·部分接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "emplq",
        "sub": "bc"
      },
      "gseq": 4
    },
    {
      "root": "人才派遣管理",
      "group": "员工管理",
      "seq": "4",
      "title": "员工调转二级单位/部门申请（同一结算单元）",
      "code": "tdbe",
      "ledger": "I006·未接",
      "remark": "",
      "state": "disabled",
      "badge": "未迁移",
      "target": null,
      "gseq": 4
    },
    {
      "root": "人才派遣管理",
      "group": "员工管理",
      "seq": "5",
      "title": "员工信息审核",
      "code": "tdbd",
      "ledger": "I007·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "audit",
        "sub": "tdbd"
      },
      "gseq": 4
    },
    {
      "root": "人才派遣管理",
      "group": "员工管理",
      "seq": "6",
      "title": "审核信息处理",
      "code": "tdbf",
      "ledger": "I008·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "audit",
        "sub": null
      },
      "gseq": 4
    },
    {
      "root": "人才派遣管理",
      "group": "员工管理",
      "seq": "12",
      "title": "员工变更结算单元调转",
      "code": "tdbl",
      "ledger": "I009·已接候验",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "emplq",
        "sub": "bl"
      },
      "gseq": 4
    },
    {
      "root": "人才派遣管理",
      "group": "员工管理",
      "seq": "15",
      "title": "劳动合同终止员工查询",
      "code": "tdbo",
      "ledger": "I010·部分接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "emplq",
        "sub": "bo"
      },
      "gseq": 4
    },
    {
      "root": "人才派遣管理",
      "group": "员工管理",
      "seq": "16",
      "title": "合同导入&信息更新",
      "code": "tdbp",
      "ledger": "I011·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "hire",
        "sub": null
      },
      "gseq": 4
    },
    {
      "root": "人才派遣管理",
      "group": "员工管理",
      "seq": "17",
      "title": "撤销解除",
      "code": "tdbq",
      "ledger": "I012·判死",
      "remark": "",
      "state": "dead",
      "badge": "旧侧停用",
      "target": null,
      "gseq": 4
    },
    {
      "root": "人才派遣管理",
      "group": "员工管理",
      "seq": "18",
      "title": "跨年补收基数确认",
      "code": "tdbr",
      "ledger": "I013·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "insure",
        "sub": null
      },
      "gseq": 4
    },
    {
      "root": "人才派遣管理",
      "group": "员工管理",
      "seq": "20",
      "title": "应发工资花名册核对",
      "code": "tdbt",
      "ledger": "I014·部分接键级精化",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "emplq",
        "sub": "bt"
      },
      "gseq": 4
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "1",
      "title": "员工社保报增申请",
      "code": "tdca",
      "ledger": "I086·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "report",
        "sub": "a"
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "2",
      "title": "员工社保报减申请",
      "code": "tdcb",
      "ledger": "I087·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "report",
        "sub": "b"
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "3",
      "title": "社保异动报盘回盘",
      "code": "tdck",
      "ledger": "I088·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "hz",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "4",
      "title": "社保月转款情况",
      "code": "tdcaz",
      "ledger": "I089·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "yue",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "5",
      "title": "员工市医保报增申请",
      "code": "tdcad",
      "ledger": "I090·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "yy",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "6",
      "title": "员工市医保报减申请",
      "code": "tdcaf",
      "ledger": "I091·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "report",
        "sub": "af"
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "7",
      "title": "市医保异动报盘回盘",
      "code": "tdcay",
      "ledger": "I092·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "hz",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "8",
      "title": "市医保月转款情况",
      "code": "tdcba",
      "ledger": "I093·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "yue",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "9",
      "title": "员工省医保报增申请",
      "code": "tdcax",
      "ledger": "I094·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "report",
        "sub": "ax"
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "10",
      "title": "员工省医保报减申请",
      "code": "tdcbe",
      "ledger": "I095·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "report",
        "sub": "be"
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "11",
      "title": "省医保异动报盘回盘",
      "code": "tdcah",
      "ledger": "I096·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "hz",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "12",
      "title": "省医保月转款情况",
      "code": "tdcbb",
      "ledger": "I097·已接",
      "remark": "后端 PRC 直连·题名挂接",
      "state": "page",
      "target": {
        "tab": "yue",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "13",
      "title": "员工公积金报增申请",
      "code": "tdcae",
      "ledger": "I098·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "hz",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "14",
      "title": "员工公积金报减申请",
      "code": "tdcag",
      "ledger": "I099·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "report",
        "sub": "ag"
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "15",
      "title": "公积金异动报盘回盘",
      "code": "tdcaj",
      "ledger": "I100·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "hz",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "16",
      "title": "省公积金月转款情况",
      "code": "tdcbd",
      "ledger": "I101·已接",
      "remark": "后端 PRC 直连·题名挂接",
      "state": "page",
      "target": {
        "tab": "yue",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "17",
      "title": "市公积金月转款情况",
      "code": "tdcbc",
      "ledger": "I102·已接",
      "remark": "后端 PRC 直连·题名挂接",
      "state": "page",
      "target": {
        "tab": "yue",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "18",
      "title": "工资基数调整",
      "code": "tdcl",
      "ledger": "I103·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "jishu",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "19",
      "title": "工资基数确认(社保)",
      "code": "tdcq",
      "ledger": "I104·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "jishu",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "20",
      "title": "工资基数确认(医保)",
      "code": "tdcab",
      "ledger": "I105·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "jishu",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "21",
      "title": "工资基数确认(公积金)",
      "code": "tdcac",
      "ledger": "I106·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "jishu",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "22",
      "title": "市医保应缴花名册",
      "code": "tdcbj",
      "ledger": "I107·已接",
      "remark": "后端 PRC 直连·题名挂接",
      "state": "page",
      "target": {
        "tab": "yue",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "23",
      "title": "医保基数调整补差回盘",
      "code": "tdcbm",
      "ledger": "I108·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "hz",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "24",
      "title": "省工伤报增申请",
      "code": "tdcbn",
      "ledger": "I109·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "hz",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "25",
      "title": "省工伤报减申请",
      "code": "tdcbo",
      "ledger": "I110·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "report",
        "sub": "bo"
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "26",
      "title": "省工伤异动报盘回盘",
      "code": "tdcbp",
      "ledger": "I111·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "hz",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "27",
      "title": "省工伤月转款情况",
      "code": "tdcbq",
      "ledger": "I112·已接",
      "remark": "后端 PRC 直连·题名挂接",
      "state": "page",
      "target": {
        "tab": "yue",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "28",
      "title": "省工伤基数调整补差回盘",
      "code": "tdcbs",
      "ledger": "I113·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "hz",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "29",
      "title": "省工伤减免回盘",
      "code": "tdcbt",
      "ledger": "I114·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "hz",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "30",
      "title": "生育津贴回盘",
      "code": "tdcbf",
      "ledger": "I115·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "special",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "31",
      "title": "参保异议查询",
      "code": "tdcan",
      "ledger": "I116·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "report",
        "sub": "yy"
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "32",
      "title": "平均工资",
      "code": "tdcao",
      "ledger": "I117·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "report",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "33",
      "title": "医保参保地变更",
      "code": "tdcbg",
      "ledger": "I118·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "insure",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "34",
      "title": "意外险维护",
      "code": "tdcbh",
      "ledger": "I119·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "report",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "35",
      "title": "意外险导入",
      "code": "tdcbi",
      "ledger": "I120·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "special",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "36",
      "title": "员工合同报备",
      "code": "tdcaa",
      "ledger": "I121·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "report",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "37",
      "title": "特殊情况说明",
      "code": "tdcaw",
      "ledger": "I122·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "special",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "38",
      "title": "新个税回盘",
      "code": "tdcap",
      "ledger": "I123·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "tax",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "39",
      "title": "累计附加扣除回盘",
      "code": "tdcaq",
      "ledger": "I124·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "tax",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "40",
      "title": "税务人员增减",
      "code": "tdcar",
      "ledger": "I125·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "tax",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "41",
      "title": "税务薪金报盘",
      "code": "tdcas",
      "ledger": "I126·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "tax",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "42",
      "title": "税务一次性奖金报盘",
      "code": "tdcat",
      "ledger": "I127·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "tax",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "43",
      "title": "税务已申报人员回盘",
      "code": "tdcbk",
      "ledger": "I128·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "tax",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "44",
      "title": "实际纳税回盘",
      "code": "tdcbr",
      "ledger": "I129·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "tax",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "45",
      "title": "公积金基数上下限调整",
      "code": "tdcc",
      "ledger": "I130·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "jishu",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "46",
      "title": "公积金基数上下限调整审核",
      "code": "tdcd",
      "ledger": "I131·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "jishu",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "47",
      "title": "保险月垫付情况",
      "code": "tdce",
      "ledger": "I132·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "yue",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "48",
      "title": "参保异议处理反馈",
      "code": "tdcf",
      "ledger": "I133·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "yy",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "49",
      "title": "参保异议转入",
      "code": "tdcg",
      "ledger": "I134·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "yy",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "50",
      "title": "工资基数确认(工伤)",
      "code": "tdch",
      "ledger": "I135·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "jishu",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "51",
      "title": "税务实际税收导入",
      "code": "tdci",
      "ledger": "I136·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "tax",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "52",
      "title": "税收比对确认",
      "code": "tdcj",
      "ledger": "I137·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "tax",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "员工异动/补退费管理",
      "seq": "53",
      "title": "实际税收补退费查询",
      "code": "tdcm",
      "ledger": "I138·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "tax",
        "sub": null
      },
      "gseq": 5
    },
    {
      "root": "人才派遣管理",
      "group": "派遣费用管理",
      "seq": "1",
      "title": "工资细项模板维护",
      "code": "tddf",
      "ledger": "I023·部分接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "fees",
        "sub": "df"
      },
      "gseq": 6
    },
    {
      "root": "人才派遣管理",
      "group": "派遣费用管理",
      "seq": "2",
      "title": "工资项目细项设置",
      "code": "tdda",
      "ledger": "I024·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "fees",
        "sub": "da"
      },
      "gseq": 6
    },
    {
      "root": "人才派遣管理",
      "group": "派遣费用管理",
      "seq": "3",
      "title": "导出应发工资名册",
      "code": "tddb",
      "ledger": "I025·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "salary",
        "sub": "tddb"
      },
      "gseq": 6
    },
    {
      "root": "人才派遣管理",
      "group": "派遣费用管理",
      "seq": "4",
      "title": "导入工资信息维护",
      "code": "tddc",
      "ledger": "I026·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "fees",
        "sub": "dc"
      },
      "gseq": 6
    },
    {
      "root": "人才派遣管理",
      "group": "派遣费用管理",
      "seq": "5",
      "title": "导入工资信息审核",
      "code": "tddg",
      "ledger": "I027·已接：弹窗审核路=salary.js ③标签审核通过单键",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "salary",
        "sub": "tddg"
      },
      "gseq": 6
    },
    {
      "root": "人才派遣管理",
      "group": "派遣费用管理",
      "seq": "8",
      "title": "派遣单位月费用结算",
      "code": "tddd",
      "ledger": "I028·部分接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "salary",
        "sub": null
      },
      "gseq": 6
    },
    {
      "root": "人才派遣管理",
      "group": "派遣费用管理",
      "seq": "26",
      "title": "派遣费用预估",
      "code": "tddv",
      "ledger": "I029·未接",
      "remark": "",
      "state": "disabled",
      "badge": "未迁移",
      "target": null,
      "gseq": 6
    },
    {
      "root": "人才派遣管理",
      "group": "派遣费用管理",
      "seq": "28",
      "title": "经济补偿金录入/确认",
      "code": "tddx",
      "ledger": "I030·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "salary",
        "sub": "tddx"
      },
      "gseq": 6
    },
    {
      "root": "人才派遣管理",
      "group": "派遣费用管理",
      "seq": "29",
      "title": "经济补偿金清单/发放表",
      "code": "tddy",
      "ledger": "I031·未接",
      "remark": "319 批专页·已接候验",
      "state": "page",
      "target": {
        "tab": "tddy",
        "sub": null
      },
      "gseq": 6
    },
    {
      "root": "人才派遣管理",
      "group": "派遣费用管理",
      "seq": "32",
      "title": "工资账号维护",
      "code": "tddab",
      "ledger": "I032·部分接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "fees",
        "sub": "dab"
      },
      "gseq": 6
    },
    {
      "root": "人才派遣管理",
      "group": "派遣费用管理",
      "seq": "35",
      "title": "工资实发",
      "code": "tddae",
      "ledger": "I033·键位全清",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "salary",
        "sub": "tddae"
      },
      "gseq": 6
    },
    {
      "root": "人才派遣管理",
      "group": "派遣费用管理",
      "seq": "36",
      "title": "个人补退导入",
      "code": "tddaf",
      "ledger": "I034·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "special",
        "sub": null
      },
      "gseq": 6
    },
    {
      "root": "人才派遣管理",
      "group": "派遣费用管理",
      "seq": "37",
      "title": "险金计算器",
      "code": "tddag",
      "ledger": "I035·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "fees",
        "sub": "dag"
      },
      "gseq": 6
    },
    {
      "root": "人才派遣管理",
      "group": "资金管理",
      "seq": "1",
      "title": "到账（单位）",
      "code": "tdly",
      "ledger": "I139·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "money",
        "sub": null
      },
      "gseq": 7
    },
    {
      "root": "人才派遣管理",
      "group": "资金管理",
      "seq": "2",
      "title": "到账（个人）",
      "code": "tdls",
      "ledger": "I140·未接",
      "remark": "",
      "state": "tab",
      "badge": "",
      "target": {
        "tab": "funds",
        "sub": "tdls"
      },
      "gseq": 7
    },
    {
      "root": "人才派遣管理",
      "group": "资金管理",
      "seq": "3",
      "title": "单位欠费核销",
      "code": "tdlw",
      "ledger": "I141·未接",
      "remark": "",
      "state": "tab",
      "badge": "",
      "target": {
        "tab": "funds",
        "sub": "tdlw"
      },
      "gseq": 7
    },
    {
      "root": "人才派遣管理",
      "group": "资金管理",
      "seq": "4",
      "title": "发票申请（个人）",
      "code": "tdlx",
      "ledger": "I142·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "finq",
        "sub": "lx"
      },
      "gseq": 7
    },
    {
      "root": "人才派遣管理",
      "group": "资金管理",
      "seq": "5",
      "title": "发票申请（单位）",
      "code": "tdlu",
      "ledger": "I143·未接",
      "remark": "",
      "state": "disabled",
      "badge": "未迁移",
      "target": null,
      "gseq": 7
    },
    {
      "root": "人才派遣管理",
      "group": "资金管理",
      "seq": "6",
      "title": "发票管理",
      "code": "tdlv",
      "ledger": "I144·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "finq",
        "sub": "lv"
      },
      "gseq": 7
    },
    {
      "root": "人才派遣管理",
      "group": "资金管理",
      "seq": "7",
      "title": "垫付申请",
      "code": "tdlt",
      "ledger": "I145·未接",
      "remark": "",
      "state": "tab",
      "badge": "",
      "target": {
        "tab": "funds",
        "sub": "tdlt"
      },
      "gseq": 7
    },
    {
      "root": "人才派遣管理",
      "group": "资金管理",
      "seq": "8",
      "title": "垫付审核",
      "code": "tdlz",
      "ledger": "I146·未接",
      "remark": "",
      "state": "tab",
      "badge": "",
      "target": {
        "tab": "funds",
        "sub": "tdlz"
      },
      "gseq": 7
    },
    {
      "root": "人才派遣管理",
      "group": "资金管理",
      "seq": "9",
      "title": "工资发放",
      "code": "tdla",
      "ledger": "I147·未接",
      "remark": "专页在位·台账未接",
      "state": "page",
      "target": {
        "tab": "tdla",
        "sub": null
      },
      "gseq": 7
    },
    {
      "root": "人才派遣管理",
      "group": "资金管理",
      "seq": "10",
      "title": "发票导入",
      "code": "tdlb",
      "ledger": "I148·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "money",
        "sub": null
      },
      "gseq": 7
    },
    {
      "root": "人才派遣管理",
      "group": "资金管理",
      "seq": "11",
      "title": "工资可发确认",
      "code": "tdlc",
      "ledger": "I149·未接",
      "remark": "",
      "state": "tab",
      "badge": "",
      "target": {
        "tab": "funds",
        "sub": "tdlc"
      },
      "gseq": 7
    },
    {
      "root": "人才派遣管理",
      "group": "资金管理",
      "seq": "12",
      "title": "到账（个人转账确认）",
      "code": "tdld",
      "ledger": "I150·未接",
      "remark": "",
      "state": "tab",
      "badge": "",
      "target": {
        "tab": "funds",
        "sub": "tdld"
      },
      "gseq": 7
    },
    {
      "root": "人才派遣管理",
      "group": "参数管理",
      "seq": "1",
      "title": "所得税参数维护",
      "code": "tdga",
      "ledger": "I015·已接键级精化",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "approval",
        "sub": "tdga"
      },
      "gseq": 8
    },
    {
      "root": "人才派遣管理",
      "group": "参数管理",
      "seq": "2",
      "title": "社保参数维护",
      "code": "tdgb",
      "ledger": "I016·部分接键级精化",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "approval",
        "sub": "tdgb"
      },
      "gseq": 8
    },
    {
      "root": "人才派遣管理",
      "group": "参数管理",
      "seq": "3",
      "title": "社保报减异动期设置",
      "code": "tdgc",
      "ledger": "I017·部分接键级精化",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "approval",
        "sub": "tdgc"
      },
      "gseq": 8
    },
    {
      "root": "人才派遣管理",
      "group": "参数管理",
      "seq": "4",
      "title": "平均工资配置及缴费基数区间配置",
      "code": "tdgg",
      "ledger": "I018·部分接键级精化",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "approval",
        "sub": "tdgg"
      },
      "gseq": 8
    },
    {
      "root": "人才派遣管理",
      "group": "参数管理",
      "seq": "5",
      "title": "最低工资标准维护",
      "code": "tdgh",
      "ledger": "I019·已接键级精化",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "approval",
        "sub": "tdgh"
      },
      "gseq": 8
    },
    {
      "root": "人才派遣管理",
      "group": "参数管理",
      "seq": "6",
      "title": "超龄年龄及退休提醒时间设置",
      "code": "tdgi",
      "ledger": "I020·已接键级精化",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "approval",
        "sub": "tdgi"
      },
      "gseq": 8
    },
    {
      "root": "人才派遣管理",
      "group": "参数管理",
      "seq": "7",
      "title": "个人信息更新",
      "code": "tdgf",
      "ledger": "I021·已接键级精化",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "approval",
        "sub": "tdgf"
      },
      "gseq": 8
    },
    {
      "root": "人才派遣管理",
      "group": "参数管理",
      "seq": "10",
      "title": "险金户信息维护",
      "code": "tdgj",
      "ledger": "I022·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "approval",
        "sub": "tdgj"
      },
      "gseq": 8
    },
    {
      "root": "人才派遣管理",
      "group": "统计查询",
      "seq": "3",
      "title": "单位派遣协议查询",
      "code": "tdha",
      "ledger": "I036·未接",
      "remark": "",
      "state": "tab",
      "badge": "",
      "target": {
        "tab": "query",
        "sub": "tdha"
      },
      "gseq": 9
    },
    {
      "root": "人才派遣管理",
      "group": "统计查询",
      "seq": "4",
      "title": "结算单元查询",
      "code": "tdhq",
      "ledger": "I037·部分接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "query",
        "sub": "hq"
      },
      "gseq": 9
    },
    {
      "root": "人才派遣管理",
      "group": "统计查询",
      "seq": "5",
      "title": "员工信息查询",
      "code": "tdhm",
      "ledger": "I038·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "query",
        "sub": "hm"
      },
      "gseq": 9
    },
    {
      "root": "人才派遣管理",
      "group": "统计查询",
      "seq": "25",
      "title": "综合查询",
      "code": "tdhy",
      "ledger": "I039·已接",
      "remark": "查询形由 social 面继承",
      "state": "page",
      "target": {
        "tab": "social",
        "sub": null
      },
      "gseq": 9
    },
    {
      "root": "人才派遣管理",
      "group": "统计查询",
      "seq": "26",
      "title": "退休查询",
      "code": "tdhz",
      "ledger": "I040·未接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "query",
        "sub": "tdhz"
      },
      "gseq": 9
    },
    {
      "root": "人才派遣管理",
      "group": "统计查询",
      "seq": "27",
      "title": "月费用查询",
      "code": "tdhaa",
      "ledger": "I041·部分接键级精化",
      "remark": "双页签 tdhaa/tdhaa2·此为首页签",
      "state": "tab",
      "target": {
        "tab": "query",
        "sub": "tdhaa"
      },
      "gseq": 9
    },
    {
      "root": "人才派遣管理",
      "group": "统计查询",
      "seq": "28",
      "title": "到账信息查询",
      "code": "tdhbb",
      "ledger": "I042·未接",
      "remark": "",
      "state": "tab",
      "badge": "",
      "target": {
        "tab": "query",
        "sub": "tdhbb"
      },
      "gseq": 9
    },
    {
      "root": "人才派遣管理",
      "group": "统计查询",
      "seq": "29",
      "title": "费用垫付查询",
      "code": "tdhcc",
      "ledger": "I043·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "query",
        "sub": "hcc"
      },
      "gseq": 9
    },
    {
      "root": "人才派遣管理",
      "group": "统计查询",
      "seq": "30",
      "title": "发票信息查询",
      "code": "tdhdd",
      "ledger": "I044·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "query",
        "sub": "hdd"
      },
      "gseq": 9
    },
    {
      "root": "人才派遣管理",
      "group": "统计查询",
      "seq": "31",
      "title": "清欠信息查询",
      "code": "tdhee",
      "ledger": "I045·未接",
      "remark": "",
      "state": "tab",
      "badge": "",
      "target": {
        "tab": "query",
        "sub": "tdhee"
      },
      "gseq": 9
    },
    {
      "root": "人才派遣管理",
      "group": "统计查询",
      "seq": "32",
      "title": "提交审核信息查询",
      "code": "tdhff",
      "ledger": "I046·部分接键级精化",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "query",
        "sub": "hff"
      },
      "gseq": 9
    },
    {
      "root": "人才派遣管理",
      "group": "统计查询",
      "seq": "33",
      "title": "保险统计",
      "code": "tdhab",
      "ledger": "I047·判死",
      "remark": "",
      "state": "dead",
      "badge": "旧侧停用",
      "target": null,
      "gseq": 9
    },
    {
      "root": "人才派遣管理",
      "group": "统计查询",
      "seq": "34",
      "title": "经营情况统计表（按单位）",
      "code": "tdhac",
      "ledger": "I048·部分接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "query",
        "sub": null
      },
      "gseq": 9
    },
    {
      "root": "人才派遣管理",
      "group": "统计查询",
      "seq": "35",
      "title": "经营情况统计表（按业务员）",
      "code": "tdhad",
      "ledger": "I049·未接",
      "remark": "",
      "state": "disabled",
      "badge": "未迁移",
      "target": null,
      "gseq": 9
    },
    {
      "root": "人才派遣管理",
      "group": "统计查询",
      "seq": "36",
      "title": "公积金基数上下限调整查询",
      "code": "tdhb",
      "ledger": "I050·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "query",
        "sub": "hb"
      },
      "gseq": 9
    },
    {
      "root": "人才派遣管理",
      "group": "统计查询",
      "seq": "37",
      "title": "工资查询",
      "code": "tdhc",
      "ledger": "I051·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "query",
        "sub": "hc"
      },
      "gseq": 9
    },
    {
      "root": "人才派遣管理",
      "group": "事项管理",
      "seq": "3",
      "title": "退休申报",
      "code": "tdic",
      "ledger": "I052·未接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "matters",
        "sub": "tdic"
      },
      "gseq": 10
    },
    {
      "root": "人才派遣管理",
      "group": "事项管理",
      "seq": "12",
      "title": "工伤认定",
      "code": "tdil",
      "ledger": "I053·未接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "matters",
        "sub": "tdil"
      },
      "gseq": 10
    },
    {
      "root": "人才派遣管理",
      "group": "事项管理",
      "seq": "13",
      "title": "工伤等级鉴定",
      "code": "tdim",
      "ledger": "I054·未接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "matters",
        "sub": "tdim"
      },
      "gseq": 10
    },
    {
      "root": "人才派遣管理",
      "group": "事项管理",
      "seq": "15",
      "title": "工亡补助金",
      "code": "tdio",
      "ledger": "I055·未接",
      "remark": "",
      "state": "disabled",
      "badge": "未迁移",
      "target": null,
      "gseq": 10
    },
    {
      "root": "人才派遣管理",
      "group": "事项管理",
      "seq": "16",
      "title": "生育津贴拨付确认",
      "code": "tdip",
      "ledger": "I056·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "matters",
        "sub": "ip"
      },
      "gseq": 10
    },
    {
      "root": "人才派遣管理",
      "group": "事项管理",
      "seq": "17",
      "title": "工伤信息查询",
      "code": "tdiq",
      "ledger": "I057·未接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "matters",
        "sub": "tdiq"
      },
      "gseq": 10
    },
    {
      "root": "人才派遣管理",
      "group": "事项管理",
      "seq": "18",
      "title": "工亡信息查询",
      "code": "tdir",
      "ledger": "I058·未接",
      "remark": "",
      "state": "tab",
      "badge": "",
      "target": {
        "tab": "matters",
        "sub": "tdir"
      },
      "gseq": 10
    },
    {
      "root": "人才派遣管理",
      "group": "事项管理",
      "seq": "19",
      "title": "生育津贴查询",
      "code": "tdis",
      "ledger": "I059·未接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "matters",
        "sub": "tdis"
      },
      "gseq": 10
    },
    {
      "root": "人才派遣管理",
      "group": "事项管理",
      "seq": "20",
      "title": "退休申报审批",
      "code": "tdit",
      "ledger": "I060·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "insure",
        "sub": null
      },
      "gseq": 10
    },
    {
      "root": "人才派遣管理",
      "group": "事项管理",
      "seq": "21",
      "title": "退休待遇审批",
      "code": "tdiu",
      "ledger": "I061·未接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "matters",
        "sub": "tdiu"
      },
      "gseq": 10
    },
    {
      "root": "人才派遣管理",
      "group": "事项管理",
      "seq": "22",
      "title": "退休人员医保报减",
      "code": "tdiv",
      "ledger": "I062·已接",
      "remark": "",
      "state": "page",
      "target": {
        "tab": "insure",
        "sub": null
      },
      "gseq": 10
    },
    {
      "root": "人才派遣管理",
      "group": "事项管理",
      "seq": "23",
      "title": "省医保退休补缴",
      "code": "tdiw",
      "ledger": "I063·部分接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "matters",
        "sub": "iw"
      },
      "gseq": 10
    },
    {
      "root": "人才派遣管理",
      "group": "事项管理",
      "seq": "24",
      "title": "平均工资（按结算单元）",
      "code": "tdix",
      "ledger": "I064·已接",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "salary",
        "sub": "tdix"
      },
      "gseq": 10
    },
    {
      "root": "人才派遣管理",
      "group": "提醒事项",
      "seq": "1",
      "title": "提醒事项管理",
      "code": "tdna",
      "ledger": "I001·已接候验",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "matters",
        "sub": "na"
      },
      "gseq": 11
    },
    {
      "root": "人才派遣管理",
      "group": "提醒事项",
      "seq": "2",
      "title": "月结算情况",
      "code": "tdnb",
      "ledger": "I002·已接候验",
      "remark": "",
      "state": "tab",
      "target": {
        "tab": "matters",
        "sub": "nb"
      },
      "gseq": 11
    },
    {
      "root": "综合信息管理",
      "group": "系统参数信息管理",
      "seq": "3",
      "title": "行政区划维护",
      "code": "xaab",
      "ledger": "I078·未接",
      "remark": "",
      "state": "disabled",
      "badge": "未迁移",
      "target": null,
      "gseq": 1
    },
    {
      "root": "综合信息管理",
      "group": "系统参数信息管理",
      "seq": "4",
      "title": "综合参数信息维护",
      "code": "xaac",
      "ledger": "I079·未接",
      "remark": "",
      "state": "disabled",
      "badge": "未迁移",
      "target": null,
      "gseq": 1
    },
    {
      "root": "综合信息管理",
      "group": "系统参数信息管理",
      "seq": "5",
      "title": "代码信息维护",
      "code": "xaad",
      "ledger": "I080·未接",
      "remark": "",
      "state": "disabled",
      "badge": "未迁移",
      "target": null,
      "gseq": 1
    },
    {
      "root": "综合信息管理",
      "group": "在线问题管理平台",
      "seq": "1",
      "title": "问题登记",
      "code": "xaha",
      "ledger": "I073·未接",
      "remark": "",
      "state": "disabled",
      "badge": "未迁移",
      "target": null,
      "gseq": 2
    },
    {
      "root": "综合信息管理",
      "group": "在线问题管理平台",
      "seq": "2",
      "title": "信息中心审核",
      "code": "xahb",
      "ledger": "I074·未接",
      "remark": "",
      "state": "disabled",
      "badge": "未迁移",
      "target": null,
      "gseq": 2
    },
    {
      "root": "综合信息管理",
      "group": "在线问题管理平台",
      "seq": "3",
      "title": "开发确认",
      "code": "xahc",
      "ledger": "I075·未接",
      "remark": "",
      "state": "disabled",
      "badge": "未迁移",
      "target": null,
      "gseq": 2
    },
    {
      "root": "综合信息管理",
      "group": "在线问题管理平台",
      "seq": "5",
      "title": "问题确认",
      "code": "xahd",
      "ledger": "I076·未接",
      "remark": "",
      "state": "disabled",
      "badge": "未迁移",
      "target": null,
      "gseq": 2
    },
    {
      "root": "综合信息管理",
      "group": "在线问题管理平台",
      "seq": "6",
      "title": "综合查询",
      "code": "xahe",
      "ledger": "I077·未接",
      "remark": "",
      "state": "disabled",
      "badge": "未迁移",
      "target": null,
      "gseq": 2
    }
  ];

  /* 旧树形: 双根呈现序=map 根序, 组序=叶首次出现序(v2 叶序已按组序键 gseq 排妥) */
  function tree() {
    const roots = [];
    const ri = new Map(), gi = new Map();
    for (const lf of LEAVES) {
      if (!ri.has(lf.root)) { ri.set(lf.root, roots.length); roots.push({ root: lf.root, groups: [] }); }
      const r = roots[ri.get(lf.root)];
      const gk = lf.root + "|" + lf.group;
      if (!gi.has(gk)) { gi.set(gk, r.groups.length); r.groups.push({ group: lf.group, leaves: [] }); }
      r.groups[gi.get(gk)].leaves.push(lf);
    }
    return roots;
  }

  /* azaa 联动: unitfile.js 挂 WB.azaaState=st.az(reactive 引用·1 行镜像), 简洁模式
     页签复活(azaaOn=true)时仿旧菜单「单位维护」叶同步可点(模板经 computed 追踪)。 */
  function azaaOn() { return WB.azaaState ? !!WB.azaaState.azaaOn : false; }

  /* 置灰说明文案(map badge/remark 的人读面) */
  function tip(lf) {
    if (lf.state === "disabled") return "该功能尚未迁移到新系统";
    if (lf.state === "dead") return "旧系统已停用功能";
    if (lf.state === "hidden") return WB.azaaState && WB.azaaState.azaaOn ? "已复活可点(单413·2026-12-16)" : "维护页签已隐藏(简洁模式复活 azaaOn 后此处同步可点)";
    return "";
  }

  WB.legacyMenu = { LEAVES, tree, azaaOn, tip };
})();
