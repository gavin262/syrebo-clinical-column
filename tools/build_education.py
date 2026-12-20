#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add product-principle and BCI education pages, then sync nav and indexes."""

from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))

from apply_site_shell import CSS  # noqa: E402

DRIVE = "https://drive.google.com/drive/folders/11l3PZSc1fulds_s_o5DuQo-GobHG2C5b"
LOCALES = ["fr", "es", "pt", "nl", "it", "ro", "tr", "hr", "ru", "lt", "id", "ko", "th", "hi"]

CLIPS = [
    ("01", "85.0", "从脑机接口原理到康复", "From BCI Principles to Rehabilitation",
     "介绍讲座要回答的四个问题，以及卒中后患者尝试张手、但动作可能很有限这一临床起点。",
     "Opens the lecture with four questions, and with the clinical starting point that a person may try to open the hand after stroke while the movement remains limited."),
    ("02", "116.4", "回顾脑机接口研究", "A Retrospective Look at BCI Research",
     "用公开报道和研究时间线介绍非侵入式脑机接口如何被讨论。片段中的个案和新闻画面只作背景，不写成产品结果。",
     "Uses public coverage and a research timeline to show how non-invasive BCI has been discussed. Case footage and news clips are background, not a product result."),
    ("03", "47.9", "脑机接口发展：从解码到临床转化", "BCI Development: From Decoding to Clinical Translation",
     "概述讲者团队从脑电解码走向临床转化的研究路径。幻灯片中的研究数字属于该团队的学术报告，不是产品宣称。",
     "Summarizes one research team's path from EEG decoding toward clinical translation. Figures on the slide are that team's academic report, not a product claim."),
    ("04", "116.4", "脑机接口在康复中的应用", "BCI Applications Across Rehabilitation",
     "说明基本闭环：采集尝试动作时的脑电，识别相关模式，再由外部设备辅助动作，并让患者看到和感到这次辅助。",
     "Explains the basic loop: record EEG during an attempted movement, detect a related pattern, assist with an external device, and let the person see and feel that assistance."),
    ("05", "47.8", "上肢脑机接口的临床流程", "Upper-Limb BCI in Clinical Practice",
     "给出五步流程：基线评估、上肢功能评估、脑电帽与手套准备、脑机接口辅助手部训练、以及训练后的康复练习。",
     "Gives a five-step workflow: baseline assessment, upper-limb assessment, EEG and glove setup, BCI-assisted hand training, and post-BCI practice."),
    ("06", "115.6", "准备（1）：佩戴脑电帽", "Setup (1): Fitting the EEG Cap",
     "展示准备并佩戴脑电帽。电极位置是否到位，会影响后续记录。",
     "Shows preparation and fitting of the EEG cap. Whether the electrodes sit in the intended positions affects later recording."),
    ("07", "118.5", "准备（2）：调整脑电帽并佩戴手套", "Setup (2): Cap Adjustment and Glove Fitting",
     "继续调整脑电帽，并在轻柔活动手指后佩戴康复手套。",
     "Continues cap adjustment, then fits the rehabilitation glove after gentle finger mobilization."),
    ("08", "96.8", "准备（3）：连接与信号检查", "Setup (3): Connection and Signal Check",
     "打开脑电设备、连接到训练电脑，并检查电极阻抗。讲座提到用盐水改善电极与头皮接触。",
     "Switches on the EEG unit, connects it to the training computer, and checks electrode impedance. The lecture notes saline used to improve electrode-scalp contact."),
    ("09", "48.8", "脑机接口辅助手部训练", "BCI-Assisted Hand Training",
     "电脑给出“尝试张开手”一类提示后，患者主动尝试并想象动作；系统识别到相关意图时，手套辅助张开。",
     "After a cue such as “try to open your hand,” the person attempts and imagines the movement. When the system detects related intention, the glove assists opening."),
    ("10", "83.4", "训练之后（1）：准备主动练习", "After the Session (1): Preparing Active Practice",
     "治疗师先做腕和手指的被动活动，再引导伸指，并开始取放物品。",
     "The therapist first moves the wrist and fingers passively, then guides finger extension and starts pick-up and placement."),
    ("11", "81.0", "训练之后（2）：抓握与松开", "After the Session (2): Grasping and Release",
     "用木块等不同形状的物品练习张开、抓住和松开。",
     "Uses wooden blocks and objects of different shapes to practice opening, grasping, and release."),
    ("12", "91.5", "完整训练流程（1）", "Complete Workflow (1)",
     "按顺序演示从准备、佩戴脑电帽和手套，到进入训练。画面含中文字幕。",
     "Walks through preparation and fitting of the EEG cap and glove toward the training session. The footage has burned-in Chinese captions."),
    ("13", "91.0", "完整训练流程（2）", "Complete Workflow (2)",
     "接续演示训练课次和课后步骤。画面含中文字幕。",
     "Continues the demonstration through the training session and the steps that follow. The footage has burned-in Chinese captions."),
    ("14", "114.0", "十日训练记录（1）：早期课次", "Ten-Day Record (1): Early Sessions",
     "记录一位患者十日课程的早期课次，以及休息、放松、张手等提示。这是个案观察，不是普遍结果。",
     "Records the early sessions of one patient's ten-day course, including cues to rest, relax, and open the hand. This is an individual observation, not a general result."),
    ("15", "112.6", "十日训练记录（2）：中期课次", "Ten-Day Record (2): Middle Sessions",
     "继续同一位患者的中期课次，观察其如何按提示尝试张手。仍是个案记录。",
     "Continues the middle sessions of the same patient and observes attempts to open the hand after the cues. It remains a case record."),
    ("16", "87.9", "十日训练记录（3）：第 8 至 10 天", "Ten-Day Record (3): Day 8 to Day 10",
     "展示后期课次和患者自己操作手套。旁白中的当次观察不写成疗效结论。",
     "Shows later sessions and the patient handling the glove. Spoken comments about one session are not rewritten as an efficacy conclusion."),
    ("17", "68.3", "课程安排与患者反馈", "Course Schedule and Patient Feedback",
     "介绍一种课程安排：十日训练、休息两周、再进行第二个十日课程。患者反馈属于个人感受。",
     "Describes one course pattern: ten days of sessions, a two-week break, then a second ten-day course. Patient comments are personal feedback."),
    ("18", "63.1", "课次之外：作业治疗与自我训练", "Beyond the Session: OT-Led and Self-Training",
     "展示脑机接口课次之外的作业治疗师带领训练和患者自我练习。",
     "Shows occupational-therapist-led practice and self-training outside the BCI session."),
    ("19", "92.2", "什么样的课次具有临床意义", "What Makes a Session Clinically Meaningful?",
     "把训练任务和日常抓握、持物对照，并概述评估、辅助训练、练习和巩固这一路径。",
     "Compares training tasks with everyday grasping and holding, and outlines a path of assessment, assisted training, practice, and consolidation."),
    ("20", "70.3", "从患者需要到研究问题", "From Patient Needs to Research Questions",
     "从患者的困难出发，说明如何提出研究问题、选择脑机接口的角色，以及什么结局对日常生活有意义。",
     "Starts from the patient's difficulty and asks how a research question, the role of BCI, and a meaningful daily outcome are chosen."),
    ("21", "34.1", "研究与临床照护的一条原则", "A Guiding Principle for Research and Care",
     "用很短的收束说明：研究要回到真实的人和真实的临床场景。",
     "A short close: research is meant to return to real people and real clinical settings."),
    ("22", "109.3", "非侵入式脑机接口的动手训练", "Hands-On Training in Non-Invasive BCI",
     "课程学员练习向电极加盐水、定位电极位置等操作，目的是巩固非侵入式脑机接口的操作知识。",
     "Course participants practice adding saline to electrodes and locating electrode positions, to reinforce hands-on knowledge of non-invasive BCI."),
]

