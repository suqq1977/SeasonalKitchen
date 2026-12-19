# 四时食记 Four Seasons Kitchen

> 移动应用开发基础 · 期末大作业（主题一：交互式剧情探索与多分支决策系统）

- **作者**：胡恺（24物联2，学号 20240313226）
- **GitHub 账号**：suqq1977
- **仓库地址**：https://github.com/suqq1977/SeasonalKitchen
- **开发环境**：DevEco Studio 5.0.5 Release，HarmonyOS SDK API 17（Compatible SDK 5.0.5(17)），Stage 模型，ArkTS / ArkUI
- **包名**：`com.example.seasonalkitchen`
- **工程目录**：`SeasonalKitchen/`（entry 单模块）
- **软件需求说明书**：[docs/软件需求说明书.md](docs/软件需求说明书.md)（Word 版：[docs/软件需求说明书.docx](docs/软件需求说明书.docx)）

---

## 一、作品简介

《四时食记》是一款**二十四节气经营叙事**的交互式剧情游戏。你辞掉城里的工作，回到老街接手奶奶开了四十年的“四时小馆”——
从立春的一锅春饼，到夏至的凉面、秋分的月饼、冬至的饺子，你在一年四季里学习时令菜、接待街坊与探店博主、
和父亲谈判、陪奶奶去医院复查，也在“守老灶还是换新灶”“接不接外卖”“要不要接受加盟”之间做出选择，最后在大寒的年夜饭桌上写下《四时食记》的最后一页。

- 4 个季节章节（春 / 夏 / 秋 / 冬）与序章、终章，**26 个场景（21 个可交互节点 + 5 个结局）**、**58 条选项（其中 7 条带解锁条件）**；
- 状态的五个维度：**已过天数、亲情、压力、食记（时令菜）、剧情标记**——选择改变它们，它们又决定：
  当前季节能做什么、哪些选项还没解锁、过年时能进入哪个结局；
- **6 道时令食记**：春饼、青团、夏至凉面、月饼、腊八粥、冬至饺子；
- **5 个结局**：圆满（四时食记）、未竟（小馆还在）、遗憾（流量来了）、未竟（他乡新灶）、悲剧（打烊）；
- **压力计时**：压力值达到 100 时，无论进行到哪一步都会进入“打烊”结局——弦绷得太紧，店就撑不住了；
- 每次选择自动存档，强制结束应用后可从封面“继续营业”恢复；另存结局图鉴与最佳口碑分。

### 截图

| 封面 | 序章：立春 |
|---|---|
| ![](docs/screenshots/01_cover.jpg) | ![](docs/screenshots/02_start.jpg) |

| 四时食记本 | 一口老灶 |
|---|---|
| ![](docs/screenshots/03_spring_book.jpg) | ![](docs/screenshots/04_spring_stove.jpg) |

| 条件未满足的选项被锁定 | 青团 |
|---|---|
| ![](docs/screenshots/05_options_locked.jpg) | ![](docs/screenshots/06_qingtuan.jpg) |

| 三十张春饼 | 留不留这口灶 |
|---|---|
| ![](docs/screenshots/07_chunbing.jpg) | ![](docs/screenshots/08_stove_decision.jpg) |

| 父亲的条件 | 夏 · 夏至 |
|---|---|
| ![](docs/screenshots/09_dad.jpg) | ![](docs/screenshots/10_summer.jpg) |

| 夏至凉面 | 探店博主 |
|---|---|
| ![](docs/screenshots/11_summer_noodle.jpg) | ![](docs/screenshots/12_summer_blogger.jpg) |

| 外卖平台 | 加盟的人 |
|---|---|
| ![](docs/screenshots/13_summer_platform.jpg) | ![](docs/screenshots/14_autumn_investor.jpg) |

| 陪奶奶复查 | 冬 · 立冬 |
|---|---|
| ![](docs/screenshots/15_autumn_grandma.jpg) | ![](docs/screenshots/16_winter.jpg) |

