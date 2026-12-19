import { promptAction, router } from '@kit.ArkUI';
import { common } from '@kit.AbilityKit';
import { GameState, Scene } from '../game/GameTypes';
import { ChoiceView, GameEngine } from '../game/GameEngine';
import { CLUES } from '../game/Story';
import { GameSession } from '../game/GameSession';
import { initSession } from '../data/AppSession';
import { Palette } from '../theme/Theme';
import { artOf } from '../theme/Art';
import { ChoiceCard } from '../components/ChoiceCard';
import { ClueCard } from '../components/ClueCard';
import { Clue } from '../game/GameTypes';

/**
 * 剧情页：展示场景、由状态决定的附加段落、选项与食记本。
 * 每次选择后自动存档；进入终局时跳转到结局页。
 */
@Entry
@Component
struct StoryPage {
  @State state: GameState = GameEngine.newGame();
  @State scene: Scene = GameEngine.scene('start');
  @State views: ChoiceView[] = [];
  @State variants: string[] = [];
  @State showClues: boolean = false;
  @State tip: string = '';
  @State tipVisible: boolean = false;
  private session: GameSession | null = null;
  private scroller: Scroller = new Scroller();

  aboutToAppear(): void {
    this.session = initSession(getContext(this) as common.UIAbilityContext);
    if (this.session.state.currentSceneId === '') {
      this.session.state = GameEngine.newGame();
    }
    this.sync();
  }

  private sync(): void {
    if (this.session === null) {
      return;
    }
    const s = this.session.state;
    this.state = s;
    this.scene = GameEngine.sceneOf(s);
    this.views = GameEngine.choiceViews(s);
    this.variants = GameEngine.variantTexts(s);
  }

  private async choose(choiceId: string): Promise<void> {
    if (this.session === null) {
      return;
    }
    const before = this.session.state.clues.length;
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
    }
  }

  @Builder
  clueSheet() {
    Column() {
      Row() {
        Text('食记本')
          .fontSize(20)
          .fontWeight(FontWeight.Bold)
          .fontColor(Palette.GOLD_SOFT)
        Blank()
        Text(this.state.clues.length + ' / ' + CLUES.length)
          .fontSize(14)
          .fontColor(Palette.MUTED)
      }
      .width('100%')
      .padding({ left: 20, right: 20, top: 16, bottom: 12 })

      Scroll() {
        Column({ space: 10 }) {
          ForEach(CLUES, (item: Clue) => {
            ClueCard({
              index: CLUES.indexOf(item),
              name: item.name,
              desc: item.desc,
              where: item.where,
              found: this.state.hasClue(item.id)
            })
          }, (item: Clue) => item.id)
        }
        .padding({ left: 16, right: 16, bottom: 24 })
      }
      .layoutWeight(1)
    }
    .width('100%')
    .height('100%')
    .backgroundColor(Palette.BG)
  }

  build() {
    Column() {
      // 顶部栏
      Row() {
        Text('‹ 封面')
          .fontSize(15)
          .fontColor(Palette.MUTED)
          .onClick(() => {
            router.back();
          })
        Blank()
        Text(this.scene.chapter)
          .fontSize(13)
          .fontColor(Palette.GOLD_SOFT)
          .letterSpacing(2)
        Blank()
        Text('已过 ' + this.state.time + ' 天')
          .fontSize(11)
          .fontColor(Palette.MUTED)
          .padding({ left: 8, right: 8, top: 4, bottom: 4 })
          .border({ width: 1, color: Palette.LINE })
          .borderRadius(10)
      }
      .width('100%')
      .padding({ left: 20, right: 16, top: 12, bottom: 8 })

      Scroll(this.scroller) {
        Column() {
          // 场景插画
          Stack({ alignContent: Alignment.BottomStart }) {
            Image(artOf(this.scene.image))
              .width('100%')
              .height(200)
              .objectFit(ImageFit.Cover)
              .borderRadius(18)
            Column() {
              Text(this.scene.location)
                .fontSize(12)
                .fontColor(Palette.GOLD_SOFT)
                .letterSpacing(1)
            }
            .width('100%')
            .padding({ left: 16, right: 16, top: 30, bottom: 12 })
            .linearGradient({
              angle: 180,
              colors: [['#00000000', 0.0], ['#E60B1220', 1.0]]
            })
            .borderRadius({ bottomLeft: 18, bottomRight: 18 })
          }
          .width('100%')

          Text(this.scene.title)
            .fontSize(24)
            .fontWeight(FontWeight.Bold)
            .fontColor(Palette.GOLD_SOFT)
            .margin({ top: 16 })
            .width('100%')

          Text(this.scene.text)
            .fontSize(16)
            .fontColor(Palette.TEXT)
            .lineHeight(28)
            .margin({ top: 10 })
            .width('100%')

          ForEach(this.variants, (line: string) => {
            Text(line)
              .fontSize(15)
              .fontColor(Palette.GOLD_SOFT)
              .lineHeight(26)
              .margin({ top: 8 })
              .padding({ left: 12 })
              .border({ width: { left: 2 }, color: Palette.GOLD_DIM })
              .width('100%')
          })

          if (this.tipVisible) {
            Text(this.tip)
              .fontSize(12)
              .fontColor(Palette.GREEN)
              .margin({ top: 10 })
              .width('100%')
          }

          Text('你的选择')
            .fontSize(12)
            .fontColor(Palette.MUTED)
            .letterSpacing(2)
            .margin({ top: 22, bottom: 8 })
            .width('100%')

          Column({ space: 10 }) {
            ForEach(this.views, (view: ChoiceView) => {
              ChoiceCard({
                index: view.index,
                text: view.choice.text,
                locked: view.locked,
                reason: view.reason,
                onTap: () => {
                  this.choose(view.choice.id);
                }
              })
            }, (view: ChoiceView) => this.scene.id + ':' + view.choice.id)
          }
          .width('100%')

          Text('选择会被写进食记本，离开后可以从封面继续营业。')
            .fontSize(11)
            .fontColor(Palette.LINE)
            .margin({ top: 16, bottom: 20 })
            .width('100%')
        }
        .padding({ left: 20, right: 20 })
        .width('100%')
      }
      .layoutWeight(1)
      .scrollBar(BarState.Off)

      // 底部栏
      Row() {
        Row() {
          Text('食记本')
            .fontSize(15)
            .fontColor(Palette.GOLD_SOFT)
          Text(this.state.clues.length + ' / ' + CLUES.length)
            .fontSize(13)
            .fontColor(Palette.MUTED)
            .margin({ left: 8 })
        }
        .padding({ left: 16, right: 16, top: 12, bottom: 12 })
        .backgroundColor(Palette.CARD)
        .borderRadius(14)
        .border({ width: 1, color: Palette.LINE })
        .onClick(() => {
          this.showClues = true;
        })
        .bindSheet($$this.showClues, this.clueSheet(), {
          height: SheetSize.LARGE,
          backgroundColor: Palette.BG,
          dragBar: true
        })

        Blank()

        Text('亲情 ' + this.state.trust)
          .fontSize(12)
          .fontColor(this.state.trust >= 30 ? Palette.GREEN : Palette.DANGER)
        Text('压力 ' + this.state.suspicion)
          .fontSize(12)
          .fontColor(Palette.MUTED)
          .margin({ left: 12 })
      }
      .width('100%')
      .padding({ left: 20, right: 20, top: 10, bottom: 14 })
    }
    .width('100%')
    .height('100%')
    .backgroundColor(Palette.BG)
  }
}