HAND_TOPICS_ZH = [
    ("为什么手部康复往往需要更长时间", "手要同时完成力量、手指分开活动和日常使用。步行可以先作为一个目标，杯子、纽扣和餐具却要求在不稳定的姿势里抓、放和双手配合。"),
    ("意图驱动辅助训练", "患者先尝试动作。设备监测到与这次尝试相关的信号后，再给予辅助。它和完全由设备按程序带动的被动模式不是同一种安排。"),
    ("镜像训练模式", "镜像训练用健侧或镜中影像组织注意。机器人镜像则把健侧动作映射到患侧手套，让看到和做到尽量出现在同一次重复里。"),
    ("什么是主动康复", "主动康复要求患者自己发起或参与动作。治疗师或设备可以提供辅助，但训练目标仍是患者的主动尝试，而不是只被带动。"),
    ("运动再学习", "运动再学习把练习放回有目标的动作里，强调重复、反馈和在接近真实的任务中重新组织动作。"),
    ("精细运动训练", "精细运动关注手指分开、对捏和准确取放，而不只是握力变大。"),
    ("对指训练", "对指练习拇指与其他手指的对合，是许多捏取和持物动作的基础。"),
    ("功能性捏取训练", "捏取训练把对指和抓放放进具体物品，例如拿起小物件再放下，而不是只做空中开合。"),
    ("如何理解训练模式的选择", "被动、镜像、主动辅助和任务练习回答的是不同问题。选择哪一种，取决于评估、耐受和治疗师安排，本页不提供个体化处方。"),
    ("任务导向训练", "任务导向训练把练习写成接近日常的动作，例如取放、持物和使用餐具，用来连接训练室里的重复和回家后的使用。"),
]

HAND_TOPICS_EN = [
    ("Why hand rehabilitation often takes longer", "The hand needs force, fractionated finger movement, and actual use. Walking can be one target; a cup, a button, or a utensil asks for grasp, release, and two-handed work inside an unsteady posture."),
    ("Intention-driven assistance", "The person first tries to move. When the device detects a signal related to that attempt, it assists. That is a different arrangement from a fully passive program that moves the fingers on its own schedule."),
    ("Mirror-training modes", "Mirror training uses the less-affected side, or a reflected image, to organize attention. Robotic mirroring maps the less-affected hand onto the affected glove, so seeing and doing can share the same repetition."),
    ("What active rehabilitation means", "Active rehabilitation asks the person to start or join the movement. A therapist or a device may assist, but the training target remains the person's own attempt."),
    ("Motor relearning", "Motor relearning puts practice back into a goal-directed movement, with repetition, feedback, and reorganization inside a task that resembles real use."),
    ("Fine-motor training", "Fine-motor work looks at fractionated fingers, pinch, and accurate pick-and-place, not only at a larger grip number."),
    ("Finger-opposition practice", "Opposition practice brings the thumb to the other fingers. Many pinch and holding tasks rest on that pairing."),
    ("Functional pinch training", "Pinch training places opposition and grasp-release onto a real object, such as picking up a small item and putting it down, rather than opening and closing in the air alone."),
    ("How to read a choice of training mode", "Passive, mirror, active-assist, and task practice answer different questions. Which one is used depends on assessment, tolerance, and the therapist's plan. This page does not prescribe for an individual."),
    ("Task-oriented training", "Task-oriented training writes practice as everyday actions, such as pick-and-place, holding, and using utensils, to connect repetitions in the clinic with use after going home."),
]


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def nav(lang: str, poster: bool = False) -> str:
    if poster and lang == "zh":
        home = '<a href="../index.html">专栏首页</a>'
        days = "".join(f'<a href="day{n:02d}.html">{n:02d}</a>' for n in list(range(1, 10)) + [12])
        sups = "".join(f'<a href="sup{n:02d}.html">补{n:02d}</a>' for n in range(1, 9))
        extra = '<a href="../zh/principles.html">原理</a><a href="../zh/bci.html">脑机</a><a href="../zh/join.html">合作</a>'
        return f'<div class="nav">{home}{days}{sups}{extra}</div>'
    days = "".join(f'<a href="day{n:02d}.html">{n:02d}</a>' for n in range(1, 13))
    if lang == "zh":
        home = '<a href="../index.html">专栏首页</a>'
        sups = "".join(f'<a href="sup{n:02d}.html">补{n:02d}</a>' for n in range(1, 9))
        extra = '<a href="principles.html">原理</a><a href="bci.html">脑机</a><a href="join.html">合作</a>'
    else:
        home = '<a href="../index.html">Column home</a>'
        prefix = "../" if poster else ""
        if poster:
            home = '<a href="../index.html">Column home</a>'
            days = "".join(f'<a href="day{n:02d}.html">{n:02d}</a>' for n in range(1, 13))
            sups = "".join(f'<a href="sup{n:02d}.html">S{n:02d}</a>' for n in range(1, 9))
            extra = f'<a href="{prefix}principles.html">Principles</a><a href="{prefix}bci.html">BCI</a><a href="{prefix}join.html">Research</a>'
            return f'<div class="nav">{home}{days}{sups}{extra}</div>'
        sups = "".join(f'<a href="sup{n:02d}.html">S{n:02d}</a>' for n in range(1, 9))
        extra = '<a href="principles.html">Principles</a><a href="bci.html">BCI</a><a href="join.html">Research</a>'
    return f'<div class="nav">{home}{days}{sups}{extra}</div>'


