# -*- coding: utf-8 -*-
"""
非遗数承 · 英歌舞内旋槌 AI 教学 Demo
=================================================================
五步教学法：诊学 → 授法 → 拆解 → 陪练 → 验成

2026-10-05 视觉重构版
  · 顶部步骤进度条，学习位置一目了然
  · 图文分区：视频 / 示意图与要点文字左右配比，不再文字压画面
  · 要点卡、口诀卡、传承人引述、时间轴等组件，提升信息密度与层次
  · 全站沿用「非遗红」#c8102e，暖米底 + 白色纸面
-----------------------------------------------------------------
注意：本文件只负责页面呈现与交互流程，AI 对话由侧边栏 Dify 嵌入提供。
"""

import os
import streamlit as st

# ==============================
# 素材配置（本地图片 + 团队托管的教学视频）
# 视频与 AI 助教均为团队自己制作、公开分享的链接：
# 默认值写在这里，页面开箱即用；如需换链接，设置同名环境变量即可覆盖。
# ==============================
TEACH_VIDEO_URL = os.environ.get(
    "TEACH_VIDEO_URL", "https://raw.githubusercontent.com/zx327/-/main/vidio1.mp4"
).strip()
STEP_IMAGES = [
    "assets/step1.png",
    "assets/step2.png",
    "assets/step3.png",
    "assets/step4.png",
]
STANDARD_IMG = "assets/standard.png"

# Dify 对话链接（侧边栏 iframe 嵌入）：团队自建的 AI 助教，公开分享链接
DIFY_AI_URL = os.environ.get(
    "DIFY_AI_URL", "https://udify.app/chat/eCOlOS9PT3LZQiXP"
).strip()

# 五步链路
STEPS = ["诊学", "授法", "拆解", "陪练", "验成"]
STEP_BRIEF = {
    "诊学": "了解基础，定制路径",
    "授法": "大师示范，建立标准",
    "拆解": "四步分解，逐步掌握",
    "陪练": "上传对比，动作自检",
    "验成": "完成学习，解锁技能",
}
STEP_GOAL = {
    "诊学": "先判断你有没有基础，系统据此给出零基础 / 有基础两条不同路径。",
    "授法": "看大师示范建立「标准是什么」的第一印象，记住三个观察要点。",
    "拆解": "把一个连贯动作拆成四个可练习的片段，逐个突破。",
    "陪练": "拍照对照标准图，按四个要点逐项自查，把感觉变成判断。",
    "验成": "走完全流程，确认动作达标，解锁内旋槌技能。",
}


