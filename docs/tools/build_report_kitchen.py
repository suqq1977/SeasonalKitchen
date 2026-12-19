# -*- coding: utf-8 -*-
"""Build the final course report for 四时食记."""
import copy
import os
import sys

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor
from docx.text.paragraph import Paragraph

TPL = r"C:\Users\17919\Desktop\上机报告\hw\移动应用开发基础_期末大作业个人报告模板.docx"
OUT = sys.argv[1] if len(sys.argv) > 1 else r"C:\Users\17919\Desktop\新建文件夹\移动应用开发基础-20240313226-胡恺-期末大作业报告.docx"
FIG = r"F:\hellohuawei\SeasonalKitchen\docs\report"

doc = Document(TPL)


def clear_runs(p):
    for r in list(p._p.findall(qn("w:r"))):
        p._p.remove(r)
    for h in list(p._p.findall(qn("w:hyperlink"))):
        p._p.remove(h)


def style_run(run, size=12.0, bold=False, code=False):
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = RGBColor(0, 0, 0)
    name = "Consolas" if code else "Times New Roman"
    run.font.name = name
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = rPr.makeelement(qn("w:rFonts"), {})
        rPr.insert(0, rFonts)
    rFonts.set(qn("w:ascii"), name)
    rFonts.set(qn("w:hAnsi"), name)
    rFonts.set(qn("w:eastAsia"), "宋体")
    rFonts.set(qn("w:cs"), name)


def no_indent_chars(para):
    pf = para.paragraph_format
    pf.first_line_indent = Pt(0)
    if para._p.pPr is not None:
        ind = para._p.pPr.find(qn("w:ind"))
        if ind is not None and ind.get(qn("w:firstLineChars")) is not None:
            del ind.attrib[qn("w:firstLineChars")]


def apply_item(para, item):
    kind = item[0]
    if kind == "fig":
        path, width_cm = item[1], item[2]
        clear_runs(para)
        no_indent_chars(para)
        pf = para.paragraph_format
        pf.alignment = WD_ALIGN_PARAGRAPH.CENTER
        pf.space_before = Pt(6)
        pf.space_after = Pt(4)
        pf.keep_with_next = True
        para.add_run().add_picture(path, width=Cm(width_cm))
        return
    text = item[1]
    clear_runs(para)
    if kind == "code":
        lines = text.split("\n")
        for i, line in enumerate(lines):
            r = para.add_run(line if line else " ")
            style_run(r, size=9.0, code=True)
            if i < len(lines) - 1:
                r.add_break()
        no_indent_chars(para)
        pf = para.paragraph_format
        pf.left_indent = Cm(0.35)
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.line_spacing = 1.0
        pf.space_before = Pt(2)
        pf.space_after = Pt(2)
    elif kind == "cap":
        r = para.add_run(text)
        style_run(r, size=11.0, bold=True)
        no_indent_chars(para)
        pf = para.paragraph_format
        pf.alignment = WD_ALIGN_PARAGRAPH.LEFT
        pf.space_before = Pt(8)
        pf.space_after = Pt(2)
        pf.keep_with_next = True
    else:
        r = para.add_run(text)
        style_run(r, size=12.0)
        pf = para.paragraph_format
        pf.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        pf.line_spacing = 1.25


def clone_para(ref_para, item):
    new_p = copy.deepcopy(ref_para._p)
    for r in list(new_p.findall(qn("w:r"))):
        new_p.remove(r)
    for h in list(new_p.findall(qn("w:hyperlink"))):
        new_p.remove(h)
    ref_para._p.addnext(new_p)
    para = Paragraph(new_p, ref_para._parent)
    apply_item(para, item)
    return para


def fill_block(ph, items):
    apply_item(ph, items[0])
    cur = ph
    for item in items[1:]:
        cur = clone_para(cur, item)
    return cur


def set_cell(cell, text):
    p = cell.paragraphs[0]
    runs = p.runs
    if runs:
        runs[0].text = text
        for r in runs[1:]:
            r.text = ""
    else:
        r = p.add_run(text)
        style_run(r, size=10.5)
    for extra in cell.paragraphs[1:]:
        extra._p.getparent().remove(extra._p)


def add_row(t):
    tr = copy.deepcopy(t._tbl.tr_lst[-1])
    t._tbl.append(tr)
    return t.rows[-1]


def ensure_rows(t, data_rows):
    while len(t.rows) - 1 < data_rows:
        add_row(t)


def p(text):
    return ("p", text)


def cap(text):
    return ("cap", text)


def code(text):
    return ("code", text)


def fig(name, width):
    return ("fig", os.path.join(FIG, name), width)


# ------------------------------------------------------------------ cover
cover = doc.paragraphs
for r in cover[10].runs:
    if r.underline and "24物联" in r.text:
        # 与其它栏目保持等宽下划线（约 33 个字符宽），班级居中
        r.text = " " * 13 + "24物联2" + " " * 13
    elif r.underline:
        r.text = ""
for r in cover[11].runs:
    if r.underline:
        # 与模板的 33 个字符等宽下划线对齐，姓名居中
        r.text = "             胡恺" + " " * 15
for r in cover[12].runs:
    if r.underline:
        r.text = " " * 11 + "20240313226" + " " * 11

phs = []
for para in doc.paragraphs:
    if para.text.strip().startswith("【填写提示】"):
        phs.append(para)
assert len(phs) == 15, len(phs)
(p28, p30, p33, p37, p39, p42, p48, p51, p53, p59, p62, p64, p67, p70, p73) = phs