def page_shell(lang: str, title: str, desc: str, issue: str, h1: str, body: str) -> str:
    zh = lang == "zh"
    html_lang = "zh-CN" if zh else "en"
    logo_alt = "司羿智能" if zh else "Syrebo"
    col = "Syrebo 临床研究专栏" if zh else "Syrebo Clinical Research Column"
    official = "官网" if zh else "syrebo.com"
    h1_class = "" if zh else ' class="en"'
    tip = (
        "温馨提示：本页只作一般康复科普与原理介绍，不构成医疗建议。具体训练方案请在医生或治疗师指导下制定。"
        if zh
        else "Note: this page is general rehabilitation education and a description of principles. It is not medical advice. Training plans belong with a physician or therapist."
    )
    foot = (
        "本文为康复科普，仅供原理参考，不构成医疗建议。"
        if zh
        else "This page is rehabilitation education for principles only. It is not medical advice."
    )
    return f"""<!DOCTYPE html>
<html lang="{html_lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<style>
{CSS}
</style>
</head>
<body>
<div class="header"><a class="brand" href="https://www.syrebo.com/" rel="noopener noreferrer"><img src="../assets/logo_official.png" alt="{logo_alt}"></a><div><div class="col">{col}</div><div class="sub">{esc(issue)}</div></div><a class="official" href="https://www.syrebo.com/" rel="noopener noreferrer">{official}</a></div>
{nav(lang)}
<div class="wrap">
<div class="issue">{esc(issue)}</div>
<h1{h1_class}>{esc(h1)}</h1>
{body}
<div class="tip">{tip}</div>
<div class="footer"><a href="https://www.syrebo.com/">syrebo.com</a> · {col}<br>{foot}</div>
</div>
</body>
</html>
"""


def principles_zh() -> str:
    topics = "\n".join(
        f"<h2>{esc(title)}</h2>\n<p>{esc(text)}</p>" for title, text in HAND_TOPICS_ZH
    )
    body = f"""
<p>本页把专栏各期里反复出现的产品与训练原理收拢成一组短说明：软体机器人手套如何辅助开合，被动、主动和意图驱动有什么差别，镜像训练和任务导向训练各自在做什么。它帮助阅读后面的研究解读，不评价某一款产品的效果。</p>
<p class="limit"><span class="tag">阅读边界</span> 这里区分的是训练安排和信号通路。论文里的分数、个案观察和讲座片段，都不能改写成恢复百分比或产品承诺。</p>
<h2>软体机器人手套在做什么</h2>
<p>软体康复手套通常用柔性或气动结构帮助手指屈伸。它的作用是把开合重复做出来，并让治疗师能够在监督下安排剂量。手套本身不回答“这名患者会恢复多少”。</p>
<p>专栏第 01 期和第 05 期都写到这类辅助开合。第 05 期所引论文还描述：患者尝试动作时，压力传感器观察气压变化，超过预设阈值后，系统把这次变化当作运动意图并给予辅助。那是手套内的压力信号，不是头皮脑电。</p>
<h2>被动、主动与意图驱动</h2>
<p>被动模式按设备程序带动手指，适合说明“动作被重复”，不要求患侧先给出可识别的意图。主动或意图驱动模式则要求患者先尝试；设备在识别到相关信号后再辅助。第 03 期比较的，就是同一副手套上的镜像用法和预设被动运动。</p>
<p>补充研究 01 用脑电和肌电观察三种运动模式。脑电在那篇摘要里是记录手段，用来看脑与肌肉是否更同步，不是脑机接口训练本身。</p>
<h2>镜像训练</h2>
<p>传统镜像疗法依靠视觉：患者看着健侧或镜中影像，患侧可能并没有同步完成动作。机器人镜像把健侧动作映射到患侧手套，让看到和做到尽量出现在同一次重复里。第 02、03、08、12 期和补充研究 03 都涉及这类安排。它们比较的是训练路径，不是品牌排名。</p>
<h2>任务导向与日常动作</h2>
<p>任务导向训练把练习写成接近日常的抓、放、捏和持物。补充研究 03 讨论的是：在任务导向镜像已经排进课表时，再加手套，摘要是否报告了差别。训练任务和日常动作是否接近，也是后面脑机接口讲座里会回到的问题。</p>
<h2>两条不同的意图通路</h2>
<p>意图可以来自不同信号。手套压力变化、表面肌电、前臂超声，以及头皮脑电，都可能被用来判断“手想做什么”。补充研究 06 讨论的是超声接口的工程可行性。脑机接口专题讨论的是非侵入式脑电。读的时候不要把一条通路的结果写到另一条通路上。</p>
<h2>手部康复原理十题</h2>
<p>以下十题对应 2026-12-15 手部康复原理科普的主题，只保留原理要点。对应短视频目前仍为内部审阅材料，本页不挂未公开链接。</p>
{topics}
<h2>继续阅读</h2>
<ul class="related">
<li><a href="bci.html">脑机接口康复科普与临床实操系列</a></li>
<li><a href="day03.html">第 03 期 · 同一副手套上的镜像用法与被动模式</a></li>
<li><a href="day05.html">第 05 期 · 软体手套与压力信号识别的运动意图</a></li>
<li><a href="sup01.html">补充研究 01 · 三种运动模式与脑电、肌电记录</a></li>
<li><a href="sup03.html">补充研究 03 · 任务导向镜像与手套辅助</a></li>
</ul>
"""
    return page_shell(
        "zh",
        "手部康复训练原理：软体手套、镜像、意图与任务 · Syrebo 临床研究专栏",
        "一般康复科普：说明软体机器人手套、被动与意图驱动、镜像训练、任务导向训练，以及手部康复原理十题。不构成医疗建议。",
        "产品科普与原理",
        "手部康复训练原理：软体手套、镜像、意图与任务",
        body,
    )