# ==============================
# 全局样式
# ==============================
def set_custom_style():
    st.markdown("""
    <style>
        /* ============================================================
           非遗数承 · 全局样式（2026-10-05 视觉重构版）
           主色「非遗红」#c8102e；暖米底 + 居中白色纸面。
           仅覆盖样式，不改动页面结构 / 交互逻辑。
           ============================================================ */
        :root{
            --fy-red:#c8102e; --fy-red-dark:#a00c24; --fy-red-soft:#fdecef;
            --fy-ink:#2b2320; --fy-ink2:#6b615c; --fy-line:#efe6dc;
            --fy-bg:#fdf8f2;
        }

        /* ── 背景 + 主内容纸面 ── */
        .stApp, [data-testid="stAppViewContainer"]{ background: var(--fy-bg); }
        .block-container{
            background:#fff; border:1px solid var(--fy-line); border-radius:18px;
            box-shadow:0 1px 2px rgba(43,35,32,.04), 0 14px 40px rgba(43,35,32,.07);
            padding:2.2rem 2.4rem 2.6rem; margin:1.2rem auto; max-width:1040px;
        }

        /* ── 标题层级 ── */
        h1, h2, h3, h4{ color:var(--fy-red); font-family:"Microsoft YaHei", sans-serif; letter-spacing:.2px; }
        h1{ font-size:1.85rem; font-weight:800; position:relative; padding-left:15px; margin-bottom:.5rem; }
        h1::before{ content:""; position:absolute; left:0; top:.16em;
                    width:6px; height:1em; border-radius:3px; background:var(--fy-red); }
        h2{ font-size:1.15rem; margin-top:1rem; }
        h3{ font-size:1.02rem; }

        /* ── 顶部项目标识 ── */
        .fy-top{ display:flex; align-items:center; justify-content:space-between;
                 gap:12px; flex-wrap:wrap; margin-bottom:6px; }
        .fy-kicker{ font-size:12.5px; font-weight:700; color:var(--fy-red);
                    background:var(--fy-red-soft); border:1px solid #f7d4da;
                    padding:5px 11px; border-radius:999px; letter-spacing:.4px; }
        .fy-meta{ font-size:12.5px; color:var(--fy-ink2); }

        /* ── 步骤进度条 ── */
        .fy-stepper{ display:flex; align-items:center; margin:10px 0 20px; }
        .fy-step{ display:flex; align-items:center; gap:8px; flex:0 0 auto; }
        .fy-dot{ width:26px; height:26px; border-radius:50%; display:flex;
                 align-items:center; justify-content:center; font-size:13px; font-weight:700;
                 border:2px solid var(--fy-line); background:#fff; color:#b6a89c; flex:0 0 auto; }
        .fy-lb{ font-size:14px; font-weight:600; color:#b6a89c; white-space:nowrap; }
        .fy-step.done .fy-dot{ background:var(--fy-red); border-color:var(--fy-red); color:#fff; }
        .fy-step.done .fy-lb{ color:var(--fy-ink); }
        .fy-step.cur .fy-dot{ border-color:var(--fy-red); color:var(--fy-red);
                              box-shadow:0 0 0 4px var(--fy-red-soft); }
        .fy-step.cur .fy-lb{ color:var(--fy-red); font-weight:700; }
        .fy-conn{ flex:1; height:2px; background:var(--fy-line); margin:0 10px; min-width:14px; }
        .fy-conn.done{ background:#eab6c0; }

        /* ── 区块标题 ── */
        .fy-sec{ margin:22px 0 12px; padding-bottom:8px; border-bottom:1px solid var(--fy-line); }
        .fy-sec .t{ font-size:16px; font-weight:700; color:var(--fy-ink); }
        .fy-sec .d{ font-size:13px; color:var(--fy-ink2); margin-top:3px; }

        /* ── 要点卡 ── */
        .fy-cards{ display:grid; gap:12px; margin:12px 0 4px; }
        .fy-cards.c3{ grid-template-columns:repeat(3,1fr); }
        .fy-cards.c2{ grid-template-columns:repeat(2,1fr); }
        .fy-card{ background:#fffdfa; border:1px solid var(--fy-line); border-radius:12px;
                  padding:14px 15px; transition:all .15s ease; }
        .fy-card:hover{ border-color:#e3d3c2; box-shadow:0 4px 14px rgba(43,35,32,.06); }
        .fy-card .no{ display:inline-flex; align-items:center; justify-content:center;
                      width:22px; height:22px; border-radius:7px; background:var(--fy-red);
                      color:#fff; font-size:12px; font-weight:700; margin-bottom:8px; }
        .fy-card .tt{ font-size:14.5px; font-weight:700; color:var(--fy-ink); margin-bottom:4px; }
        .fy-card .tx{ font-size:13px; line-height:1.65; color:var(--fy-ink2); }

        /* ── 口诀卡 ── */
        .fy-verse{ background:linear-gradient(180deg,#fff8f0 0%,#fff 100%);
                   border:1px solid #f0dcc4; border-left:4px solid var(--fy-red);
                   border-radius:12px; padding:18px 20px; text-align:center; margin:14px 0; }
        .fy-verse .v{ font-size:17px; font-weight:700; color:var(--fy-red);
                      line-height:1.9; letter-spacing:1px; }
        .fy-verse .k{ font-size:12px; color:var(--fy-ink2); margin-top:8px; letter-spacing:.5px; }

        /* ── 传承人引述 ── */
        .fy-quote{ display:flex; gap:12px; align-items:flex-start; background:#faf6f1;
                   border:1px solid var(--fy-line); border-radius:12px; padding:14px 16px; margin:14px 0; }
        .fy-quote .av{ flex:0 0 auto; width:34px; height:34px; border-radius:50%;
                       background:var(--fy-red); color:#fff; font-size:14px; font-weight:700;
                       display:flex; align-items:center; justify-content:center; }
        .fy-quote .bd{ font-size:14px; line-height:1.75; color:var(--fy-ink); }
        .fy-quote .by{ font-size:12.5px; color:var(--fy-ink2); margin-top:5px; }

        /* ── 数据条 ── */
        .fy-stats{ display:grid; grid-template-columns:repeat(4,1fr); gap:12px; margin:14px 0; }
        .fy-stat{ background:#fffdfa; border:1px solid var(--fy-line); border-radius:12px;
                  padding:14px 12px; text-align:center; }
        .fy-stat .n{ font-size:24px; font-weight:800; color:var(--fy-red); line-height:1.2; }
        .fy-stat .l{ font-size:12.5px; color:var(--fy-ink2); margin-top:4px; }

        /* ── 观察要点条 ── */
        .observe-bar{ background:#fff7e6; border:1px solid #f4e2b8; border-left:4px solid var(--fy-red);
                      padding:13px 16px; border-radius:10px; margin:10px 0 4px;
                      font-size:14px; line-height:1.7; color:var(--fy-ink); }

        /* ── 时间轴 ── */
        .fy-tl{ margin:14px 0 4px; }
        .fy-tl-item{ display:flex; gap:14px; padding-bottom:16px; position:relative; }
        .fy-tl-item:not(:last-child)::before{ content:""; position:absolute; left:14px; top:30px;
                      bottom:0; width:2px; background:var(--fy-line); }
        .fy-tl-dot{ flex:0 0 auto; width:30px; height:30px; border-radius:50%; background:var(--fy-red);
                    color:#fff; font-size:13px; font-weight:700; display:flex; align-items:center;
                    justify-content:center; z-index:1; }
        .fy-tl-body{ padding-top:3px; }
        .fy-tl-t{ font-size:14.5px; font-weight:700; color:var(--fy-ink); }
        .fy-tl-d{ font-size:13px; color:var(--fy-ink2); margin-top:3px; line-height:1.6; }

        /* ── 成就徽章 ── */
        .fy-medal{ text-align:center; padding:26px 20px 22px; margin:8px 0 4px;
                   background:radial-gradient(420px 180px at 50% 0%, #fff1f3 0%, #fff 70%);
                   border:1px solid var(--fy-line); border-radius:16px; }
        .fy-medal .ring{ width:78px; height:78px; border-radius:50%; margin:0 auto 14px;
                         background:var(--fy-red); color:#fff; font-size:34px; font-weight:700;
                         display:flex; align-items:center; justify-content:center;
                         box-shadow:0 6px 22px rgba(200,16,46,.28); }
        .fy-medal .h{ font-size:20px; font-weight:800; color:var(--fy-ink); }
        .fy-medal .p{ font-size:13.5px; color:var(--fy-ink2); margin-top:6px; }

        /* ── 底部状态条 ── */
        .fy-status{ display:flex; align-items:center; justify-content:space-between; gap:10px;
                    flex-wrap:wrap; margin-top:22px; padding-top:14px; border-top:1px solid var(--fy-line);
                    font-size:12.5px; color:var(--fy-ink2); }
        .fy-status .cur{ color:var(--fy-red); font-weight:700; }

        /* ── 按钮 ── */
        .stButton > button{
            border-radius:10px; font-weight:600; border:1px solid var(--fy-line);
            background:#fff; color:var(--fy-ink); transition:all .15s ease;
        }
        .stButton > button:hover{ border-color:#e3d7c8; background:#faf5ee; }
        .stButton > button:active{ transform:translateY(1px); }
        .stButton > button[kind="primary"]{
            background:var(--fy-red); border-color:var(--fy-red); color:#fff;
            box-shadow:0 2px 10px rgba(200,16,46,.25);
        }
        .stButton > button[kind="primary"]:hover{ background:var(--fy-red-dark); border-color:var(--fy-red-dark); }
        .stButton > button:focus-visible{ outline:none; box-shadow:0 0 0 3px rgba(200,16,46,.22); }

        /* ── 侧边栏（勿用 .stButton>button 覆写背景，会压掉 primary 红底） ── */
        [data-testid="stSidebar"]{ background:#fff7ef; border-right:1px solid var(--fy-line); }
        [data-testid="stSidebar"] h1{ font-size:1.2rem; padding-left:0; }
        [data-testid="stSidebar"] h1::before{ display:none; }

        /* ── 提示条 / 引用 / 上传 / 分隔 ── */
        [data-testid="stAlert"]{ border-radius:12px; border-left:4px solid var(--fy-red); background:#faf3ea; }
        blockquote{ background:#F3F4F6; padding:12px 16px; border-left:4px solid #9CA3AF;
                    border-radius:8px; margin:16px 0; color:var(--fy-ink2); }
        [data-testid="stChatMessage"]{ border-radius:12px; }
        [data-testid="stFileUploaderDropzone"]{ border:1.5px dashed #e0cdb8; background:#fffaf3; border-radius:12px; }
        [data-testid="stImage"] img{ border-radius:12px; border:1px solid var(--fy-line); }
        hr{ border-color:var(--fy-line); }

        /* ── 图片说明 ── */
        .fy-cap{ font-size:12.5px; color:var(--fy-ink2); text-align:center; margin-top:6px; }

        /* ── 小屏 ── */
        @media (max-width: 760px){
            .block-container{ padding:1.3rem 1.1rem 1.8rem; border-radius:14px; margin:.6rem auto; }
            h1{ font-size:1.45rem; }
            .fy-cards.c3{ grid-template-columns:1fr; }
            .fy-cards.c2{ grid-template-columns:1fr; }
            .fy-stats{ grid-template-columns:repeat(2,1fr); }
            .fy-lb{ font-size:12px; }
            .fy-conn{ margin:0 5px; }
            .fy-verse .v{ font-size:15px; }
        }
    </style>
    """, unsafe_allow_html=True)