# ------------------------------------------------------------------ 表1.1
table11 = doc.tables[4]
info = [
    ("作品名称", "《四时食记》——二十四节气小馆经营叙事"),
    ("指定主题", "主题一：交互式剧情探索与多分支决策系统"),
    ("姓名（学号）", "胡恺（20240313226）"),
    ("GitHub账号", "suqq1977"),
    ("GitHub仓库链接", "https://github.com/suqq1977/SeasonalKitchen"),
    ("小组成员", "胡恺"),
    ("开发环境", "DevEco Studio 5.0.5 Release；HarmonyOS SDK API 17（Compatible SDK 5.0.5(17)）"),
]
for ri, (_, value) in enumerate(info, start=1):
    set_cell(table11.rows[ri].cells[1], value)

# ------------------------------------------------------------------ 1.2 项目简介
fill_block(p28, [
    p("《四时食记》是一款以二十四节气与老街小馆为背景的交互式剧情游戏。你辞掉城里的工作，回到老街接手奶奶开了四十年的"
      "“四时小馆”：从立春的一锅春饼，到夏至的凉面、秋分的月饼、冬至的饺子，你在一年四季里学做时令菜、接待街坊与探店博主、"
      "和父亲谈判、陪奶奶去医院复查，也在“守老灶还是换新灶”“接不接外卖”“要不要接受加盟”之间做出选择，"
      "最后在大寒的年夜饭桌上写下《四时食记》的最后一页。"),
    p("业务流程如下：应用启动后进入封面，读取本地存档；若有进度，则显示“继续营业”与断点信息，今年营业结束时显示结局标题。"
      "重新开张后进入剧情页，展示场景插画、地点、标题、正文与由状态决定的附加段落；选项由规则引擎逐条判定条件，"
      "满足条件的可点击，不满足的显示“未解锁”及原因。用户选择后，引擎克隆状态、应用效果（食记、剧情标记、"
      "亲情、压力、已过天数），进入下一场景或触发结局，并立即写入本地存档。压力值达到 100 时，下一次行动后直接进入“打烊”。"
      "终章的四个最终抉择导向 5 个结局之一，结局页展示这一年的记录并更新结局图鉴与最佳口碑分。"),
])

# ------------------------------------------------------------------ 1.3 需求完成情况
fill_block(p30, [
    p("本作品按照期末大作业“主题一：交互式剧情探索与多分支决策系统”的要求独立完成，并按照作业要求在开发前编写了《软件需求说明书》，"
      "说明了功能模块、整体架构、成员分工、模块接口、数据结构与存储方式，已保存于 GitHub 仓库 docs/软件需求说明书.md（另有 Word 版）。"
      "需求来源为主题一说明与《软件需求说明书》，需求与完成情况的对应关系如下："),
    p("（1）剧情探索：完成。作品包含序章、春、夏、秋、冬与终章，21 个可交互剧情节点与 5 个结局场景（共 26 个场景），"
      "覆盖小馆、后厨、菜市场、老屋、医院、车站等场景，对应 game/Story.ets 与 pages/StoryPage.ets。"),
    p("（2）用户交互与条件判断：完成。每个选项可带 require 条件（clue / noClue / flag / noFlag / clueCount / trustMin / "
      "suspicionMin 七类），不满足时由 choiceViews() 返回 locked 与锁定原因，界面禁用该选项；对应 game/GameEngine.ets 的 "
      "conditionMet()、choiceViews() 以及 components/ChoiceCard.ets。"),
    p("（3）状态变化与多分支：完成。状态包含 clues、flags、time、trust、suspicion、history、visited 等字段；选择改变状态，"
      "状态又决定后续选项是否解锁、场景是否追加 variants 段落、压力是否触发打烊、最终结局如何判定；5 个结局、58 条选项"
      "（其中 7 条带解锁条件）均已实现并通过单测，对应 game/GameTypes.ets 及 game/GameEngine.ets 的 applyEffect()、"
      "resolveEnding()。"),
    p("（4）进度保存与恢复：完成。每次选择后立即把状态写入 preferences（food_save_v1），应用重启时由 boot() 恢复；"
      "同时持久化结局图鉴（food_endings_v1）与最佳口碑分（food_best_v1）；对应 game/GameSession.ets、"
      "data/PreferencesStorage.ets，运行验证见图 6.2。"),
    p("（5）测试与文档（评分标准要求）：完成。22 个 Hypium 单元测试（正常、边界、异常、Mock 存储）全部通过；README 含功能说明、"
      "页面截图、开发环境、运行方法与完整通关录屏 docs/demo_all_endings.mp4（4 分 54 秒，覆盖全部 5 个结局）；Git 仓库按功能划分为 9 次核心提交（表 4.1）。"),
])

# ------------------------------------------------------------------ 2.1 整体架构
fill_block(p33, [
    p("作品采用“页面—会话—引擎—数据—存储”的分层结构（图 2.1）。表现层为 5 个 ArkUI 页面；组件层封装选项卡、食记卡、"
      "数据卡与主题资源；会话层 GameSession 负责启动读取、自动存档、解锁结局与最佳分，AppSession 提供页面共享的单例；"
      "规则引擎层 GameEngine 是整个作品的核心，集中实现条件判定、选项可用性、状态推进、压力打烊、结局判定、计分与序列化；"
      "数据层由 GameTypes（数据模型）、Story（剧情内容）与 GameStorage（存储接口）组成；持久层 PreferencesStorage "
      "用 @kit.ArkData 的 preferences 落实存储接口。"),
    p("主要数据流：用户点击 → StoryPage 调用 GameSession.choose → GameEngine.choose 读取 Story 与当前 GameState，"
      "克隆并推进状态 → GameSession 将新状态写入 preferences → 页面用新状态刷新。分层后，引擎与模型不依赖任何 UI 或系统能力，"
      "因此可以在主机端直接做单元测试。本作品为独立完成，图 2.1 中标出的全部模块均由本人负责，对应源码路径见表 2.1 与 2.3 节。"),
    fig("fig2_arch.png", 14.4),
])

