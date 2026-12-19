import { router } from '@kit.ArkUI';
import { common } from '@kit.AbilityKit';
import { GameSession } from '../game/GameSession';
import { initSession } from '../data/AppSession';
import { GameEngine } from '../game/GameEngine';
import { Palette } from '../theme/Theme';
import { StatCard } from '../components/StatCard';

/**
 * 封面页：继续营业 / 重新开张 / 结局图鉴 / 食记本
 */
@Entry
@Component
struct Index {
  @State hasSave: boolean = false;
  @State unlockedCount: number = 0;
  @State bestScore: number = 0;
  @State clueCount: number = 0;
  @State progressLine: string = '';
  @State finished: boolean = false;
  private session: GameSession | null = null;

  aboutToAppear(): void {
    this.session = initSession(getContext(this) as common.UIAbilityContext);
    this.refresh();
  }

  onPageShow(): void {
    this.refresh();
  }

  private async refresh(): Promise<void> {
    if (this.session === null) {
      return;
    }
    await this.session.boot();
    this.hasSave = this.session.hasSave;
    this.unlockedCount = this.session.unlocked.length;
    this.bestScore = this.session.bestScore;
    this.clueCount = this.session.state.clues.length;
    this.finished = this.session.hasSave && this.session.state.endingId !== '';
    if (this.session.hasSave) {
      if (this.finished) {
        const ending = GameEngine.ending(this.session.state.endingId);
        this.progressLine = '今年营业结束 · ' + (ending !== undefined ? ending.title : '');
      } else {
        const sc = GameEngine.scene(this.session.state.currentSceneId);
        this.progressLine = sc.chapter + ' · ' + sc.location + ' · 已过 ' + this.session.state.time + ' 天';
      }
    } else {
      this.progressLine = '小馆的门还没有打开';
    }
  }

  private openSave(): void {
    if (this.finished) {
      router.pushUrl({ url: 'pages/EndingPage' });
    } else {
      router.pushUrl({ url: 'pages/StoryPage' });
    }
  }

  private async startNew(): Promise<void> {
    if (this.session === null) {
      return;
    }
    await this.session.startNew();
    router.pushUrl({ url: 'pages/StoryPage' });
  }

  private confirmNewGame(): void {
    if (!this.hasSave) {
      this.startNew();
      return;
    }
    AlertDialog.show({
      title: '重新开张',
      message: '当前进度将被覆盖，确定要重新开始吗？',
      primaryButton: {
        value: '取消',
        action: () => {
        }
      },
      secondaryButton: {
        value: '重新开始',
        fontColor: Palette.GOLD,
        action: () => {
          this.startNew();
        }
      }
    });
  }

  build() {
    Stack() {
      Image($r('app.media.cover'))
        .width('100%')
        .height('100%')
        .objectFit(ImageFit.Cover)
      Column()
        .width('100%')
        .height('100%')
        .linearGradient({
          angle: 180,
          colors: [
            ['#000B1220', 0.05],
            ['#660B1220', 0.55],
            ['#F20B1220', 0.95]
          ]
        })

      Column() {
        Row() {
          Text('二十四节气 · 小馆经营 · 多分支')
            .fontSize(12)
            .fontColor(Palette.GOLD_SOFT)
            .letterSpacing(1)
        }
        .padding({ left: 12, right: 12, top: 6, bottom: 6 })
        .border({ width: 1, color: Palette.GOLD_DIM })
        .borderRadius(20)
        .margin({ top: 44 })

        Text('四时食记')
          .fontSize(52)
          .fontWeight(FontWeight.Bold)
          .fontColor('#F3E7CF')
          .letterSpacing(8)
          .margin({ top: 18 })
        Text('FOUR SEASONS KITCHEN')
          .fontSize(12)
          .fontColor(Palette.MUTED)
          .letterSpacing(5)
          .margin({ top: 8 })
        Text('立春的锅还热着，\n老街的灯等你回去。')
          .fontSize(15)
          .fontColor(Palette.TEXT)
          .lineHeight(26)
          .textAlign(TextAlign.Center)
          .margin({ top: 20 })

        Blank()

        Row({ space: 10 }) {
          StatCard({ label: '已解锁结局', value: this.unlockedCount + ' / 5' })
          StatCard({ label: '最佳口碑分', value: this.bestScore > 0 ? String(this.bestScore) : '—' })
          StatCard({ label: '已学食记', value: this.clueCount + ' / 6' })
        }
        .width('100%')

        if (this.hasSave) {
          Button() {
            Column() {
              Text('继续营业')
                .fontSize(18)
                .fontWeight(FontWeight.Bold)
                .fontColor('#1A1206')
              Text(this.progressLine)
                .fontSize(12)
                .fontColor('#5B4310')
                .margin({ top: 2 })
            }
          }
          .width('100%')
          .height(64)
          .backgroundColor(Palette.GOLD)
          .borderRadius(16)
          .margin({ top: 18 })
          .onClick(() => {
            this.openSave();
          })

          Button('重新开张')
            .width('100%')
            .height(50)
            .fontSize(17)
            .fontColor(Palette.TEXT)
            .backgroundColor(Palette.CARD)
            .borderRadius(14)
            .border({ width: 1, color: Palette.LINE })
            .margin({ top: 12 })
            .onClick(() => {
              this.confirmNewGame();
            })
        } else {
          Button() {
            Column() {
              Text('重新开张')
                .fontSize(18)
                .fontWeight(FontWeight.Bold)
                .fontColor('#1A1206')
              Text('老灶的火不等人')
                .fontSize(12)
                .fontColor('#5B4310')
                .margin({ top: 2 })
            }
          }
          .width('100%')
          .height(64)
          .backgroundColor(Palette.GOLD)
          .borderRadius(16)
          .margin({ top: 18 })
          .onClick(() => {
            this.confirmNewGame();
          })
        }

        Row({ space: 12 }) {
          Button('结局图鉴')
            .layoutWeight(1)
            .height(46)
            .fontSize(15)
            .fontColor(Palette.GOLD_SOFT)
            .backgroundColor(Palette.CARD)
            .borderRadius(14)
            .border({ width: 1, color: Palette.LINE })
            .onClick(() => {
              router.pushUrl({ url: 'pages/EndingsPage' });
            })
          Button('食记本')
            .layoutWeight(1)
            .height(46)
            .fontSize(15)
            .fontColor(Palette.GOLD_SOFT)
            .backgroundColor(Palette.CARD)
            .borderRadius(14)
            .border({ width: 1, color: Palette.LINE })
            .onClick(() => {
              router.pushUrl({ url: 'pages/CluesPage' });
            })
        }
        .width('100%')
        .margin({ top: 12 })

        Text('胡恺 · 20240313226 · 移动应用开发基础')
          .fontSize(11)
          .fontColor(Palette.MUTED)
          .margin({ top: 16, bottom: 18 })
      }
      .width('100%')
      .height('100%')
      .padding({ left: 24, right: 24 })
      .alignItems(HorizontalAlign.Center)
    }
    .width('100%')
    .height('100%')
    .backgroundColor(Palette.BG)
  }
}