| 腊八粥 | 冬至饺子 |
|---|---|
| ![](docs/screenshots/17_winter_laba.jpg) | ![](docs/screenshots/18_winter_dumpling.jpg) |

| 食记本面板（bindSheet） | 终章：大寒 · 年夜 |
|---|---|
| ![](docs/screenshots/19_clue_sheet.jpg) | ![](docs/screenshots/20_finale.jpg) |

| 圆满结局：四时食记 | 结局图鉴 |
|---|---|
| ![](docs/screenshots/21_ending_true.jpg) | ![](docs/screenshots/22_endings.jpg) |

| 食记本档案页 | 强制结束后重启：继续营业 |
|---|---|
| ![](docs/screenshots/23_archive.jpg) | ![](docs/screenshots/24_home.jpg) |

| 五个结局全部解锁：结局图鉴 5/5 | 五结局后重启：继续营业（5/5） |
|---|---|
| ![](docs/screenshots/25_endings_all.jpg) | ![](docs/screenshots/26_home_all.jpg) |

### 操作录屏

**完整录屏（含全部 5 个结局）**：[docs/demo_all_endings.mp4](docs/demo_all_endings.mp4)

- 时长 4 分 54 秒，真实模拟器操作录屏（1260×2720 采集，540×1166 输出，按真实节奏合成）。
- 依次演示 5 个结局：圆满「四时食记」→ 未竟「小馆还在」→ 遗憾「流量来了」→ 未竟「他乡新灶」→ 悲剧「打烊」，
  最后进入结局图鉴确认 5/5 全部解锁。
- 采集与合成脚本：`docs/tools/record_all_endings.py`、`docs/tools/encode_recording.py`。

**节选预览（GIF）**：

![demo](docs/demo.gif)

`docs/demo.gif` 为上述完整录屏的节选（129 帧，约 65 秒），由 DevEco Studio 的 Phone 模拟器实时画面逐帧采集生成。

---

## 二、功能与玩法

### 2.1 章节与分支

| 章节 | 主要节点 | 关键决定 |
|---|---|---|
| 序章 | 立春：小馆、后厨、菜市场 | 先翻食记 / 先看老灶 / 先去菜市场；与老周打照面 |
| 第一章 春 | 小馆（立春之后） | 做春饼、和奶奶做青团、决定老灶去留、和父亲谈租店 |
| 第二章 夏 | 小馆（夏至） | 学凉面、接待探店博主、和外卖平台谈合作 |
| 第三章 秋 | 小馆（秋分） | 学做月饼、见加盟投资人、陪奶奶去医院复查 |
| 第四章 冬 | 小馆（立冬） | 熬腊八粥、包冬至饺子、歇一天，或在年夜做最后决定 |
| 终章 | 大寒 · 年夜 | 留在老街 / 接受加盟 / 去大城市 / 盘店 |

### 2.2 状态与条件

- 条件类型：**clue / noClue / flag / noFlag / clueCount / trustMin / suspicionMin** 七类；
- 不满足条件的选项显示为“未解锁”并给出原因（`lockedHint`），不可点击（例如：没学会春饼不能做春饼、没凑齐春季两道菜不能入夏、
  食记不齐不能到终章；父亲/奶奶相关的剧情标记会影响后续可选内容）；
- 场景 `variants` 根据状态追加段落（例如留下老灶/换了新灶、接了探店视频、谈了加盟、陪奶奶复查，终章会追加不同旁白）；
- 结局判定：在终章选择“写下《四时食记》的最后一页”时，必须同时满足——学全六道食记、留下老灶（`old_stove`）、
  亲情 ≥ 20、压力 ≤ 70；否则只能进入“小馆还在”；
- 压力规则：压力值达到 **100** 时，下一次行动后直接进入“打烊”。

### 2.3 结局一览

