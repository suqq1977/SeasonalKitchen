import { router } from '@kit.ArkUI';
import { common } from '@kit.AbilityKit';
import { Clue } from '../game/GameTypes';
import { CLUES } from '../game/Story';
import { GameSession } from '../game/GameSession';
import { initSession } from '../data/AppSession';
import { Palette } from '../theme/Theme';
import { ClueCard } from '../components/ClueCard';

/**
 * 食记本：按当前存档展示已收录 / 未收录的四季食记
 */
@Entry
@Component
struct CluesPage {
  @State found: string[] = [];
  private session: GameSession | null = null;

  aboutToAppear(): void {
    this.session = initSession(getContext(this) as common.UIAbilityContext);
    this.load();
  }

  private async load(): Promise<void> {
    if (this.session === null) {
      return;
    }
    await this.session.boot();
    this.found = this.session.state.clues.slice();
  }

  build() {
    Column() {
      Row() {
        Text('‹ 返回')
          .fontSize(15)
          .fontColor(Palette.MUTED)
          .onClick(() => {
            router.back();
          })
        Blank()
        Text('食记本')
          .fontSize(16)
          .fontColor(Palette.GOLD_SOFT)
          .letterSpacing(2)
        Blank()
        Text('　　')
          .fontSize(15)
      }
      .width('100%')
      .padding({ left: 20, right: 20, top: 14, bottom: 6 })

      Row() {
        Text(this.found.length + ' / ' + CLUES.length)
          .fontSize(30)
          .fontWeight(FontWeight.Bold)
          .fontColor(Palette.GOLD_SOFT)
        Text('道食记已收录')
          .fontSize(13)
          .fontColor(Palette.MUTED)
          .margin({ left: 10, bottom: 4 })
      }
      .width('100%')
      .padding({ left: 20, top: 14, bottom: 4 })
      .alignItems(VerticalAlign.Bottom)

      Text('食记来自每一次动手与选择，没学会的时令菜可以换一条分支再试一遍。')
        .fontSize(12)
        .fontColor(Palette.MUTED)
        .lineHeight(20)
        .padding({ left: 20, right: 20, top: 6, bottom: 14 })

      Scroll() {
        Column({ space: 10 }) {
          ForEach(CLUES, (item: Clue) => {
            ClueCard({
              index: CLUES.indexOf(item),
              name: item.name,
              desc: item.desc,
              where: item.where,
              found: this.found.indexOf(item.id) >= 0
            })
          }, (item: Clue) => item.id + (this.found.indexOf(item.id) >= 0 ? ':f' : ':l'))
        }
        .padding({ left: 20, right: 20, bottom: 30 })
      }
      .layoutWeight(1)
      .scrollBar(BarState.Off)
    }
    .width('100%')
    .height('100%')
    .backgroundColor(Palette.BG)
  }
}