def principles_en() -> str:
    topics = "\n".join(
        f"<h2>{esc(title)}</h2>\n<p>{esc(text)}</p>" for title, text in HAND_TOPICS_EN
    )
    body = f"""
<p>This page gathers the product and training principles that recur across the column: how a soft robotic glove assists opening and closing, how passive, active, and intention-driven modes differ, and what mirror training and task-oriented practice are for. It is a reading aid for the study pages. It does not rate a product.</p>
<p class="limit"><span class="tag">Limits</span> The distinctions here are about training arrangements and signal paths. Scores in a paper, a single case, and a lecture clip are not rewritten as a recovery percentage or a product promise.</p>
<h2>What a soft robotic glove is doing</h2>
<p>A soft rehabilitation glove usually uses compliant or pneumatic structures to help the fingers flex and extend. Its job is to make opening and closing repeatable, so a therapist can arrange dose under supervision. The glove itself does not answer how far one person will recover.</p>
<p>Issues 01 and 05 both describe this assisted opening and closing. The paper cited in issue 05 also describes pressure sensors that watch the change produced when the person tries to move; above a preset threshold, the controller treats that change as movement intention and assists. That signal is pressure inside the glove, not scalp EEG.</p>
<h2>Passive, active, and intention-driven modes</h2>
<p>A passive mode moves the fingers on a device program. It can show that a movement is being repeated, without asking the affected side to produce a detectable intention first. An active or intention-driven mode asks the person to try first; the device assists after it detects a related signal. Issue 03 compared mirror use and preset passive motion on the same glove.</p>
<p>Supplement 01 used EEG and EMG to observe three movement modes. In that abstract, EEG is a recording method for whether brain and muscle were more synchronous. It is not BCI training itself.</p>
<h2>Mirror training</h2>
<p>Conventional mirror therapy relies on vision: the person watches the less-affected side or a reflected image, while the affected hand may not complete the same movement. Robotic mirroring maps the less-affected hand onto the affected glove, so seeing and doing can share the repetition. Issues 02, 03, 08, and 12, and supplement 03, all touch this arrangement. They compare training paths. They do not rank brands.</p>
<h2>Task-oriented practice and everyday actions</h2>
<p>Task-oriented training writes practice as everyday grasp, release, pinch, and holding. Supplement 03 asks whether, once task-oriented mirror therapy is already on the timetable, adding a glove was reported as a difference. Whether a training task sits close to daily action is also a question the later BCI lecture returns to.</p>
<h2>Two different intention paths</h2>
<p>Intention can be read from different signals. Glove pressure, surface EMG, forearm ultrasound, and scalp EEG can all be used to ask what the hand is about to do. Supplement 06 is an engineering note on an ultrasound interface. The BCI pages discuss non-invasive EEG. A result from one path is not copied onto the other.</p>
<h2>Ten notes on hand-rehabilitation principles</h2>
<p>The ten notes below follow the 15 December 2026 hand-rehabilitation education topics. Only the principle points are kept here. Those short videos remain internal review material, so this page does not publish private file links.</p>
{topics}
<h2>Continue reading</h2>
<ul class="related">
<li><a href="bci.html">BCI rehabilitation education and clinical practice series</a></li>
<li><a href="day03.html">Issue 03 · Mirror use and a passive mode on the same glove</a></li>
<li><a href="day05.html">Issue 05 · A soft glove and intention read from pressure change</a></li>
<li><a href="sup01.html">Supplement 01 · Three movement modes, with EEG and EMG</a></li>
<li><a href="sup03.html">Supplement 03 · Task-oriented mirror therapy and glove assistance</a></li>
</ul>
"""
    return page_shell(
        "en",
        "Hand-rehabilitation principles: soft glove, mirror, intention, and task · Syrebo Clinical Research Column",
        "General rehabilitation education on soft robotic gloves, passive and intention-driven modes, mirror training, task-oriented practice, and ten hand-rehabilitation principle notes. Not medical advice.",
        "Product principles",
        "Hand-rehabilitation principles: soft glove, mirror, intention, and task",
        body,
    )


def clip_list(lang: str) -> str:
    items = []
    for num, dur, zh_title, en_title, zh_sum, en_sum in CLIPS:
        title = zh_title if lang == "zh" else en_title
        summary = zh_sum if lang == "zh" else en_sum
        unit = "秒" if lang == "zh" else "s"
        items.append(
            f'<li><strong>{num} · {esc(title)}</strong> '
            f'<span class="dur">{esc(dur)} {unit}</span><br>{esc(summary)}</li>'
        )
    return '<ul class="clips">\n' + "\n".join(items) + "\n</ul>"


def bci_zh() -> str:
    body = f"""
<p>本页介绍 2026-12-18 脑机接口康复科普与临床实操系列，共 22 段短视频。内容来自临床讲座的剪辑，用来说明非侵入式脑机接口如何采集信号、如何把运动想象或尝试动作接到手部辅助，以及训练之后如何继续做主动练习。视频源文件不放在本仓库，请通过下方公开文件夹查看。</p>
<p><a class="btn" href="{DRIVE}" rel="noopener noreferrer">打开 Google Drive 公开文件夹</a><a class="btn btn-line" href="principles.html">先读产品原理</a></p>
<div class="source">公开查看文件夹（知道链接的人可查看）：<a href="{DRIVE}" rel="noopener noreferrer">{DRIVE}</a>。文件夹内含 22 段成片及英文文案草稿。本专栏只做原理索引，不转载视频文件。</div>
<p class="limit"><span class="tag">阅读边界</span> 讲座中的新闻片段、研究幻灯片和个案口述，只说明材料里出现过这些内容。本页不引用其中的分数变化、准确率或“提高多少”作为疗效结论。学术研究和产品效果分开写。</p>
<h2>非侵入式脑电在采集什么</h2>
<p>非侵入式脑机接口通常用头皮脑电帽记录大脑活动。电极贴在头皮上，不进入体内。记录质量取决于帽子是否戴稳、电极位置是否到位，以及电极和头皮之间的接触是否稳定。系列第 06 至 08 段和第 22 段展示的，就是佩戴、连接、阻抗检查和动手练习这些准备步骤。</p>
<h2>运动想象与尝试动作</h2>
<p>在上肢康复场景里，常见做法是请患者尝试张开患手，或在动作很小时想象这个动作。系统在脑电里寻找与这次尝试相关的模式。运动想象不是已经完成的动作，它描述的是患者正在尝试或想象的运动意图。</p>
<h2>意图如何接到手部机器人辅助</h2>
<p>当系统识别到与张手意图相关的模式时，可以把信号发给机器人手套，由手套辅助张开。患者同时看到和感到这次辅助，形成“尝试—识别—辅助—反馈”的闭环。第 04 段和第 09 段说明的就是这条闭环。手套在这里是执行辅助的外部设备，识别本身仍取决于当时的信号质量。</p>
<h2>临床实操的五步流程</h2>
<p>讲座把上肢脑机接口训练整理成五步：基线临床评估、上肢功能评估、脑电帽与手套准备、脑机接口辅助手部训练、训练后的康复练习。第 05 段给出这张路线图。评估用来决定练什么，不在本页写成筛选承诺。</p>
<h2>脑机接口课次之后的主动训练</h2>
<p>脑机接口课次之后，治疗师还可以安排被动活动、引导伸指、取放和抓握松开。第 10、11 和 18 段展示课后练习、作业治疗带领训练和自我训练。这些练习说明脑机接口课次可以和常规康复安排在一起，并不单独构成疗效证明。</p>
<h2>二十二段目录</h2>
<p>时长含片头片尾。第 02、03、14 至 18 段含新闻画面、研究数字或个案记录，阅读时按背景材料处理。</p>
{clip_list("zh")}
<h2>继续阅读</h2>
<ul class="related">
<li><a href="principles.html">手部康复训练原理：软体手套、镜像、意图与任务</a></li>
<li><a href="day05.html">第 05 期 · 手套压力信号中的运动意图，不是脑电通路</a></li>
<li><a href="sup01.html">补充研究 01 · 脑电作为记录手段，不是脑机接口训练</a></li>
</ul>
"""
    return page_shell(
        "zh",
        "脑机接口康复科普：非侵入式脑电、运动想象与手部辅助 · Syrebo 临床研究专栏",
        "2026-12-18 脑机接口康复科普与临床实操系列索引：非侵入式脑电、运动想象、意图触发手套辅助，以及 22 段短视频的公开文件夹。仅供科普，不构成医疗建议。",
        "脑机接口科普",
        "脑机接口康复科普：非侵入式脑电、运动想象与手部辅助",
        body,
    )