| id | 类型 | 标题 | 触发条件 |
|---|---|---|---|
| true | 圆满 | 四时食记 | 六道食记 + 老灶 + 亲情 ≥ 20 + 压力 ≤ 70，且选择留在老街 |
| shop | 未竟 | 小馆还在 | 选择留在老街，但上述条件有缺 |
| famous | 遗憾 | 流量来了 | 接受投资，做连锁品牌 |
| away | 未竟 | 他乡新灶 | 去大城市学厨 |
| close | 悲剧 | 打烊 | 压力达到 100，或选择盘店 |

### 2.4 四季食记（6 道）

春饼手记（柜台抽屉的《四时食记》）、青团旧方（和奶奶做青团）、夏至凉面（夏至后厨）、
月饼木模（柜顶旧木模）、腊八粥方（立冬灶台）、冬至饺子（冬至前夜灯下）。

### 2.5 口碑分

```
口碑分 = 食记数 × 10
       + max(0, 150 − 已过天数)
       + floor(亲情 / 10) × 2
       + floor((100 − 压力) / 10)
       + 结局分（true = 50，shop / famous / away = 10，close 或未结束 = 0）
```

评级：≥240 传奇掌柜，≥190 金牌掌柜，≥150 学徒掌柜，其余为新伙计。最佳分数单独持久化。

### 2.6 数据持久化

基于 `@kit.ArkData` 的 `preferences`，存储名为 `seasonal_kitchen_store`，共三个键：

| Key | 内容 |
|---|---|
| `food_save_v1` | 当前 GameState 的 JSON（场景、食记、标记、已过天数、亲情、压力、历史、访问记录） |
| `food_endings_v1` | 已解锁结局 id 数组 |
| `food_best_v1` | 最佳口碑分 |

每次 `choose()` 之后立即 `put + flush`，因此强制结束应用再打开，封面会显示“继续营业”与断点信息；
若这一年已经结束，封面显示“今年营业结束 · 四时食记”，点击“继续营业”直接进入结局页。

---

## 三、工程结构

```
SeasonalKitchen/
├── AppScope/                          应用级配置与资源（app_name、图标等）
├── entry/
│   ├── src/main/ets/
│   │   ├── entryability/EntryAbility.ets      入口 UIAbility
│   │   ├── game/                              纯逻辑层（无 UI 依赖，可单测）
│   │   │   ├── GameTypes.ets                  数据模型：State / Scene / Choice / Effect / Condition 等
│   │   │   ├── Story.ets                      剧情数据：26 个场景、6 道食记、5 个结局
│   │   │   ├── GameEngine.ets                 规则引擎：条件判定、状态推进、压力规则、结局判定、计分、序列化
│   │   │   ├── GameSession.ets                会话层：自动存档、解锁图鉴、最佳分
│   │   │   └── GameStorage.ets                存储接口 + 内存实现（测试用）
│   │   ├── data/
│   │   │   ├── PreferencesStorage.ets         首选项持久化实现
│   │   │   └── AppSession.ets                 会话单例与初始化
│   │   ├── pages/
│   │   │   ├── Index.ets                      封面
│   │   │   ├── StoryPage.ets                  剧情页
│   │   │   ├── EndingPage.ets                 结局页
│   │   │   ├── EndingsPage.ets                结局图鉴
│   │   │   └── CluesPage.ets                  食记本
│   │   ├── components/                        ChoiceCard / ClueCard / StatCard
│   │   └── theme/                             Palette 配色、Art 图片映射
│   ├── src/main/resources/                    插画、颜色、页面路由
│   ├── src/test/                              Hypium 本地单元测试（22 个用例）
│   └── src/ohosTest/                          设备测试脚手架
├── docs/                                      截图、录屏、测试结果、报告与生成脚本
└── README.md
```

---

## 四、运行方法

### 4.1 DevEco Studio（推荐）

1. 用 **DevEco Studio 5.0.5** 打开 `SeasonalKitchen` 目录，等待 Sync 完成（首次会自动安装 `@ohos/hypium` 等依赖）；
2. 打开 **Device Manager**，启动一台 Phone 模拟器（HarmonyOS 5.0.5 / API 17，本作品在 1260×2720 的 Phone 模拟器上验证）；
3. 右上角运行配置选择 `entry`，点击 Run；应用安装后启动，从封面开始；
4. 数据恢复验证：运行中结束应用（或在终端执行 `hdc shell aa force-stop com.example.seasonalkitchen`），
   重新启动应用，封面出现“继续营业”与断点信息（或“今年营业结束”），点击即可回到上次场景/结局页。