# ------------------------------------------------------------------ 2.2 模块划分
table21 = doc.tables[5]
rows21 = [
    ("规则引擎模块\n（entry/src/main/ets/game/）",
     "剧情数据建模、条件判定、选项可用性、状态推进、压力打烊、结局判定、口碑分计算、序列化",
     "输入：GameState + 选项 id；输出：新 GameState / 锁定原因 / 结局 id / 分数", "胡恺"),
    ("会话与持久化模块\n（game/GameSession.ets、data/）", "启动读取、自动存档、结局解锁、最佳口碑分维护、清档",
     "输入：状态变化；输出：preferences 中三个键的 JSON 与恢复后的会话状态", "胡恺"),
    ("界面模块\n（pages/、components/、theme/）", "5 个页面与 3 个自定义组件的展示、交互、页面路由与操作反馈",
     "输入：用户点击与当前状态；输出：界面刷新、Toast / 弹层、页面跳转", "胡恺"),
]
ensure_rows(table21, 3)
for ri, data in enumerate(rows21, start=1):
    for ci, value in enumerate(data):
        set_cell(table21.rows[ri].cells[ci], value)
fill_block(p37, [
    p("各模块之间的调用关系为：页面 → 会话 → 引擎 → 数据；持久层只经由 GameStorage 接口被会话层访问，便于在单元测试中替换为 "
      "Mock 存储。层与层之间保持单向依赖，引擎和模型不引用任何 UI 或系统能力。"),
])

# ------------------------------------------------------------------ 2.3 本人职责
fill_block(p39, [
    p("本人独立完成全部工作（团队成员：胡恺），包括：数据建模与剧情设计（game/GameTypes.ets、game/Story.ets）；规则引擎"
      "（game/GameEngine.ets）；会话与持久化（game/GameSession.ets、data/PreferencesStorage.ets、data/AppSession.ets）；"
      "五个页面与三个自定义组件（pages/、components/、theme/）；封面、十二张场景/结局插画与图标的生成；22 个单元测试"
      "（entry/src/test/LocalUnit.test.ets）；README、通关录屏与报告。Git 提交记录见表 4.1。"),
])

# ------------------------------------------------------------------ 3.1 功能设计
fill_block(p42, [
    p("模块的输入是“当前 GameState + 用户点选的选项 id”，输出是“新的 GameState + 界面刷新或结局跳转”，处理流程如图 3.1。"
      "启动时读取存档并进入封面；重新开张后进入剧情页；渲染场景时先算出 variants（由 flags / clues 决定是否追加）；"
      "choiceViews() 逐个判定 require 并给出锁定原因；点击合法选项后，引擎克隆状态、应用 effects、按 target 进入下一场景"
      "（首次进入时应用 onEnter），或按 action 进入结局判定；两种情况都先存档。随后检查压力：若压力值达到 100，"
      "直接把结局改为“打烊”。结局页读取 state.endingId 展示对应结局、计分与评级；首次解锁时同步更新图鉴与最佳分。"),
    fig("fig3_flow.png", 10.4),
])

# ------------------------------------------------------------------ 3.2 数据设计
table31 = doc.tables[6]
rows31 = [
    ("GameState", "currentSceneId: string；clues: string[]；flags: string[]；time / trust / suspicion: number；"
                  "endingId: string；history: string[]；visited: string[]；version: number",
     "一年经营的运行时状态，驱动选项、变体文本、压力、计分与结局", "序列化为 JSON 写入 preferences 的 food_save_v1；启动时反序列化并校验"),
    ("Scene", "id；chapter；location；title；image；text: string；variants: VariantLine[]；onEnter: Effect；choices: Choice[]；ending",
     "剧情节点（含场景内选项与首次进入效果）", "静态常量数组 SCENES，定义于 game/Story.ets"),
    ("Choice", "id；text；target?；action?；require?: Condition[]；effects?: Effect；lockedHint?: string",
     "一个可选项：转场或最终抉择、出现条件与状态效果", "随 Scene 以常量数据定义"),
    ("Effect", "clues?: string[]；flags?: string[]；trust?: number；suspicion?: number；time?: number",
     "一次选择或进入场景带来的状态变化", "由 applyEffect() 依次应用，亲情/压力收敛到 0～100"),
    ("Clue / Ending", "Clue：id / name / desc / where；Ending：id / kind / title / desc / image / hint",
     "四季食记与结局图鉴的展示数据", "CLUES / ENDINGS 常量；已解锁结局 id 数组存 food_endings_v1"),
]
ensure_rows(table31, 5)
for ri, data in enumerate(rows31, start=1):
    for ci, value in enumerate(data):
        set_cell(table31.rows[ri].cells[ci], value)

# ------------------------------------------------------------------ 3.3 接口设计
table32 = doc.tables[7]
rows32 = [
    ("GameEngine.choose(state, choiceId)", "state: GameState；choiceId: string", "推进后的新 GameState（不修改入参）",
     "选项不存在抛 CHOICE_NOT_FOUND；被锁定抛 CHOICE_LOCKED；缺 target 抛 TARGET_MISSING；压力到 100 自动进入 close"),
    ("GameEngine.choiceViews(state)", "state: GameState", "ChoiceView[]（index / choice / locked / reason）",
     "没有选项时返回空数组；锁定原因优先取 lockedHint，缺省为“条件未满足”"),
    ("GameEngine.conditionMet(state, cond)", "state: GameState；cond: Condition", "boolean",
     "未知 kind 返回 false；key / value 缺省按空串与 0 处理"),
    ("GameEngine.resolveEnding(state, action)", "state: GameState；action: string", "true / shop / famous / away / close",
     "未知 action 归入 shop；留在老街条件不足也归入 shop"),
    ("GameEngine.deserialize(json)", "json: string", "GameState 或 null",
     "空串、坏 JSON、非字符串场景、未知场景返回 null；非法结局 id 清空"),
    ("GameSession.choose(choiceId)", "choiceId: string", "Promise<GameState>（已写盘）",
     "引擎异常与存储写入异常均向上抛出，界面捕获后以 Toast 提示"),
]
ensure_rows(table32, 6)
for ri, data in enumerate(rows32, start=1):
    for ci, value in enumerate(data):
        set_cell(table32.rows[ri].cells[ci], value)