# ==============================
# 通用组件
# ==============================
def _md(html):
    st.markdown(html, unsafe_allow_html=True)


def render_header(step):
    """顶部：项目标识 + 五步进度条 + 本步目标"""
    idx = STEPS.index(step) if step in STEPS else 0

    _md(
        '<div class="fy-top">'
        '<span class="fy-kicker">国家级非物质文化遗产 · 普宁英歌</span>'
        '<span class="fy-meta">英歌舞内旋槌 · AI 五步教学法</span>'
        '</div>'
    )

    parts = []
    for i, name in enumerate(STEPS):
        cls = "cur" if i == idx else ("done" if i < idx else "todo")
        mark = "✓" if i < idx else str(i + 1)
        parts.append(
            f'<div class="fy-step {cls}">'
            f'<span class="fy-dot">{mark}</span><span class="fy-lb">{name}</span></div>'
        )
        if i < len(STEPS) - 1:
            parts.append('<span class="fy-conn done"></span>' if i < idx
                         else '<span class="fy-conn"></span>')
    _md('<div class="fy-stepper">' + "".join(parts) + '</div>')

    _md(f'<div class="fy-sec"><div class="t">本环节目标</div>'
        f'<div class="d">{STEP_GOAL.get(step, "")}</div></div>')


def section(title, desc=""):
    _md(f'<div class="fy-sec"><div class="t">{title}</div>'
        f'{f"<div class=d>{desc}</div>" if desc else ""}</div>')


