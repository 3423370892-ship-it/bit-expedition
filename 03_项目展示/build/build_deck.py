# -*- coding: utf-8 -*-
"""把 13 张 1280x720 画面 (assets/) 注入 guizang 杂志风模板 build/index.html，
替换 SLIDES_HERE / SPEAKER_NOTES / title / theme。"""
import os, re, sys, json, html

HERE = os.path.dirname(os.path.abspath(__file__))
TPL = os.path.join(HERE, "index.html")
ASSETS = os.path.join(HERE, "assets")

if "--reapply" not in sys.argv:
    # 只有首次从官方模板派生的副本才允许注入（防止重复注入）；模板标记仍存在
    pass

sys.path.insert(0, HERE)
from notes import NOTES

META = [
    ("cover", "封面", "开场", "用一句话和四个数字交代这是一个什么作品：一款把计算机科学基础课做成像素冒险游戏的交互学习作品。",
     ["不需要念页面上的工程名，直接说作品名和一句话定位。", "像打开一款游戏那样介绍：一个 HTML 文件，双击就能玩。", "强调 27 个可操作实验、9 张地图，全部装在一个文件里。"],
     "看完是什么之后，观众会想知道这个作品是怎么走到今天这一步的。", "约 40 秒"),
    ("what", "它是什么", "定位", "说清它不是什么（答题 App、网页课件），以及它是什么（走进电脑内部的世界）。",
     ["先用三个「不是」排掉常见误解。", "再讲「课件里的概念」和「你走过、碰过、亲手跑过」的差别。", "最后落到一句话概括：把计算机内部做成一个可以去的地方。"],
     "知道它是什么之后，看一眼它是怎么一步步长出来的。", "约 1 分钟"),
    ("timeline", "六轮迭代", "历程", "用时间线说明六轮迭代每一轮都在回答一个具体的学习问题，而不是在堆功能。",
     ["第一版：8 关的「数据结构冒险岛」。", "第二、兜轮：把补码、浮点、逻辑门等难点单独做成原理实验，并加上王城、守关人、委托、装备。", "第四轮按九门主题排布 27 个实验；第五轮整体打磨与移动端适配；第六轮用主板把九块设备连成一张图。", "每一轮都是回答一个具体的学习问题。"],
     "先看玩家进入的世界：一个世界，九片大陆。", "约 1.2 分钟"),
    ("world", "九片大陆", "世界", "介绍第一层体验：九片主题大陆与各自的主题分布，地图是可以自由探索的场景。",
     ["每片大陆对应一组计算机主题：数据存储、计算机架构、操作系统、计算理论……", "地图约 3.8 倍放大，有围墙、海岸、外景视野，角色可以自由走。", "跨过地图边界，场景、色调、可交互的装置都会跟着变。"],
     "看完了地图，看地图上装着什么内容。", "约 1 分钟"),
    ("content", "知识地图", "内容", "说明 27 个实验如何覆盖九门主题，以及每个实验和课件 PDF 页码的对应关系。",
     ["九门主题：数据存储、计算机架构、操作系统、算法、程序设计语言、数据结构、文件结构、人工智能、计算理论。", "每个实验对应课件 PDF 的页码，做完还能回到课件对照。", "同一知识点不同侧面拆成独立关卡，比如链表要分清插入、删除、引用与副本。"],
     "内容讲完，再讲让学习变成玩法的机制。", "约 1 分钟"),
    ("mechanics", "玩法机制", "玩法", "讲清探索、NPC、委托、装备、终极魔王和围巾支线如何服务于学习主线。",
     ["地图自由寻路、27 位守关人 NPC、三个协会委托、装备与金币。", "终极魔王 107 血，答错一题 Boss 回血并重新出题。", "围巾与染色围巾支线是可收集的玩乐奖励。"],
     "机制之后，看看一个实验现场是什么样子。", "约 1 分钟"),
    ("labs", "实验现场", "实验", "展示实验场景的左右分区与亲手操作的方式，举两个具体例子。",
     ["左边是能动手操作的装置，右边是课件原文、操作记录和真实应用。", "「两路归并」要把两盘磁带中较小的带头记录拖到输出带。", "「指针编辑器」要拖着指针线把 B 接住，再让 A 指向 B。", "做对装置会亮、进度条会走；做错给提示而不是直接扣分。"],
     "单独的实验讲完，再讲把第九组实验连成一条数据流的主板。", "约 1 分钟"),
    ("dataflow", "数据流", "主板", "说明 9.1–9.27 被金色总线串成主板，同一条数据在键盘、内存、CPU、系统、硬盘、调试器之间流动。",
     ["键盘录入两个数写入内存。", "CPU 取指译码执行加法，结果写回内存。", "操作系统实验读到 45，再写入硬盘。", "最后在调试器里用图灵机纸带研究这个结果。"],
     "内容讲完，看它是用什么技术做出来的。", "约 1 分钟"),
    ("tech", "技术方案", "工程", "用六行技术要点说明这是一个单文件离线网页游戏：渲染、操作、进度、关卡、组织方式和开发原则。",
     ["单文件离线：零依赖、零安装，浏览器打开即可，电脑和手机都能玩。", "Canvas 2D + requestAnimationFrame；键盘、鼠标、触屏共用输入栈。", "27 个实验各自是独立 experiment 场景，各自有状态机、校验和操作演示。", "21 个 .v6 源码分段拼成一个 HTML，另有「重建最新版.py」一键重打包。", "开发原则：游戏性要有，但不要喧宾夺主。"],
     "讲完架构，讲讲打磨过程中查出来的问题。", "约 1.3 分钟"),
    ("fixes", "测试与修复", "验证", "用四个具体 bug 的发现与修复说明这个版本经过了逐步验证。",
     ["这四个问题来自组装完最终版后的静态检查与逐关测试。", "课件原文不显示：旧笔记渲染函数被覆盖成最小版本。", "点「协会」打开围巾：围巾织机函数与协会面板同名。", "「地图」按钮被牵走：按钮行里两个元素同 id。", "锁定判定用错编号：主线阶段号与地区编号直接比大小。"],
     "修完之后，回到最开始那句话做一个总结。", "约 1 分钟"),
    ("takeaway", "一句话总结", "收束", "用金句收束：不是把课件做成题目，而是把计算机内部做成一个可以去的地方。",
     ["27 个亲手操作的实验，9 张各具风格的地图，1 个能直接打开的游戏文件，6 轮根据反馈的迭代。", "这趟远征的终点不是打败魔王，而是知道 CPU 如何取指、内存和硬盘如何分工、程序如何在系统里运行，并且亲手把它们连成一条流动的数据。", "这句话也是整个项目的设计原则：不做题库，做世界。"],
     "总结之后，进入最后的现场演示。", "约 1 分钟"),
    ("demo", "现场演示", "演示", "给出现场演示的路径与节奏：开地图、走到守关人、做完一个实验、再回到地图看装置亮起来。",
     ["现场打开一个 HTML 文件，从大地图开始。", "选一个慢节奏关卡，比如「链表」或「队列」，让观众说下一步该点哪里。", "进度自动保存，随时关掉再打开接着玩。", "观众的体验和讲稿不一样：观众能看懂，才算真的做对了。"],
     "演示完是最后一步：接下来打算怎么让这个项目继续长大。", "约 1.7 分钟"),
    ("next", "下一步", "展望", "说清接下来最重要的两件事：内容继续长大，让学习痕被看见。",
     ["当前是一个能完整通关的版本。", "内容继续长大：更多课程模块、难度分级、教师自制关卡、更多游戏乐趣。", "让学习痕被看见：学习记录面板、导出成绩单、对接课堂。", "给学弟学妹的一句话：最好的作品不是一开始就完美，而是每次都朝「让下一个学习者更愿意学」多走一步。"],
     "结束语，谢谢大家。", "约 1 分钟"),
]