fill_block(p48, [
    p("接口设计约定：（1）引擎不修改入参、返回克隆后的新状态，便于页面直接替换 @State；（2）非法输入统一以 GameError 抛出并带"
      "错误码（CHOICE_NOT_FOUND / CHOICE_LOCKED / TARGET_MISSING / SCENE_NOT_FOUND），界面捕获后以 Toast 提示；"
      "（3）存储写入失败不做静默处理，异常向上传递；（4）反序列化对空串、坏 JSON、非法场景、错误字段类型与非法结局 id 均做兜底，"
      "返回 null，由会话层回退到新游戏，保证坏档不崩溃。"),
])

# ------------------------------------------------------------------ 4.1 核心代码
choose_code = """static choose(state: GameState, choiceId: string): GameState {
  const sc = GameEngine.sceneOf(state);
  let picked: Choice | undefined = undefined;
  for (const ch of sc.choices) {
    if (ch.id === choiceId) { picked = ch; break; }
  }
  if (picked === undefined) {
    throw new GameError('CHOICE_NOT_FOUND', '选项不存在：' + choiceId);
  }
  const views = GameEngine.choiceViews(state);
  for (const v of views) {
    if (v.choice.id === choiceId && v.locked) {
      throw new GameError('CHOICE_LOCKED', '选项尚未解锁：' + choiceId);
    }
  }
  const next = state.clone();
  next.history.push(sc.id + ':' + picked.id);
  GameEngine.applyEffect(next, picked.effects);
  if (picked.action !== undefined && picked.action !== '') {
    const endingId = GameEngine.resolveEnding(next, picked.action);
    next.endingId = endingId;
    next.currentSceneId = 'ending_' + endingId;
  } else {
    const target = picked.target === undefined ? '' : picked.target;
    if (target === '') {
      throw new GameError('TARGET_MISSING', '选项缺少目标场景：' + choiceId);
    }
    const targetScene = GameEngine.scene(target);
    next.currentSceneId = targetScene.id;
    if (next.visited.indexOf(targetScene.id) < 0) {
      next.visited.push(targetScene.id);
      GameEngine.applyEffect(next, targetScene.onEnter);
    }
  }
  // 压力到顶：情绪与体力都撑不住了，直接进入“打烊”结局
  if (next.suspicion >= GameEngine.STRESS_LIMIT && next.endingId !== 'close') {
    next.endingId = 'close';
    next.currentSceneId = 'ending_close';
  }
  return next;
}"""

ending_code = """static resolveEnding(state: GameState, action: string): string {
  if (action === 'franchise') { return 'famous'; }
  if (action === 'away') { return 'away'; }
  if (action === 'close') { return 'close'; }
  if (action !== 'inherit') { return 'shop'; }
  const recipesReady = state.clues.length >= 6;
  const stoveReady = state.hasFlag('old_stove');
  const familyReady = state.trust >= 20;
  const calmReady = state.suspicion <= 70;
  if (recipesReady && stoveReady && familyReady && calmReady) { return 'true'; }
  return 'shop';
}

static computeScore(state: GameState): number {
  const recipeScore = state.clues.length * 10;
  const timeScore = Math.max(0, GameEngine.MAX_TIME_BONUS - state.time);
  const trustScore = Math.floor(Math.max(0, state.trust) / 10) * 2;
  const calmScore = Math.floor(Math.max(0, 100 - state.suspicion) / 10);
  let endingScore = 10;
  if (state.endingId === 'true') {
    endingScore = 50;
  } else if (state.endingId === 'close' || state.endingId === '') {
    endingScore = 0;
  }
  return recipeScore + timeScore + trustScore + calmScore + endingScore;
}"""

session_code = """async choose(choiceId: string): Promise<GameState> {
  const next = GameEngine.choose(this.state, choiceId);
  this.state = next;
  await this.saveState();
  if (next.endingId !== '') {
    if (this.unlocked.indexOf(next.endingId) < 0) {
      this.unlocked.push(next.endingId);
      await this.storage.write(GameSession.KEY_ENDINGS, JSON.stringify(this.unlocked));
    }
    const score = GameEngine.computeScore(next);
    if (score > this.bestScore) {
      this.bestScore = score;
      await this.storage.write(GameSession.KEY_BEST, String(score));
    }
  }
  return next;
}"""

story_code = """{
  id: 'spring',
  chapter: '第一章',
  location: '小馆',
  title: '春 · 立春之后',
  image: 'shop',
  text: '立春之后，老街醒了过来。……',
  variants: [
    { when: { kind: 'flag', key: 'old_stove' },
      text: '爷爷的老灶还占着后厨最亮的位置，火候全凭你一双眼睛。' }
  ],
  choices: [
    { id: 'read_book', text: '翻翻食记本（春饼）', target: 'spring_book',
      require: [{ kind: 'noClue', key: 'chunbing' }],
      lockedHint: '春饼的方子已经记熟了', effects: { time: 2 } },
    { id: 'chunbing', text: '按食记做一次春饼', target: 'spring_chunbing',
      require: [{ kind: 'clue', key: 'chunbing' }],
      lockedHint: '还没找到春饼的方子', effects: { time: 5 } },
    { id: 'to_summer', text: '入夏：准备夏至的凉面', target: 'summer',
      require: [{ kind: 'clueCount', value: 2 }],
      lockedHint: '先把春天的两道时令菜学会', effects: { time: 6 } }
  ]
}"""