def bci_en() -> str:
    body = f"""
<p>This page indexes the 18 December 2026 series on brain-computer interface rehabilitation: 22 short clips from a clinical lecture. The clips explain how a non-invasive interface records signals, how motor imagery or an attempted movement can be linked to hand assistance, and how active practice can continue after the session. The video files are not stored in this repository. Use the public folder below.</p>
<p><a class="btn" href="{DRIVE}" rel="noopener noreferrer">Open the public Google Drive folder</a><a class="btn btn-line" href="principles.html">Read the product principles first</a></p>
<div class="source">Public folder, viewable by anyone with the link: <a href="{DRIVE}" rel="noopener noreferrer">{DRIVE}</a>. The folder holds the 22 clips and the English copy drafts. This column indexes the principles and does not host the video files.</div>
<p class="limit"><span class="tag">Limits</span> News excerpts, research slides, and spoken case comments in the lecture stay inside that source material. This page does not quote score changes, accuracy figures, or “how many points” as an efficacy conclusion. Academic research and a product effect are written apart.</p>
<h2>What non-invasive EEG is recording</h2>
<p>A non-invasive brain-computer interface usually records brain activity with a scalp EEG cap. The electrodes sit on the scalp and do not enter the body. Recording quality depends on a stable cap, electrodes in the intended positions, and steady contact with the scalp. Clips 06 to 08 and clip 22 show fitting, connection, impedance checks, and hands-on practice.</p>
<h2>Motor imagery and an attempted movement</h2>
<p>In upper-limb rehabilitation, a common arrangement asks the person to try to open the affected hand, or to imagine that movement when the visible action is small. The system looks in the EEG for a pattern related to that attempt. Motor imagery is not a completed movement. It describes the intention the person is attempting or imagining.</p>
<h2>How intention is linked to robotic hand assistance</h2>
<p>When the system detects a pattern related to the intention to open the hand, it can send a signal to a robotic glove, which then assists opening. The person can see and feel that assistance, which closes a loop of attempt, detection, assistance, and feedback. Clips 04 and 09 describe that loop. The glove is the external device that assists. Detection still depends on the signal quality of that session.</p>
<h2>A five-step clinical workflow</h2>
<p>The lecture organizes upper-limb BCI training as five steps: baseline clinical assessment, upper-limb function assessment, EEG and glove setup, BCI-assisted hand training, and practice after the BCI session. Clip 05 gives that roadmap. Assessment is used to decide what to practice. It is not written here as a promise about who should be selected.</p>
<h2>Active practice after the BCI session</h2>
<p>After the BCI session, a therapist may still arrange passive mobilization, guided finger extension, pick-and-place, and grasp-and-release. Clips 10, 11, and 18 show post-session practice, occupational-therapist-led training, and self-training. They show that a BCI session can sit beside ordinary rehabilitation. They are not, by themselves, evidence of an effect.</p>
<h2>The 22 clips</h2>
<p>Durations include the opening and closing cards. Clips 02, 03, and 14 to 18 contain news footage, research figures, or a case record. Read those as background material.</p>
{clip_list("en")}
<h2>Continue reading</h2>
<ul class="related">
<li><a href="principles.html">Hand-rehabilitation principles: soft glove, mirror, intention, and task</a></li>
<li><a href="day05.html">Issue 05 · Movement intention from glove pressure, not from EEG</a></li>
<li><a href="sup01.html">Supplement 01 · EEG as a recording method, not as BCI training</a></li>
</ul>
"""
    return page_shell(
        "en",
        "BCI rehabilitation education: non-invasive EEG, motor imagery, and hand assistance · Syrebo Clinical Research Column",
        "Index of the 18 December 2026 BCI education series: non-invasive EEG, motor imagery, intention-triggered glove assistance, and the public folder for 22 short clips. Education only; not medical advice.",
        "BCI education",
        "BCI rehabilitation education: non-invasive EEG, motor imagery, and hand assistance",
        body,
    )