assert len(META) == len(NOTES) == 13

def notes_js():
    out = []
    for i, (sid, title, section, purpose, talk, transition, minutes) in enumerate(META):
        obj = {
            "id": sid, "title": title, "section": f"{'开场' if i == 0 else '主体'} · {section}",
            "minutes": float(minutes.replace("约", "").replace(" 分钟", "").replace(" 秒", "")) / 60.0 if "秒" in minutes else float(minutes.replace("约", "").replace(" 分钟", "").strip()),
            "purpose": purpose, "talk": talk, "transition": transition,
            "cue": NOTES[i],
        }
        out.append(json.dumps(obj, ensure_ascii=False))
    return "const SPEAKER_NOTES = [\n  " + ",\n  ".join(out) + "\n];\nwindow.__SPEAKER_NOTES__ = SPEAKER_NOTES;"

def slides_html():
    parts = []
    for i, (sid, title, *_) in enumerate(META):
        n = i + 1
        parts.append(f'''<section class="slide hero dark" data-slide-id="{sid}" data-layout="image" data-animate="hero">
  <div class="slide-bg" style="position:absolute;inset:0;width:100vw;height:100vh;background:#0b1030 url('assets/s{i}.png') center/100% 100% no-repeat"></div>
</section>''')
    return "\n\n".join(parts)

def sid_file(sid):
    m = {"cover":"cover","what":"one","timeline":"tline","world":"world","content":"content","mechanics":"mechanics","labs":"demo","dataflow":"board","tech":"tech","fixes":"fixes","takeaway":"end","demo":"try","next":"next"}
    return m[sid]

def main():
    s = open(TPL, encoding="utf-8").read()
    title = "比特远征 · 计算机科学冒险岛 · 项目介绍与开发过程"
    s = re.sub(r"<title>.*?</title>", f"<title>{title}</title>", s, count=1)
    # 主题色换成更配深色像素游戏的「墨」
    if '<!-- SLIDES_HERE -->' not in s:
        print("already injected; nothing to do"); return
    slides = slides_html()
    s = s.replace("<!-- SLIDES_HERE -->", slides)
    s = re.sub(r"const SPEAKER_NOTES = \[\n.*?\n\];\nwindow\.__SPEAKER_NOTES__ = SPEAKER_NOTES;",
               lambda _: notes_js(), s, count=1, flags=re.S)
    open(TPL, "w", encoding="utf-8").write(s)
    print("injected:", len(s), "bytes;", len(META), "slides")

if __name__ == "__main__":
    main()
