import { router } from '@kit.ArkUI';
import { common } from '@kit.AbilityKit';
import { Ending, GameState } from '../game/GameTypes';
import { GameEngine } from '../game/GameEngine';
import { GameSession } from '../game/GameSession';
import { CLUES } from '../game/Story';
import { initSession } from '../data/AppSession';
import { Palette } from '../theme/Theme';
import { artOf } from '../theme/Art';
import { StatCard } from '../components/StatCard';

/**
 * 结局页：展示结局、这一年的记录与后续入口
 */
@Entry
@Component
struct EndingPage {
  @State ending: Ending | null = null;
  @State state: GameState = GameEngine.newGame();
  @State score: number = 0;
  @State rank: string = '';
  @State unlockedCount: number = 0;
  @State clueNames: string[] = [];
  private session: GameSession | null = null;

  aboutToAppear(): void {
    this.session = initSession(getContext(this) as common.UIAbilityContext);
    this.state = this.session.state;
    const e = GameEngine.endingOf(this.state);
    this.ending = e === undefined ? null : e;
    this.score = GameEngine.computeScore(this.state);
    this.rank = this.rankOf(this.score);
    this.unlockedCount = this.session.unlocked.length;
    const names: string[] = [];
    for (const id of this.state.clues) {
      const c = GameEngine.clue(id);
      if (c !== undefined) {
        names.push(c.name);
      }
    }
    this.clueNames = names;
  }

  private rankOf(score: number): string {
    if (score >= 260) {
      return '传奇掌柜';
    }
    if (score >= 210) {
      return '金牌掌柜';
    }
    if (score >= 160) {
      return '学徒掌柜';
    }
    return '新伙计';
  }

  private async again(): Promise<void> {
    if (this.session === null) {
      return;
    }
    await this.session.startNew();
    router.replaceUrl({ url: 'pages/StoryPage' });
  }

  build() {
    Scroll() {
      Column() {
        if (this.ending !== null) {
          Stack({ alignContent: Alignment.BottomStart }) {
            Image(artOf(this.ending.image))
              .width('100%')
              .height(240)
              .objectFit(ImageFit.Cover)
              .borderRadius(20)
            Column() {
              Text(this.ending.kind + '结局')
                .fontSize(13)
                .fontColor(Palette.GOLD_SOFT)
                .letterSpacing(2)
            }
            .padding({ left: 18, right: 18, top: 40, bottom: 14 })
            .width('100%')
            .linearGradient({
              angle: 180,
              colors: [['#00000000', 0.1], ['#F20B1220', 1.0]]
            })
            .borderRadius({ bottomLeft: 20, bottomRight: 20 })
          }
          .width('100%')

          Text(this.ending.title)
            .fontSize(30)
            .fontWeight(FontWeight.Bold)
            .fontColor(Palette.GOLD_SOFT)
            .letterSpacing(2)
            .margin({ top: 18 })
            .width('100%')

          Text(this.ending.desc)
            .fontSize(15)
            .fontColor(Palette.MUTED)
            .lineHeight(24)
            .margin({ top: 8 })
            .width('100%')

          Text('这一年的记录')
            .fontSize(12)
            .fontColor(Palette.MUTED)
            .letterSpacing(2)
            .margin({ top: 24, bottom: 8 })
            .width('100%')

          Row({ space: 10 }) {
            StatCard({ label: '口碑分', value: String(this.score), valueSize: 18 })
            StatCard({ label: '已过', value: this.state.time + ' 天', valueSize: 18 })
            StatCard({ label: '结局图鉴', value: this.unlockedCount + ' / 5', valueSize: 18 })
          }
          .width('100%')

          Row({ space: 10 }) {
            StatCard({ label: '亲情', value: String(this.state.trust), valueSize: 18 })
            StatCard({ label: '压力', value: String(this.state.suspicion), valueSize: 18 })
            StatCard({ label: '掌柜评级', value: this.rank, valueSize: 18 })
          }
          .width('100%')
          .margin({ top: 10 })

          Column() {
            Row() {
              Text('四季食记')
                .fontSize(14)
                .fontColor(Palette.GOLD_SOFT)
              Blank()
              Text(this.state.clues.length + ' / ' + CLUES.length)
                .fontSize(12)
                .fontColor(Palette.MUTED)
            }
            .width('100%')

            Text(this.clueNames.length > 0 ? this.clueNames.join(' · ') : '这一年，你没能记下太多味道。')
              .fontSize(13)
              .fontColor(Palette.MUTED)
              .lineHeight(22)
              .margin({ top: 8 })
              .width('100%')
          }
          .width('100%')
          .padding(16)
          .backgroundColor(Palette.CARD)
          .borderRadius(16)
          .border({ width: 1, color: Palette.LINE })
          .margin({ top: 16 })
          .alignItems(HorizontalAlign.Start)

          Button('再开一家')
            .width('100%')
            .height(54)
            .fontSize(17)
            .fontWeight(FontWeight.Bold)
            .fontColor('#1A1206')
            .backgroundColor(Palette.GOLD)
            .borderRadius(16)
            .margin({ top: 22 })
            .onClick(() => {
              this.again();
            })

          Row({ space: 12 }) {
            Button('结局图鉴')
              .layoutWeight(1)
              .height(48)
              .fontSize(15)
              .fontColor(Palette.GOLD_SOFT)
              .backgroundColor(Palette.CARD)
              .borderRadius(14)
              .border({ width: 1, color: Palette.LINE })
              .onClick(() => {
                router.pushUrl({ url: 'pages/EndingsPage' });
              })
            Button('返回封面')
              .layoutWeight(1)
              .height(48)
              .fontSize(15)
              .fontColor(Palette.GOLD_SOFT)
              .backgroundColor(Palette.CARD)
              .borderRadius(14)
              .border({ width: 1, color: Palette.LINE })
              .onClick(() => {
                router.replaceUrl({ url: 'pages/Index' });
              })
          }
          .width('100%')
          .margin({ top: 12, bottom: 28 })
        } else {
          Text('还没有可展示的记录')
            .fontSize(18)
            .fontColor(Palette.TEXT)
            .margin({ top: 180 })
          Button('返回封面')
            .height(48)
            .fontSize(15)
            .fontColor(Palette.GOLD_SOFT)
            .backgroundColor(Palette.CARD)
            .borderRadius(14)
            .margin({ top: 16 })
            .onClick(() => {
              router.replaceUrl({ url: 'pages/Index' });
            })
        }
      }
      .width('100%')
      .padding({ left: 20, right: 20, top: 24 })
      .alignItems(HorizontalAlign.Start)
    }
    .width('100%')
    .height('100%')
    .backgroundColor(Palette.BG)
  }
}