NOTES = {
    ("zh", "day01.html"): (
        "<p>软体机器人手套用柔性驱动帮助手指反复开合，理论上可以在治疗师监督下把这部分重复做够。急性期患者的病情仍在变化，设备能不能安全地加进常规方案、加上之后功能指标是否跟着变化，都需要对照设计。这篇研究填的就是这个阶段的空白，而不是慢性期训练的又一次重复。</p>",
        "<p>软体机器人手套用柔性驱动帮助手指反复开合，理论上可以在治疗师监督下把这部分重复做够。这里的开合，指手套辅助手指做重复屈伸，描述的是训练动作如何被完成。急性期患者的病情仍在变化，设备能不能安全地加进常规方案、加上之后功能指标是否跟着变化，都需要对照设计。这篇研究填的就是这个阶段的空白，而不是慢性期训练的又一次重复。</p>",
    ),
    ("en", "day01.html"): (
        "<p>A soft robotic glove can, in principle, supply those repetitions under supervision. Acute patients are still changing. Whether the device can be added safely, and whether functional scores move with it, is a controlled question. This trial addresses that stage rather than repeating a chronic-phase study.</p>",
        "<p>A soft robotic glove can, in principle, supply those repetitions under supervision. The opening and closing here means assisted, repeated flexion and extension. It describes how the training movement is completed. Acute patients are still changing. Whether the device can be added safely, and whether functional scores move with it, is a controlled question. This trial addresses that stage rather than repeating a chronic-phase study.</p>",
    ),
    ("zh", "day02.html"): (
        "<p>手功能训练最容易被问的不是“结束时有没有分差”，而是“回家以后还在不在”。镜像疗法设备简单，依赖患者对镜中影像的注意；软体手套把重复交还给外部助力，对注意力和体力的要求不同。两种都是康复手段，不是品牌之间的排名。</p>",
        "<p>手功能训练最容易被问的不是“结束时有没有分差”，而是“回家以后还在不在”。镜像疗法设备简单，依赖患者对镜中影像的注意；软体手套把重复交还给外部助力，对注意力和体力的要求不同。原理上要分开看：镜像主要依靠视觉输入，手套主要依靠柔性驱动完成开合。两种都是康复手段，不是品牌之间的排名。</p>",
    ),
    ("en", "day02.html"): (
        "<p>The question that matters after hand training is whether the change is still there after people go home. Mirror therapy is simple and depends on attention to the reflected limb. A glove shifts repetition onto an external actuator, with a different demand on attention and endurance. Both are rehabilitation methods. This is not a ranking of brands.</p>",
        "<p>The question that matters after hand training is whether the change is still there after people go home. Mirror therapy is simple and depends on attention to the reflected limb. A glove shifts repetition onto an external actuator, with a different demand on attention and endurance. The mechanisms stay separate: mirror therapy mainly uses visual input, and the glove mainly uses compliant actuation to complete opening and closing. Both are rehabilitation methods. This is not a ranking of brands.</p>",
    ),
    ("zh", "day03.html"): (
        "<p>如果两组用的不是同一类设备，组间差异就可能来自设备而不是用法。这项研究让两组都使用 SY-HRE12，只改变驱动方式，问的是“怎么练”，不是“有没有一台新机器”。</p>",
        "<p>如果两组用的不是同一类设备，组间差异就可能来自设备而不是用法。这项研究让两组都使用 SY-HRE12，只改变驱动方式，问的是“怎么练”，不是“有没有一台新机器”。镜像模式把健侧动作映射到患侧手套；预设被动模式按设备程序带动手指，不要求患侧先给出可被识别的运动意图。</p>",
    ),
    ("en", "day03.html"): (
        "<p>If the groups used different devices, any difference could be the hardware. This trial gave both groups the SY-HRE12 and changed only the mode. The question is how the glove was driven, not whether a new machine was present.</p>",
        "<p>If the groups used different devices, any difference could be the hardware. This trial gave both groups the SY-HRE12 and changed only the mode. The question is how the glove was driven, not whether a new machine was present. Mirror mode maps the less-affected hand onto the affected glove. Preset passive motion follows a device program and does not ask the affected side to produce a detectable movement intention first.</p>",
    ),
    ("zh", "day05.html"): (
        "<p>论文中的 Syrebo SY-HR03E 是商用软体康复手套，由手套和桌面控制单元组成。论文报告系统总重约 3.5 公斤，手套本身约 110 克。手套背部的气动软体波纹管辅助屈伸；压力传感器监测患者主动尝试时的气压变化，超过 0.7 kPa 的预设阈值后，系统识别运动意图并充气或放气，使患者处在主动—辅助而不是完全被动带动之中。</p>",
        "<p>论文中的 Syrebo SY-HR03E 是商用软体康复手套，由手套和桌面控制单元组成。论文报告系统总重约 3.5 公斤，手套本身约 110 克。手套背部的气动软体波纹管辅助屈伸；压力传感器监测患者主动尝试时的气压变化，超过 0.7 kPa 的预设阈值后，系统识别运动意图并充气或放气，使患者处在主动—辅助而不是完全被动带动之中。这里的意图来自手套内的压力变化，和脑机接口专题里用头皮脑电识别运动想象，不是同一条信号通路。</p>",
    ),
    ("en", "day05.html"): (
        "<p>The paper describes the SY-HR03E as a commercial soft glove plus a tabletop controller. Reported mass is about 3.5 kg for the system and about 110 g for the glove. Pneumatic bellows on the back of the hand assist flexion and extension. Pressure sensors watch the change produced when the person tries to move; above a preset threshold of 0.7 kPa the controller treats that change as movement intention and inflates or deflates. The intended mode is active-assist, not a fully passive pull.</p>",
        "<p>The paper describes the SY-HR03E as a commercial soft glove plus a tabletop controller. Reported mass is about 3.5 kg for the system and about 110 g for the glove. Pneumatic bellows on the back of the hand assist flexion and extension. Pressure sensors watch the change produced when the person tries to move; above a preset threshold of 0.7 kPa the controller treats that change as movement intention and inflates or deflates. The intended mode is active-assist, not a fully passive pull. That intention signal is pressure inside the glove. It is not the scalp-EEG path used to read motor imagery in the BCI education pages.</p>",
    ),
    ("zh", "day08.html"): (
        "<p>镜像疗法被用了很多年，限制也清楚：如果患手本身动不了，视觉错觉缺少同步的运动输入。把手套的辅助屈伸接到镜像任务上，是为了让患侧在治疗师设定的范围内真正完成动作，而不是只看镜子。</p>",
        "<p>镜像疗法被用了很多年，限制也清楚：如果患手本身动不了，视觉错觉缺少同步的运动输入。把手套的辅助屈伸接到镜像任务上，是为了让患侧在治疗师设定的范围内真正完成动作，而不是只看镜子。看到和做到放在同一次训练里，仍然只是训练安排。</p>",
    ),
    ("en", "day08.html"): (
        "<p>Mirror therapy has a known limit: if the affected hand does not move, the visual suggestion has no paired motor input. Connecting assisted flexion and extension to the mirror task is an attempt to have the affected side actually complete a movement inside a range the therapist sets.</p>",
        "<p>Mirror therapy has a known limit: if the affected hand does not move, the visual suggestion has no paired motor input. Connecting assisted flexion and extension to the mirror task is an attempt to have the affected side actually complete a movement inside a range the therapist sets. Putting seeing and doing in the same session is still a training arrangement.</p>",
    ),
    ("zh", "day12.html"): (
        "<p>上肢和手的练习，常常要在看着动作和自己动手之间来回切换。镜像治疗用健侧的影像来组织注意；气动手套把患手的开合重复做出来。两种做法可以分开用，也可以放在同一次训练里。分开用和一起用，不是同一件事。</p>",
        "<p>上肢和手的练习，常常要在看着动作和自己动手之间来回切换。镜像治疗用健侧的影像来组织注意；气动手套把患手的开合重复做出来。镜像提供视觉输入，手套提供患手开合的辅助。两种做法可以分开用，也可以放在同一次训练里。分开用和一起用，不是同一件事。</p>",
    ),
    ("en", "day12.html"): (
        "<p>Upper-limb practice moves between watching a movement and making one. Mirror therapy uses the unaffected limb’s reflection to organize attention. A pneumatic glove repeats opening and closing of the affected hand. The two can be scheduled apart or in the same session. Those are different pathways.</p>",
        "<p>Upper-limb practice moves between watching a movement and making one. Mirror therapy uses the unaffected limb’s reflection to organize attention. A pneumatic glove repeats opening and closing of the affected hand. Mirror therapy supplies visual input; the glove supplies assisted opening and closing. The two can be scheduled apart or in the same session. Those are different pathways.</p>",
    ),
    ("zh", "sup01.html"): (
        "<p>手功能量表回答的是动作和分数。脑电和肌电回答的是记录当时的电活动，以及脑与肌肉之间有没有更同步。两套结果可以来自同一次训练，却不能互相替代。</p>",
        "<p>手功能量表回答的是动作和分数。脑电和肌电回答的是记录当时的电活动，以及脑与肌肉之间有没有更同步。两套结果可以来自同一次训练，却不能互相替代。摘要比较三种运动模式：被动模式由设备带动，主动模式要求患者参与。这里的脑电是记录手段，不是脑机接口训练。</p>",
    ),
    ("en", "sup01.html"): (
        "<p>A hand scale answers a question about movement and points. EEG and EMG answer a question about electrical activity at the time of recording, and about whether brain and muscle were more synchronous. The two can come from the same sessions and still not stand in for each other.</p>",
        "<p>A hand scale answers a question about movement and points. EEG and EMG answer a question about electrical activity at the time of recording, and about whether brain and muscle were more synchronous. The two can come from the same sessions and still not stand in for each other. The abstract compares three movement modes. A passive mode is driven by the device; an active mode asks the person to take part. EEG here is a recording method, not BCI training.</p>",
    ),
    ("zh", "sup03.html"): (
        "<p>任务导向训练把练习放进接近日常的动作里。镜像治疗用健侧影像来组织注意。两者已经是一套方案时，再加手套，问的是多一个设备之后量表有没有进一步的差别。非盲和 30 人的规模，决定了摘要里的“有差异”还不能当成确证。</p>",
        "<p>任务导向训练把练习放进接近日常的动作里。镜像治疗用健侧影像来组织注意。两者已经是一套方案时，再加手套，问的是多一个设备之后量表有没有进一步的差别。这仍是训练安排的比较。非盲和 30 人的规模，决定了摘要里的“有差异”还不能当成确证。</p>",
    ),
    ("en", "sup03.html"): (
        "<p>The question is close to a clinical choice: when task-oriented mirror therapy is already in the plan, does the abstract report a difference after a glove is added. The public sentence can say that the abstract reports a between-group result, and it has to carry the unblinded design, the small sample, and the unchecked full text in the same breath.</p>",
        "<p>The question is close to a clinical choice: when task-oriented mirror therapy is already in the plan, does the abstract report a difference after a glove is added. Task-oriented practice uses everyday actions; mirror therapy organizes attention. Adding a glove is still a comparison of training arrangements. The public sentence can say that the abstract reports a between-group result, and it has to carry the unblinded design, the small sample, and the unchecked full text in the same breath.</p>",
    ),
    ("zh", "sup05.html"): (
        "<p>三种任务是：机器人手套辅助的被动抓握、观看虚拟现实中的抓握影像、两者联合。采集部位包括前额叶、运动皮层和枕叶，分析激活水平和功能连接。研究问题是不同感觉条件下的脑活动，不是数周后的 Fugl-Meyer 或上肢动作研究量表。本页不放产品照片，因为型号未核对，不用另一台设备的图片顶上。</p>",
        "<p>三种任务是：机器人手套辅助的被动抓握、观看虚拟现实中的抓握影像、两者联合。被动抓握由手套带动手指，观看影像提供视觉输入。采集部位包括前额叶、运动皮层和枕叶，分析激活水平和功能连接。研究问题是不同感觉条件下的脑活动，不是数周后的 Fugl-Meyer 或上肢动作研究量表。本页不放产品照片，因为型号未核对，不用另一台设备的图片顶上。</p>",
    ),
    ("en", "sup05.html"): (
        "<p>The three tasks were glove-assisted passive grasp, watching a grasp in a virtual scene, and both together. Recordings covered prefrontal cortex, motor cortex, and occipital cortex, with activation and functional connectivity. The question is brain activity under different sensory conditions, not Fugl-Meyer or the Action Research Arm Test after a course of sessions. This page does not show a product photograph, because the model is unchecked and another device’s picture would stand in for it.</p>",
        "<p>The three tasks were glove-assisted passive grasp, watching a grasp in a virtual scene, and both together. Passive grasp is carried by the glove; the video supplies visual input. Recordings covered prefrontal cortex, motor cortex, and occipital cortex, with activation and functional connectivity. The question is brain activity under different sensory conditions, not Fugl-Meyer or the Action Research Arm Test after a course of sessions. This page does not show a product photograph, because the model is unchecked and another device’s picture would stand in for it.</p>",
    ),
    ("zh", "sup06.html"): (
        "<p>表面肌电是常见的意图信号。幅度模式超声走的是另一条路，用前臂的超声回波来推断肌肉状态。对软体外骨骼来说，这是接口问题：机器如何知道手想做什么。</p>",
        "<p>表面肌电是常见的意图信号。幅度模式超声走的是另一条路，用前臂的超声回波来推断肌肉状态。对软体外骨骼来说，这是接口问题：机器如何知道手想做什么。它和头皮脑电脑机接口不是同一条通路。</p>",
    ),
    ("en", "sup06.html"): (
        "<p>Surface electromyography is a familiar intent signal. Amplitude-mode ultrasound is another route: forearm echoes used to infer muscle state. For a soft exoskeleton the question is the interface, how the machine knows what the hand is about to do.</p>",
        "<p>Surface electromyography is a familiar intent signal. Amplitude-mode ultrasound is another route: forearm echoes used to infer muscle state. For a soft exoskeleton the question is the interface, how the machine knows what the hand is about to do. That path is not the scalp-EEG brain-computer interface.</p>",
    ),
}