### 4.2 命令行（可选）

```powershell
$env:DEVECO_SDK_HOME = "E:\huawei\DevEco Studio\sdk"
$env:JAVA_HOME = "E:\huawei\DevEco Studio\jbr"
hvigorw assembleHap --mode module -p product=default -p module=entry@default
hdc install entry/build/default/outputs/default/entry-default-unsigned.hap
hdc shell aa start -a EntryAbility -b com.example.seasonalkitchen
```

> 未配置签名时 hvigor 会跳过签名（生成 unsigned HAP），本机模拟器可直接安装该 HAP。

---

## 五、单元测试（Mock 打桩）

测试位于 `entry/src/test/LocalUnit.test.ets`，共 **22 个用例**，全部通过：

```powershell
hvigorw test --mode module -p module=entry@default -p product=default -p isLocalTest=true
```

```
class=GameEngineNormalTest         5 cases  all Success
class=GameEngineBoundaryTest       8 cases  all Success
class=GameEngineExceptionTest      4 cases  all Success
class=GameSessionMockTest          5 cases  all Success
Tests run: 22, Failure: 0, Error: 0, Pass: 22, Ignore: 0
```

测试覆盖：

- **正常**：新局初始状态、选择推进场景与天数、首次进入场景的 `onEnter` 效果、重复进入不重复生效、完整“四时食记”路径；
- **边界**：食记不足 6 道时终章被锁定、没有春饼方子不能做春饼、亲情 19/20 与压力 70/71 的结局阈值、缺少老灶时唤醒失败、
  其他最终抉择的结局映射、压力 99/100 的打烊边界、计分边界（时间 0/150/500 与结局分）、非法存档与非法结局 id 的清理；
- **异常**：选择不存在选项 → `CHOICE_NOT_FOUND`，选择被锁定选项 → `CHOICE_LOCKED`，未知场景 → `SCENE_NOT_FOUND`，结局页再选择 → `CHOICE_NOT_FOUND`；
- **Mock**：`MockStorage` 实现 `GameStorage`，记录读写次数并可注入写入失败；验证“存档 → 重新创建 Session → 恢复”、
  结局解锁与最佳分持久化、写入失败向上抛出、清档、损坏存档回退新游戏。

---

## 六、设计说明

- **纯逻辑与界面分离**：`game/` 目录不引用任何 UI / 系统能力，规则、条件、计分全部可直接单测；界面只负责调用 `GameSession` 并渲染状态。
- **不可变推进**：`GameEngine.choose()` 不修改入参，返回 `clone` 后的新状态；页面用新对象替换 `@State` 触发刷新。
- **条件外观统一**：`ChoiceView` 把“是否锁定 + 原因”一起交给界面，界面不重复写业务判断。
- **状态驱动文本**：`Scene.variants` 与 `flags` 让同一场景在不同进度下呈现不同描写，是“选择影响后续事件”的直接体现。
- **压力作为全局代价**：`suspicion`（界面显示为“压力”）既参与口碑分，也在 `choose()` 末尾触发“打烊”，让“把弦绷太紧”成为真实代价。
- **视觉**：暖色木作与灶火风格（`#14100C` 深木底、`#E8A24A` 灶火橙、红灯笼与暖黄窗光），封面、12 张场景/结局插画与图标均由脚本生成（Pillow），
  与剧情氛围一致；长文本可滚动，选项使用自定义 `ChoiceCard`，信息层级清晰。

---

## 七、作者与分工

本项目团队成员：**胡恺（20240313226）**，独立完成。数据建模、剧情设计、规则引擎、持久化、页面与组件、插画资源、单元测试、README 与报告均由 **胡恺（20240313226）** 完成。