page_code = """const before = this.session.state.clues.length;
try {
  const next = await this.session.choose(choiceId);
  this.sync();
  if (next.clues.length > before) {
    const newest = next.clues[next.clues.length - 1];
    const clue = GameEngine.clue(newest);
    this.tip = '学会食记：' + (clue !== undefined ? clue.name : newest);
    this.tipVisible = true;
    promptAction.showToast({ message: this.tip, duration: 2000 });
  } else {
    this.tip = '';
    this.tipVisible = false;
  }
  this.scroller.scrollTo({ xOffset: 0, yOffset: 0, animation: true });
  if (next.endingId !== '') {
    router.replaceUrl({ url: 'pages/EndingPage' });
  }
} catch (err) {
  const e = err as Error;
  promptAction.showToast({ message: '无法执行：' + e.message, duration: 2000 });
}"""

fill_block(p51, [
    p("受篇幅限制，下面给出五段最能代表本作品业务核心的代码，完整实现见仓库源码。"),
    cap("（1）规则引擎 GameEngine.choose：条件校验、状态克隆与推进、压力打烊检查（entry/src/main/ets/game/GameEngine.ets）"),
    code(choose_code),
    cap("（2）结局判定与口碑分计算（entry/src/main/ets/game/GameEngine.ets）"),
    code(ending_code),
    cap("（3）会话层自动存档、解锁图鉴与最佳分（entry/src/main/ets/game/GameSession.ets）"),
    code(session_code),
    cap("（4）数据驱动的剧情节点示例：条件选项与锁定原因（entry/src/main/ets/game/Story.ets）"),
    code(story_code),
    cap("（5）剧情页处理选择：提示新食记并在结局时跳转（entry/src/main/ets/pages/StoryPage.ets）"),
    code(page_code),
    p("代码设计要点：数据与规则分离，Story 只描述“有什么”，GameEngine 决定“能不能做、做了什么、算不算赢”；状态推进采用不可变"
      "风格，任何一步都可以从上一状态重放；所有非法输入都有明确错误码，便于界面提示与测试断言。"),
    p("以上代码对应的 Git 提交：数据模型 8bd7bf4、剧情数据 9674b39、规则引擎与会话 850ba4a、页面与组件 78bf298、"
      "单元测试 04a96b3，完整记录见表 4.1 与仓库提交历史。"),
])

# ------------------------------------------------------------------ 4.2 技术应用
fill_block(p53, [
    p("（1）ArkTS 编程与数据建模：使用 interface / class 描述 GameState、Scene、Choice、Effect、Condition 等数据结构，"
      "用 string[] 集合与 Map（MockStorage）管理数据，用 for-of 遍历、可选属性与严格类型；通过 clone() 实现不可变状态推进。"),
    p("（2）核心业务逻辑：七类条件求值、状态效果应用与数值 clamp、首次访问 onEnter、压力打烊规则、结局组合判定与加权计分；"
      "纯函数加错误码，边界情况均有处理，不依赖界面预设。"),
    p("（3）ArkUI 组件与布局：Column / Row / Stack / Scroll / Grid / ForEach 组合页面；Image 配合 objectFit、圆角与渐变遮罩；"
      "自定义组件 ChoiceCard、ClueCard、StatCard 通过 @Prop 接收数据，ChoiceCard 负责锁定态与原因的展示。"),
    p("（4）状态管理：页面用 @State 保存 GameState、Scene、ChoiceView[]、variants，换新状态对象后整体刷新；子组件用 @Prop "
      "单向同步。开发中发现 @Builder 的传值参数不会随状态刷新，因此把数据卡改成 @Prop 自定义组件（见 5.3 节）。"),
    p("（5）页面导航：router.pushUrl / replaceUrl / back 配合 main_pages.json 注册的 5 个页面；剧情页进入结局时用 replaceUrl "
      "避免回退到旧结局；封面在营业结束后点击“继续营业”直接进入结局页；EntryAbility 加载 pages/Index。"),
    p("（6）交互反馈：bindSheet 展示食记本面板，promptAction.showToast 提示学会新食记，AlertDialog.show 在重新开张时确认覆盖存档。"),
    p("（7）Ability Kit 与持久化：EntryAbility 管理应用生命周期与页面加载；PreferencesStorage 通过 @kit.ArkData 的 preferences "
      "（getPreferences / put / flush）读写 food_save_v1、food_endings_v1、food_best_v1 三个键。"),
    p("（8）资源与主题：用 $r('app.media.xxx')、$r('app.color.xxx') 引用资源，Art.ets 以 switch 映射动态图片名；Palette 统一暖木色"
      "与灶火橙配色；封面、12 张场景/结局插画与图标由 Pillow 脚本生成后放入 resources/base/media。"),
])