def point_cards(items, cols=3):
    """items: [(序号, 标题, 说明), ...]"""
    cells = "".join(
        f'<div class="fy-card"><div class="no">{n}</div>'
        f'<div class="tt">{t}</div><div class="tx">{x}</div></div>'
        for n, t, x in items
    )
    _md(f'<div class="fy-cards c{cols}">{cells}</div>')


def verse(text, note=""):
    _md(f'<div class="fy-verse"><div class="v">{text}</div>'
        f'{f"<div class=k>{note}</div>" if note else ""}</div>')


def quote(text, who, initial="传"):
    _md(f'<div class="fy-quote"><div class="av">{initial}</div>'
        f'<div><div class="bd">{text}</div><div class="by">—— {who}</div></div></div>')


def stats(items):
    cells = "".join(f'<div class="fy-stat"><div class="n">{n}</div><div class="l">{l}</div></div>'
                    for n, l in items)
    _md(f'<div class="fy-stats">{cells}</div>')


def observe(text):
    _md(f'<div class="observe-bar">{text}</div>')


def caption(text):
    _md(f'<div class="fy-cap">{text}</div>')


def show_status_bar(step):
    idx = STEPS.index(step) if step in STEPS else 0
    path = " → ".join(STEPS[:idx + 1])
    _md(f'<div class="fy-status"><span>当前环节：<span class="cur">{step}</span>'
        f'（第 {idx + 1} / {len(STEPS)} 步）</span><span>学习路径：{path}</span></div>')


