#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""bauth.py — 单585 改④: 电池舰队登录腿共享件(守卫开实例自动登录·凭据 env fail-fast 零落盘)。

背景: 电池舰队 42 套探针为 575 前时代无登录腿形——守卫开罐(.70 18080/缺省罐)系统性 401
假红(575 §139 停批口径)。585 改④ 给每套补登录腿: playwright 形=向 context 注登录 cookie;
urllib 形=装 cookie-jar opener; requests 形=返回已登录 Session 并重绑 requests.post。
登录经 POST /auth/login(单585 改① 后响应 Set-Cookie 即认证后新会话 ID·直接可用)。

凭据纪律: 口令只从 env RCPQ575_PW 读(fail-fast·缺失即 sys.exit(9) 全套显式报错),
不落任何文件/不入 argparse/不打印。

用法(探针内, 页面/context 创建处一行):
    import bauth; bauth.bpage(pg, BASE)          # playwright(page 或 context 均可)
    bauth.burllib(BASE)                          # urllib.request.install_opener 形
    requests.post = bauth.brequests(BASE).post   # requests 形(模块级重绑·调用形零变)

账号双轨(单585 改④ r1 电池 17 套假红实证后的定谳形):
  舰队基账号=zhanghsh(26/27 页组·仅 tddy 缺席=最接近匿名全集的在册账号); 电池脚本按套
  export BAUTH_ACCT 选轨(缺省 jiaq)。菜单/树全序类套+页键缺席套走 zhanghsh; 业务写腿/
  经办人域数据套走 jiaq(bc 网格=经办人域过滤实拍 jiaq 10 行/zhanghsh 0 行·bl units=领导
  过滤 jiaq 51/zhanghsh 0)。套内换装=bpage 换 cookie 形(见 ui397 K 段/ui388 emplq 段)。
"""
import http.cookiejar
import json
import os
import sys
import urllib.request

ACCOUNT = "jiaq"  # 缺省业务账号(业务写腿/经办人域数据面语义账号·经 579「经办人=登录账号」)


def _acct():
    """按套账号: env BAUTH_ACCT 优先(电池脚本逐套 export), 缺省 jiaq。"""
    return os.environ.get("BAUTH_ACCT") or ACCOUNT


def login_cookie(base, acct=None):
    """公开换装帮手: 指定账号登录并返回认证后 JSESSIONID(套内双会话换装用·ui397 K 段形)。"""
    return _login_cookie(base, acct or _acct())


def _password():
    pw = os.environ.get("RCPQ575_PW")
    if not pw:
        print("ENV-FAIL: RCPQ575_PW 未设——电池登录腿凭据 env fail-fast 零落盘恒行(单585 改④)")
        sys.exit(9)
    return pw


def _login_cookie(base, acct):
    """POST /auth/login → 返回认证后 JSESSIONID(改① 换发后的新 ID·响应 Set-Cookie 直取)。"""
    req = urllib.request.Request(
        base.rstrip("/") + "/auth/login",
        data=json.dumps({"username": acct, "password": _password()}).encode("utf-8"),
        headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=30) as r:
        if r.status != 200:
            print("LOGIN-FAIL: /auth/login HTTP %s (base=%s)" % (r.status, base))
            sys.exit(9)
        for line in (r.headers.get_all("Set-Cookie") or []):
            if line.startswith("JSESSIONID="):
                return line.split(";")[0].split("=", 1)[1]
    print("LOGIN-FAIL: 响应无 Set-Cookie JSESSIONID (base=%s)" % base)
    sys.exit(9)


def bpage(obj, base, acct=None):
    """playwright 形: obj=Page 或 BrowserContext——取所在 context 注登录 cookie。
    幂等: 同 context 只注一次(_bauth_done 标记)。多 context 探针每 context 各登录一次
    (单585 改① 后每次登录=新会话 ID·互不干扰)。"""
    ctx = getattr(obj, "context", obj)
    if getattr(ctx, "_bauth_done", False):
        return
    jid = _login_cookie(base, acct or _acct())
    ctx.add_cookies([{"name": "JSESSIONID", "value": jid, "url": base}])
    ctx._bauth_done = True


def burllib(base, acct=None):
    """urllib 形: 装 cookie-jar 默认 opener 并登录——后续模块级 urlopen 自动带会话
    (探针既有 urllib.request.urlopen 调用形零改动)。"""
    opener = urllib.request.build_opener(
        urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    req = urllib.request.Request(
        base.rstrip("/") + "/auth/login",
        data=json.dumps({"username": acct or _acct(), "password": _password()}).encode("utf-8"),
        headers={"Content-Type": "application/json"}, method="POST")
    with opener.open(req, timeout=30) as r:
        if r.status != 200:
            print("LOGIN-FAIL: /auth/login HTTP %s" % r.status)
            sys.exit(9)
    urllib.request.install_opener(opener)


def brequests(base, acct=None):
    """requests 形: 返回已登录 Session——调用方 `requests.post = bauth.brequests(BASE).post`
    模块级重绑后既有 requests.post(...) 调用形零变(Session.post 与模块函数签名兼容)。"""
    import requests
    s = requests.Session()
    r = s.post(base.rstrip("/") + "/auth/login",
               json={"username": acct or _acct(), "password": _password()}, timeout=30)
    if r.status_code != 200:
        print("LOGIN-FAIL: /auth/login HTTP %s" % r.status_code)
        sys.exit(9)
    return s