# ------------------------------------------------------------------ 4.3 Git 提交记录
table41 = doc.tables[8]
commits = [
    ("904e459", "chore: 初始化 HarmonyOS 工程（四时食记，Stage 模型 / API 17）", "工程脚手架、AppScope、模块配置与基础资源"),
    ("8bd7bf4", "feat(model): 定义游戏状态、场景、选项、条件等数据模型与存储接口", "game/GameTypes.ets、GameStorage.ets"),
    ("9674b39", "feat(story): 编写 26 个场景、6 道食记与 5 个结局的分支数据", "game/Story.ets"),
    ("850ba4a", "feat(engine): 实现条件判定、状态推进、压力打烊、结局判定与计分", "game/GameEngine.ets、GameSession.ets"),
    ("9ffb32f", "feat(storage): 使用 Preferences 实现存档持久化与会话单例", "data/PreferencesStorage.ets、AppSession.ets"),
    ("f0beba0", "feat(art): 添加暖色封面、十二张场景/结局插画与新图标", "resources/base/media/cover.png、img_*.png、图标"),
    ("78bf298", "feat(ui): 完成封面、剧情、结局、结局图鉴与食记本页面", "pages/、components/、theme/、main_pages.json"),
    ("04a96b3", "test: 添加 22 个 Hypium 本地单元测试（正常/边界/异常与 Mock 存储）", "entry/src/test/LocalUnit.test.ets、List.test.ets"),
    ("4d7338f", "docs: 添加 README、运行截图、通关录屏与测试结果", "README.md、docs/screenshots/*、docs/demo.gif、docs/test_result.txt"),
]
ensure_rows(table41, 9)
for ri, data in enumerate(commits, start=1):
    for ci, value in enumerate(data):
        set_cell(table41.rows[ri].cells[ci], value)

# ------------------------------------------------------------------ 5.1 Mock 测试设计
fill_block(p59, [
    p("被测对象是 game/ 下的纯逻辑与 GameSession。本地单元测试运行在主机上，无法访问设备首选项，因此持久化部分通过 GameStorage "
      "接口做 Mock 打桩：在测试文件中定义 MockStorage implements GameStorage，用 Map<string, string> 保存键值，"
      "read / write 计数验证调用次数，failWrite 标志模拟写入失败；再用 new GameSession(mock) 构造会话，直接调用 "
      "boot / startNew / choose / clearSave。测试框架为 @ohos/hypium，使用 describe / it / expect 组织 22 个用例，"
      "覆盖正常、边界、异常三类。执行命令为：hvigorw test --mode module -p module=entry@default -p product=default "
      "-p isLocalTest=true。"),
])

# ------------------------------------------------------------------ 5.2 测试结果
table51 = doc.tables[9]
rows51 = [
    ("正常", "MockStorage 为空 + 新会话；依次 choose('read_book')、choose('to_stove')；再用同一 MockStorage 新建会话并 boot()",
     "首次 boot 时 hasSave=false；choose 后状态为 spring_stove、食记 1 条、已过 5 天；新会话 boot 后恢复出相同状态，且 MockStorage 的写入次数大于 0",
     "通过：mock_storage_save_and_restore、mock_storage_unlock_ending_and_best_score 等 5 个用例；见 docs/test_result.txt"),
    ("边界", "手工构造 state：stateAt('finale') 设 6 道食记、flags=[old_stove]，trust=19 / 20，suspicion=71 / 70；缺少 old_stove 的一组；"
             "stateAt('summer_blogger') 设 suspicion=84 / 85 后选 film；食记 5 / 6 条时的终章选项；无春饼方子时的春饼选项",
     "trust=19 → shop、20 → true；压力 71 → shop、70 → true；缺老灶 → shop；压力 84+15=99 不触发、85+15=100 → close；"
     "食记 5 条时 finale 锁定、6 条解锁；无食记时 chunbing 锁定",
     "通过：inherit_requires_recipes_stove_trust_and_calm、stress_limit_boundary、finale_locked_until_six_recipes、chunbing_locked_without_recipe 等 8 个用例"),
    ("异常", "对 start 场景 choose('no_such_choice')；对 spring（食记不足）choose('to_summer')；GameEngine.scene('not_exist')；"
             "把存档键写成 '{broken'",
     "分别抛出 CHOICE_NOT_FOUND、CHOICE_LOCKED、SCENE_NOT_FOUND；损坏存档 boot 后 hasSave=false 并回到 start",
     "通过：choose_unknown_choice_throws、choose_locked_choice_throws、unknown_scene_throws、corrupted_save_falls_back_to_new_game 等 4 个用例"),
]
for ri, data in enumerate(rows51, start=1):
    for ci, value in enumerate(data):
        set_cell(table51.rows[ri].cells[ci], value)
fill_block(p62, [
    p("在工程目录执行上述命令后输出 BUILD SUCCESSFUL，entry/.test/default/intermediates/test/coverage_data/test_result.txt 显示 22 个用例"
      "全部 Success："),
    code("class=GameEngineNormalTest      5 cases  all Success\n"
         "class=GameEngineBoundaryTest    8 cases  all Success\n"
         "class=GameEngineExceptionTest   4 cases  all Success\n"
         "class=GameSessionMockTest       5 cases  all Success\n"
         "Tests run: 22, Failure: 0, Error: 0, Pass: 22, Ignore: 0"),
    p("测试结果原文已提交到仓库 docs/test_result.txt。除单元测试外，还在模拟器上按真实通关流程做了端到端验证（见第 6 章与完整录屏 "
      "docs/demo_all_endings.mp4）。"),
])