def nav_button(label, target, primary=True):
    if st.button(label, use_container_width=True, type="primary" if primary else "secondary"):
        go_to(target)
        st.rerun()


def go_to(page):
    st.query_params.step = page


# ==============================
# 页面1：诊学
# ==============================
def page_diagnosis():
    st.title("诊学 · 了解你的基础")
    render_header("诊学")

    if "dify_messages" not in st.session_state:
        st.session_state.dify_messages = []
    if not st.session_state.dify_messages:
        st.session_state.dify_messages.append(
            {"role": "assistant", "content": "欢迎来到英歌舞内旋槌教学，请告诉我你之前练过吗？"}
        )

    left, right = st.columns([1.55, 1])
    with left:
        section("AI 助教对话", "回答一个问题，系统据此定制你的学习路径")
        for msg in st.session_state.dify_messages:
            with st.chat_message(msg["role"]):
                st.write(msg["content"])

        if "dify_answered" not in st.session_state:
            st.markdown("**你之前练过英歌舞内旋槌吗？**")
            c1, c2 = st.columns(2)
            with c1:
                if st.button("没练过，从头学", use_container_width=True):
                    st.session_state.dify_answered = True
                    st.session_state.dify_messages.append({"role": "user", "content": "没练过，从头学"})
                    st.query_params.branch = "new"
                    go_to("授法")
                    st.rerun()
            with c2:
                if st.button("练过，直接对比", use_container_width=True):
                    st.session_state.dify_answered = True
                    st.session_state.dify_messages.append({"role": "user", "content": "练过，直接对比"})
                    st.query_params.branch = "experienced"
                    go_to("陪练")
                    st.rerun()
            st.caption("选择后系统会为你定制学习路径")
        else:
            user_input = st.chat_input("继续提问")
            if user_input:
                st.session_state.dify_messages.append({"role": "user", "content": user_input})
                with st.chat_message("user"):
                    st.write(user_input)
                st.session_state.dify_messages.append(
                    {"role": "assistant", "content": "感谢你的提问，你可以随时在侧边栏向 AI 助教详细咨询。"}
                )

    with right:
        section("五步学习链路", "全程约 12 分钟")
        for i, name in enumerate(STEPS):
            _md(f'<div class="fy-card"><div class="no">{i + 1}</div>'
                f'<div class="tt">{name}</div><div class="tx">{STEP_BRIEF[name]}</div></div>')
        stats([("5", "教学环节"), ("3", "观察要点"), ("4", "自检项目"), ("12", "预计分钟")])


# ==============================
# 页面2：授法
# ==============================
def page_teaching():
    st.title("授法 · 观看大师示范")
    render_header("授法")

    observe("<strong>观察要点</strong> —— "
            "握槌：掐而不紧、松而不滑 ｜ 发力：手腕为轴，手臂固定 ｜ 棒身：全程与地面平行")

    v_left, v_right = st.columns([1.6, 1])
    with v_left:
        section("大师示范", "先看一遍完整动作，建立标准印象")
        if TEACH_VIDEO_URL:
            try:
                st.video(TEACH_VIDEO_URL)
            except Exception:
                st.info("视频加载中，请稍后再试。")
        else:
            st.info("教学视频未配置：请设置环境变量 TEACH_VIDEO_URL（指向可公开访问的 mp4 地址）。")
        caption("英歌舞内旋槌 · 传承人示范")
    with v_right:
        section("三个观察要点", "看视频时重点盯这三处")
        point_cards([
            ("壹", "握槌", "掐而不紧、松而不滑；虎口卡住槌身中部，不握死。"),
            ("贰", "发力", "手腕为轴，手臂固定；只转手，不甩臂。"),
            ("叁", "棒身", "全程与地面平行，两端保持对齐不倾斜。"),
        ], cols=1)

    verse("握槌虚活不僵硬，手肘收紧槌水平；<br>发力只在手腕处，旋转还原姿态正。",
          "动作口诀 · 建议跟读两遍")

    quote("手腕是轴，手臂是架，只转手不甩臂，内旋才标准。",
          "传承人 陈来发", initial="陈")

    st.write("")
    nav_button("看完了，进入拆解学习", "拆解")