def replace_once(path: Path, old: str, new: str) -> None:
    text = path.read_text(encoding="utf-8")
    if new in text:
        return
    if old not in text:
        raise SystemExit(f"missing source sentence in {path}")
    path.write_text(text.replace(old, new, 1), encoding="utf-8")
    print("note", path.relative_to(ROOT))


def add_related(path: Path, lang: str) -> None:
    text = path.read_text(encoding="utf-8")
    href = "principles.html"
    if href in text and "bci.html" in text:
        return
    if lang == "zh":
        heading = "相关阅读"
        items = (
            '<li><a href="principles.html">手部康复训练原理：软体手套、镜像、意图与任务</a></li>\n'
            '<li><a href="bci.html">脑机接口康复科普与临床实操系列</a></li>'
        )
    else:
        heading = "Related reading"
        items = (
            '<li><a href="principles.html">Hand-rehabilitation principles: soft glove, mirror, intention, and task</a></li>\n'
            '<li><a href="bci.html">BCI rehabilitation education and clinical practice series</a></li>'
        )
    if 'class="related"' in text:
        text = text.replace("</ul>\n<aside class=\"cta\"", items + "\n</ul>\n<aside class=\"cta\"", 1)
    else:
        block = f'<h2>{heading}</h2>\n<ul class="related">\n{items}\n</ul>\n'
        if '<aside class="cta"' in text:
            text = text.replace('<aside class="cta"', block + '<aside class="cta"', 1)
        else:
            text = text.replace('<div class="tip">', block + '<div class="tip">', 1)
    path.write_text(text, encoding="utf-8")
    print("related", path.relative_to(ROOT))