# ------------------------------------------------------------------ 5.3 问题与修复
fill_block(p64, [
    p("（1）要把“用的时间”换成“已过天数”，并把“异常值”换成“压力”。我在封面的统计卡、剧情页顶部与结局页分别调整了文案与"
      "取值，并把压力做成全局代价：压力到 100 会强制进入“打烊”，同时新增 stress_limit_boundary 用例覆盖 99/100 边界。"),
    p("（2）春饼选项一开始没有条件限制，玩家没翻食记也能做春饼。补充 require（clue chunbing）与缺失时的锁定原因后，"
      "在 spring 场景中能正确看到“还没找到春饼的方子”，并且需要先学满春季两道菜才能入夏。"),
    p("（3）@Builder 传值参数不随状态刷新。顶部天数标签如果通过 @Builder 接收 state.time，会一直显示初始值；改为内联 Text，"
      "并把数据卡拆成 @Prop 自定义组件 StatCard 后正常。"),
    p("（4）自动化点击“食记本”按钮时，匹配到了正文里的同名文字，结果点开了正文段落而不是面板。把自动化改为按文本精确匹配"
      "按钮坐标，并在剧情页用固定坐标点击底部“食记本”按钮后，才稳定拿到清空前的 6/6 食记面板截图。"),
    p("（5）任务完成后再点“继续营业”会进入一个没有选项的结局场景。原因是存档里 currentSceneId 指向 ending_true。"
      "在封面增加 finished 状态：营业结束时显示“今年营业结束 · 四时食记”，点击直接路由到 EndingPage；复测通过。"),
    p("（6）首次进入场景会重复累加亲情值。为场景增加 visited 记录，只在首次进入时应用 onEnter；单元测试 "
      "revisit_does_not_repeat_effect 验证 qingtuan 的亲情只加一次。"),
])

# ------------------------------------------------------------------ 6.1 运行效果
fill_block(p67, [
    p("在 DevEco Studio 5.0.5 与 HarmonyOS 5.0.5（API 17）的 Phone 模拟器（1260×2720）上运行。按如下路线通关：重新开张 → 翻食记本"
      "（春饼手记）→ 看老灶 → 回店里 → 做青团、做春饼 → 留下老灶 → 答应父亲年底做出样子 → 入夏学凉面、婉拒探店博主、拒绝外卖平台"
      "→ 入秋学月饼、拒绝加盟、陪奶奶复查 → 入冬熬腊八粥、包冬至饺子 → 大寒年夜写下《四时食记》最后一页。"
      "结局为“圆满·四时食记”，口碑分 180、已过 110 天、食记 6/6、亲情 100、压力 0、掌柜评级“学徒掌柜”，同时解锁结局图鉴 1/5。"),
    p("在录屏验证中，重装应用清空存档后又从新局分别走到其余 4 个结局：不留老灶却留在老街 → “未竟·小馆还在”；接受投资 → "
      "“遗憾·流量来了”；去大城市学厨 → “未竟·他乡新灶”；盘店 → “悲剧·打烊”。五个结局全部解锁后，结局图鉴显示 5/5。"),
    p("完整操作过程见仓库 docs/demo_all_endings.mp4（4 分 54 秒，真实模拟器录屏，依次演示 5 个结局并最终停留在结局图鉴 5/5），"
      "节选预览见 docs/demo.gif；图 6.1 为运行界面拼图（封面、老灶、被锁定的选项、食记本面板、终章年夜、结局页）。"),
    fig("fig6_run.png", 8.5),
])

# ------------------------------------------------------------------ 6.2 数据恢复与集成
fill_block(p70, [
    p("数据恢复验证：通关后执行 hdc shell aa force-stop com.example.seasonalkitchen 强制结束进程，再重新启动应用，封面显示"
      "“继续营业（今年营业结束 · 四时食记）”以及 1/5、180、6/6，点击“继续营业”直接进入结局页，说明存档、图鉴与最佳分三个键都已"
      "持久化成功。通过 hdc shell 读取设备上的 preferences 文件，也能看到 food_save_v1 的完整 JSON 以及 food_endings_v1、"
      "food_best_v1；把存档键改成坏数据后重启，应用回退到新游戏，这一点已由单元测试覆盖。"),
    p("在完成全部 5 个结局的录屏后再次强制结束并重启，封面显示 5/5、180、6/6 与“今年营业结束 · 打烊”（图 6.2 左），"
      "点击“继续营业”进入最后一个结局页，说明多结局解锁记录与存档都正确持久化。"),
    p("集成结果：五个页面共享同一个 GameSession 单例，单模块工程构建通过，22 个单元测试全部通过；在模拟器上从新局到结局的完整流程"
      "与重启恢复均验证成功，5 个结局均可到达。图 6.2 为重启后的封面与结局图鉴。"),
    fig("fig6_restore.png", 10.4),
])

# ------------------------------------------------------------------ 6.3 个人总结
fill_block(p73, [
    p("这次大作业我把题材定在了“二十四节气 + 老街小馆”：没有悬疑、没有科幻，只有一个年轻人回到老街、用一年时间学做时令菜、"
      "和奶奶、父亲、街坊相处的故事。因为前两次已经把规则引擎、会话层、存储层和页面框架打好底，这一次我主要重写剧情数据、"
      "条件与结局规则、界面文案和暖色插画，一天之内就做出了能完整通关、能存档读档、能通过 22 个单元测试的新版本。"),
    p("技术上收获最大的是“把主题映射到模型”：同一个 GameState，在侦探故事里 time 是调查分钟、trust 是证人信任；"
      "在这里 time 是已过天数、trust 是亲情、suspicion 是压力——换题材时只要重新设计这些数值的含义与阈值，引擎与页面几乎不用动。"
      "我也第一次把“压力”做成会强制结束游戏的全局代价：弦绷得太紧，店就撑不住，这比单纯的分数惩罚更有叙事感。"),
    p("如果还有时间，我想继续完善的地方：加一段温柔的背景音乐与灶火音效；把菜谱做成可翻阅的图鉴，让玩家能真的“照着做一次”；"
      "增加几位常客的支线小故事；支持多存档位与分享“我的四时食记”；并补齐横屏与无障碍适配。"),
])