# ==============================
# 页面3：拆解
# ==============================
def page_decomposition():
    st.title("拆解 · 四步分解学习")
    render_header("拆解")

    section("四步分解", "连贯动作拆成四个片段，逐个练到位")
    steps = [
        {"title": "第1步 预备握槌", "img": STEP_IMAGES[0], "desc": "双脚与肩同宽，膝盖微屈，双手握槌中部",
         "key": "掐而不紧"},
        {"title": "第2步 内旋启动", "img": STEP_IMAGES[1], "desc": "手腕为轴发力，手臂固定，带动棒身旋转",
         "key": "手腕为轴"},
        {"title": "第3步 水平控槌", "img": STEP_IMAGES[2], "desc": "棒身转至水平，双手微抬，两端对齐",
         "key": "两端对齐"},
        {"title": "第4步 还原定型", "img": STEP_IMAGES[3], "desc": "手腕平稳复位，棒身回到胸前",
         "key": "平稳复位"},
    ]

    for row in range(2):
        cols = st.columns(2)
        for c in range(2):
            s = steps[row * 2 + c]
            with cols[c]:
                with st.container(border=True):
                    try:
                        st.image(s["img"], use_container_width=True)
                    except Exception:
                        st.warning(f"图片缺失: {s['img']}")
                    _md(f'<div class="fy-card" style="border:none;background:transparent;padding:10px 2px 2px;">'
                        f'<div class="tt">{s["title"]}</div>'
                        f'<div class="tx">{s["desc"]}</div>'
                        f'<div class="no" style="margin:8px 0 0;">{s["key"]}</div></div>')

    verse("一预备、二内旋、三水平、四还原；<br>慢做三遍找感觉，再加速连成一遍。",
          "练习节奏 · 先慢后快")

    quote("手腕是轴，手臂是架，只转手不甩臂，内旋才标准。",
          "传承人 陈来发", initial="陈")

    st.write("")
    nav_button("学会了，进入陪练对比", "陪练")


# ==============================
# 页面4：陪练
# ==============================
def page_practice():
    st.title("陪练 · 动作自检")
    render_header("陪练")

    observe("请做出 <strong>第3步「水平控槌」</strong> 动作，让同伴帮你拍一张正面照，"
            "上传后对照标准图逐项自查。")

    col_left, col_right = st.columns(2)
    with col_left:
        with st.container(border=True):
            section("标准动作", "")
            try:
                st.image(STANDARD_IMG, use_container_width=True)
            except Exception:
                st.warning("标准图缺失，请先放置 assets/standard.png")
            caption("观察：握槌位置 / 棒身水平 / 手肘内收")
    with col_right:
        with st.container(border=True):
            section("你的动作", "")
            uploaded = st.file_uploader("上传照片", type=["png", "jpg", "jpeg"],
                                        label_visibility="collapsed")
            if uploaded:
                st.image(uploaded, use_container_width=True)
                st.success("已上传，请对照左侧标准图和下方要点逐项自查")
            else:
                st.info("点击此处上传你的练习照片")

    section("自查要点", "对着照片确认以下三点")
    point_cards([
        ("壹", "握槌位置", "双手是否握住槌身中部？虎口是否卡牢？"),
        ("贰", "棒身水平", "棒身是否与地面平行？两端是否对齐？"),
        ("叁", "手肘内收", "双肘是否向内收紧？有无外撇？"),
    ], cols=3)

    if "self_check" not in st.session_state:
        st.session_state.self_check = {
            "手肘内收": False, "棒身水平": False, "手腕发力": False, "握槌稳固": False
        }

    section("自检清单", "四项全部确认后即可提交")
    items = list(st.session_state.self_check.keys())
    g = st.columns(2)
    for i, item in enumerate(items):
        with g[i % 2]:
            st.session_state.self_check[item] = st.checkbox(
                item, value=st.session_state.self_check[item]
            )

    done = sum(st.session_state.self_check.values())
    total = len(items)
    st.progress(done / total, text=f"已完成 {done} / {total} 项")
    all_checked = done == total

    st.write("")
    if st.button("提交自检结果，完成学习", use_container_width=True,
                 type="primary" if all_checked else "secondary"):
        if all_checked:
            go_to("验成")
        else:
            st.warning("请逐项确认后再提交，至少需要检查完所有项目。")