def patch_nav_file(path: Path, lang: str, poster: bool = False) -> None:
    text = path.read_text(encoding="utf-8")
    import re

    current = re.search(r'<div class="nav">.*?</div>', text, flags=re.S)
    if current and "principles.html" in current.group(0):
        return
    new_nav = nav(lang, poster=poster)
    updated, count = re.subn(r'<div class="nav">.*?</div>', new_nav, text, count=1, flags=re.S)
    if count != 1:
        if path.name == "index.html":
            return
        raise SystemExit(f"nav missing in {path}")
    path.write_text(updated, encoding="utf-8")
    print("nav", path.relative_to(ROOT))


def insert_before(path: Path, marker: str, block: str) -> None:
    text = path.read_text(encoding="utf-8")
    if marker in text:
        print("skip", path.relative_to(ROOT))
        return
    token = '<aside class="cta"'
    if token not in text:
        raise SystemExit(f"no cta in {path}")
    path.write_text(text.replace(token, block + token, 1), encoding="utf-8")
    print("index", path.relative_to(ROOT))


def patch_indexes() -> None:
    zh_block = """<h2 id="education">产品科普与原理</h2>
<p>下面两页只作一般康复科普：一页收拢软体手套、镜像、意图驱动和任务导向等训练原理，一页索引 2026-12-18 脑机接口康复科普系列。它们不构成医疗建议，也不把讲座或论文写成产品效果。</p>
<p><a class="btn" href="principles.html">训练原理</a><a class="btn" href="bci.html">脑机接口系列</a><a class="btn btn-line" href="../en/principles.html">English principles</a></p>
"""
    en_block = """<h2 id="education">Product principles and BCI education</h2>
<p>The two pages below are general rehabilitation education. One gathers training principles for the soft glove, mirror practice, intention-driven assistance, and task-oriented work. The other indexes the 18 December 2026 BCI series. They are not medical advice, and they do not rewrite a lecture or a paper as a product effect.</p>
<p><a class="btn" href="principles.html">Training principles</a><a class="btn" href="bci.html">BCI series</a><a class="btn btn-line" href="../zh/principles.html">中文原理</a></p>
"""
    root_block = """<h2 id="education">产品科普与原理 · Product principles</h2>
<p>一般康复科普，不构成医疗建议。中英文页面说明软体手套、镜像、意图驱动、任务导向，以及 2026-12-18 脑机接口系列。</p>
<p><a class="btn" href="zh/principles.html">中文原理</a><a class="btn" href="en/principles.html">English principles</a><a class="btn" href="zh/bci.html">脑机接口系列</a><a class="btn" href="en/bci.html">BCI series</a></p>
"""
    other = """<h2>Product principles and BCI education</h2>
<p>These education pages are published in Chinese and English.</p>
<p><a class="btn" href="../en/principles.html">Principles · English</a><a class="btn" href="../en/bci.html">BCI series · English</a><a class="btn btn-line" href="../zh/principles.html">中文原理</a></p>
"""
    insert_before(ROOT / "zh" / "index.html", 'id="education"', zh_block)
    insert_before(ROOT / "en" / "index.html", 'id="education"', en_block)
    insert_before(ROOT / "index.html", 'id="education"', root_block)
    for loc in LOCALES:
        insert_before(ROOT / loc / "index.html", "../en/principles.html", other)

    replacements = [
        (ROOT / "index.html", "12 期与补充研究 8 篇 · 中文 / English / 图片版海报", "12 期、补充研究与原理科普 · 中文 / English / 图片版海报"),
        (ROOT / "zh" / "index.html", "12 期与补充研究 8 篇 · 中文版", "12 期、补充研究与原理科普 · 中文版"),
        (ROOT / "en" / "index.html", "12 issues and 8 supplementary studies · English version", "12 issues, supplements, and principle notes · English version"),
        (ROOT / "en" / "index.html", '<html lang="zh-CN">', '<html lang="en">'),
        (ROOT / "zh" / "index.html", '<a href="join.html">合作</a>', '<a href="principles.html">原理</a><a href="bci.html">脑机</a><a href="join.html">合作</a>'),
        (ROOT / "en" / "index.html", '<a href="join.html">Research</a>', '<a href="principles.html">Principles</a><a href="bci.html">BCI</a><a href="join.html">Research</a>'),
        (ROOT / "index.html", '<a href="zh/join.html">合作</a>', '<a href="zh/principles.html">原理科普</a><a href="zh/bci.html">脑机接口</a><a href="zh/join.html">合作</a>'),
    ]
    for path, old, new in replacements:
        text = path.read_text(encoding="utf-8")
        if new in text:
            continue
        if old not in text:
            raise SystemExit(f"index token missing in {path}: {old}")
        path.write_text(text.replace(old, new, 1), encoding="utf-8")
        print("label", path.relative_to(ROOT))


def write_pages() -> None:
    (ROOT / "zh" / "principles.html").write_text(principles_zh(), encoding="utf-8")
    (ROOT / "en" / "principles.html").write_text(principles_en(), encoding="utf-8")
    (ROOT / "zh" / "bci.html").write_text(bci_zh(), encoding="utf-8")
    (ROOT / "en" / "bci.html").write_text(bci_en(), encoding="utf-8")
    print("wrote education pages")


def main() -> None:
    write_pages()
    for (lang, name), (old, new) in NOTES.items():
        replace_once(ROOT / lang / name, old, new)
        add_related(ROOT / lang / name, lang)
    for path in sorted((ROOT / "zh").glob("*.html")):
        if path.name != "index.html":
            patch_nav_file(path, "zh")
    for path in sorted((ROOT / "en").rglob("*.html")):
        if path.name == "index.html":
            continue
        patch_nav_file(path, "en", poster="poster" in path.parts)
    for path in sorted((ROOT / "poster").glob("*.html")):
        patch_nav_file(path, "zh", poster=True)
    patch_indexes()
    banned = ["510(k)", "510k", "FDA approved", "FDA cleared", "FDA批准", "88%", "免费样机", "free sample"]
    for path in [ROOT / "zh" / "principles.html", ROOT / "en" / "principles.html", ROOT / "zh" / "bci.html", ROOT / "en" / "bci.html"]:
        text = path.read_text(encoding="utf-8")
        for token in banned:
            if token in text:
                raise SystemExit(f"{path} contains banned token {token}")
        if DRIVE not in text and path.name == "bci.html":
            raise SystemExit(f"{path} missing Drive folder")
    print("education build ok")


if __name__ == "__main__":
    main()