# ------------------------------------------------------------------ 表格加宽、页脚页码
def widen_table(t, widths_cm):
    tbl = t._tbl
    tblPr = tbl.tblPr
    total = sum(int(w * 566.929) for w in widths_cm)
    tblW = tblPr.find(qn("w:tblW"))
    if tblW is None:
        tblW = OxmlElement("w:tblW")
        tblPr.append(tblW)
    tblW.set(qn("w:w"), str(total))
    tblW.set(qn("w:type"), "dxa")
    layout = tblPr.find(qn("w:tblLayout"))
    if layout is not None:
        layout.set(qn("w:type"), "fixed")
    gcs = tbl.tblGrid.findall(qn("w:gridCol"))
    for gc, w in zip(gcs, widths_cm):
        gc.set(qn("w:w"), str(int(w * 566.929)))
    for tr in tbl.tr_lst:
        cols = tr.tc_lst
        for i, tc in enumerate(cols):
            tcPr = tc.get_or_add_tcPr()
            tcW = tcPr.find(qn("w:tcW"))
            if tcW is None:
                tcW = OxmlElement("w:tcW")
                tcPr.insert(0, tcW)
            tcW.set(qn("w:w"), str(int(widths_cm[i] * 566.929)))
            tcW.set(qn("w:type"), "dxa")


widen_table(table21, [3.3, 4.9, 4.4, 1.8])
widen_table(table31, [2.3, 5.1, 3.5, 3.5])
widen_table(table32, [3.7, 3.3, 3.3, 4.1])
widen_table(table41, [1.9, 7.0, 5.5])
widen_table(table51, [1.3, 4.5, 4.4, 4.2])


def fix_page_number_footer():
    seen = set()
    for sec in doc.sections:
        ftr = sec.footer
        el = ftr._element
        if id(el) in seen:
            continue
        seen.add(id(el))
        if el.findall(".//" + qn("w:instrText")):
            for child in list(el):
                el.remove(child)
            pp = el.add_p()
            pPr = pp.get_or_add_pPr()
            jc = OxmlElement("w:jc")
            jc.set(qn("w:val"), "center")
            pPr.append(jc)

            def add_run(kind=None, text=None):
                r = OxmlElement("w:r")
                rPr = OxmlElement("w:rPr")
                sz = OxmlElement("w:sz")
                sz.set(qn("w:val"), "21")
                rPr.append(sz)
                r.append(rPr)
                if kind in ("begin", "separate", "end"):
                    fc = OxmlElement("w:fldChar")
                    fc.set(qn("w:fldCharType"), kind)
                    r.append(fc)
                elif kind == "instr":
                    it = OxmlElement("w:instrText")
                    it.set("{http://www.w3.org/XML/1998/namespace}space", "preserve")
                    it.text = " PAGE "
                    r.append(it)
                else:
                    tt = OxmlElement("w:t")
                    tt.text = text
                    r.append(tt)
                pp.append(r)

            add_run("begin")
            add_run("instr")
            add_run("separate")
            add_run(text="1")
            add_run("end")


fix_page_number_footer()


def fix_table_headers():
    """表头不再跨页重复；数据表的表头与首行保持在同一页，行内不允许断开。"""
    for ti, t in enumerate(doc.tables):
        for tr in t._tbl.tr_lst:
            trPr = tr.find(qn('w:trPr'))
            if trPr is not None:
                th = trPr.find(qn('w:tblHeader'))
                if th is not None:
                    trPr.remove(th)
                if ti >= 4 and trPr.find(qn('w:cantSplit')) is None:
                    trPr.append(OxmlElement('w:cantSplit'))
        if ti in (4, 5, 6, 7, 9):
            # 较短的数据表整表保持在同一页
            for row in t.rows[:-1]:
                for c in row.cells:
                    for para in c.paragraphs:
                        para.paragraph_format.keep_with_next = True


fix_table_headers()


def find_caption_element(tbl_el):
    e = tbl_el.getprevious()
    while e is not None:
        if e.tag == qn('w:p'):
            txt = ''.join(x.text or '' for x in e.iter(qn('w:t')))
            if txt.strip().startswith('表'):
                return e
        e = e.getprevious()
    return None


def split_table_with_continuation(table, last_row_index, cont_caption):
    """把跨页的表格在 last_row_index 处拆成两张，第二次出现加上“续表”题注与表头。"""
    tbl = table._tbl
    rows = list(tbl.tr_lst)
    if last_row_index >= len(rows) - 1:
        return
    t2 = copy.deepcopy(tbl)
    rows2 = list(t2.tr_lst)
    for tr in rows[last_row_index + 1:]:
        tbl.remove(tr)
    for tr in rows2[1:last_row_index + 1]:
        t2.remove(tr)

    cap_el = find_caption_element(tbl)
    new_cap = copy.deepcopy(cap_el)
    cap_runs = new_cap.findall(qn('w:r'))
    for r in cap_runs[1:]:
        new_cap.remove(r)
    if cap_runs:
        ts = cap_runs[0].findall(qn('w:t'))
        if ts:
            ts[0].text = cont_caption
    pPr = new_cap.find(qn('w:pPr'))
    if pPr is None:
        pPr = OxmlElement('w:pPr')
        new_cap.insert(0, pPr)
    if pPr.find(qn('w:pageBreakBefore')) is None:
        pPr.insert(0, OxmlElement('w:pageBreakBefore'))

    tbl.addnext(new_cap)
    new_cap.addnext(t2)

    # 续表表头与首行保持同页
    first_row = t2.tr_lst[0]
    for tc in first_row.tc_lst:
        for para in tc.iter(qn('w:p')):
            pPr2 = para.find(qn('w:pPr'))
            if pPr2 is None:
                pPr2 = OxmlElement('w:pPr')
                para.insert(0, pPr2)
            if pPr2.find(qn('w:keepNext')) is None:
                pPr2.append(OxmlElement('w:keepNext'))


# 表 4.1 原在第 4 个数据行后自然换页：拆成 表 4.1 + 续表 4.1
split_table_with_continuation(table41, 4, '续表 4.1  本人Git提交记录')

doc.save(OUT)
print("saved", OUT)