# ==============================
# 页面5：验成
# ==============================
def page_achievement():
    st.title("验成 · 学习成果")
    render_header("验成")

    passed = "self_check" in st.session_state and all(st.session_state.self_check.values())

    if passed:
        _md('<div class="fy-medal"><div class="ring">成</div>'
            '<div class="h">内旋槌技能已解锁</div>'
            '<div class="p">你已完成全部五个环节，并通过四项动作自检</div></div>')
        st.balloons()
    else:
        _md('<div class="fy-medal"><div class="ring" style="background:#b6a89c;">…</div>'
            '<div class="h">流程已完成</div>'
            '<div class="p">你已走完教学流程，但自检清单未全部完成，建议回到陪练再练一遍</div></div>')

    done_n = 5 if passed else 4
    stats([("5", "走过环节"), (f"{done_n}/4", "自检通过"), ("1", "掌握动作"), ("12", "学习分钟")])

    section("学习路径回顾", "每一步你都做了什么")
    tl = "".join(
        f'<div class="fy-tl-item"><div class="fy-tl-dot">{i + 1}</div>'
        f'<div class="fy-tl-body"><div class="fy-tl-t">{name}</div>'
        f'<div class="fy-tl-d">{STEP_BRIEF[name]}</div></div></div>'
        for i, name in enumerate(STEPS)
    )
    _md(f'<div class="fy-tl">{tl}</div>')

    if st.button("重新开始学习", use_container_width=True):
        st.query_params.clear()
        for key in ["self_check", "dify_messages", "dify_answered"]:
            if key in st.session_state:
                del st.session_state[key]
        go_to("诊学")
        st.rerun()


# ==============================
# 侧边栏：学习进度 + Dify 对话
# ==============================
def show_sidebar():
    current = st.query_params.get("step", "诊学")
    current_idx = STEPS.index(current) if current in STEPS else 0

    with st.sidebar:
        st.title("学习进度")
        for i, name in enumerate(STEPS):
            if i == current_idx:
                st.button(f"{name} · 当前", key=f"nav_{name}", type="primary",
                          use_container_width=True, disabled=True)
            elif i < current_idx:
                if st.button(f"{name} · 已完成", key=f"nav_{name}", use_container_width=True):
                    go_to(name)
                    st.rerun()
            else:
                st.button(f"{name} · 未解锁", key=f"nav_{name}", disabled=True,
                          use_container_width=True)

        st.markdown("---")
        st.subheader("AI 助教 · 随时问答")
        if DIFY_AI_URL:
            st.components.v1.iframe(DIFY_AI_URL, height=500, scrolling=True)
        else:
            st.info("AI 陪练未配置：请设置环境变量 DIFY_AI_URL（Dify 应用分享链接）。")


# ==============================
# 主入口
# ==============================
def main():
    st.set_page_config(page_title="非遗数承 · 英歌舞内旋槌教学", layout="wide")
    set_custom_style()
    show_sidebar()

    current = st.query_params.get("step", "诊学")
    if current == "诊学":
        page_diagnosis()
    elif current == "授法":
        page_teaching()
    elif current == "拆解":
        page_decomposition()
    elif current == "陪练":
        page_practice()
    elif current == "验成":
        page_achievement()
    else:
        go_to("诊学")
        st.rerun()

    show_status_bar(current)


if __name__ == "__main__":
    main()
