import { router } from '@kit.ArkUI';
import { common } from '@kit.AbilityKit';
import { Ending } from '../game/GameTypes';
import { ENDINGS } from '../game/Story';
import { GameSession } from '../game/GameSession';
import { initSession } from '../data/AppSession';
import { Palette } from '../theme/Theme';
import { artOf } from '../theme/Art';

/**
 * 结局图鉴：已解锁的结局显示标题与描述，未解锁的给出解锁提示
 */
@Entry
@Component
struct EndingsPage {
  @State unlocked: string[] = [];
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
    this.unlocked = this.session.unlocked.slice();
  }

  private isUnlocked(id: string): boolean {
    return this.unlocked.indexOf(id) >= 0;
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
        Text('结局图鉴')
          .fontSize(16)
          .fontColor(Palette.GOLD_SOFT)
          .letterSpacing(2)
        Blank()
        Text('　　')
          .fontSize(15)
      }
      .width('100%')
      .padding({ left: 20, right: 20, top: 14, bottom: 6 })

      Text(this.unlocked.length + ' / ' + ENDINGS.length)
        .fontSize(34)
        .fontWeight(FontWeight.Bold)
        .fontColor(Palette.GOLD_SOFT)
        .margin({ top: 14 })
      Text('已解锁的结局')
        .fontSize(12)
        .fontColor(Palette.MUTED)
        .margin({ top: 4, bottom: 18 })

      Grid() {
        ForEach(ENDINGS, (e: Ending) => {
          GridItem() {
            Column() {
              if (this.isUnlocked(e.id)) {
                Image(artOf(e.image))
                  .width('100%')
                  .height(86)
                  .objectFit(ImageFit.Cover)
                  .borderRadius(10)
                Text(e.kind)
                  .fontSize(11)
                  .fontColor(Palette.GREEN)
                  .margin({ top: 8 })
                Text(e.title)
                  .fontSize(16)
                  .fontWeight(FontWeight.Bold)
                  .fontColor(Palette.GOLD_SOFT)
                  .margin({ top: 4 })
                Text(e.desc)
                  .fontSize(11)
                  .fontColor(Palette.MUTED)
                  .lineHeight(17)
                  .margin({ top: 6 })
                  .maxLines(3)
                  .textOverflow({ overflow: TextOverflow.Ellipsis })
              } else {
                Text('？')
                  .fontSize(40)
                  .fontColor(Palette.LINE)
                  .margin({ top: 12 })
                Text('尚未解锁')
                  .fontSize(13)
                  .fontColor(Palette.MUTED)
                  .margin({ top: 6 })
                Text(e.hint)
                  .fontSize(11)
                  .fontColor(Palette.GOLD_DIM)
                  .lineHeight(17)
                  .margin({ top: 8 })
                  .maxLines(4)
                  .textOverflow({ overflow: TextOverflow.Ellipsis })
              }
            }
            .width('100%')
            .height('100%')
            .padding(12)
            .backgroundColor(Palette.CARD)
            .borderRadius(16)
            .border({ width: 1, color: this.isUnlocked(e.id) ? Palette.CARD2 : Palette.LINE })
            .alignItems(HorizontalAlign.Start)
          }
        }, (e: Ending) => e.id + (this.isUnlocked(e.id) ? ':on' : ':off'))
      }
      .columnsTemplate('1fr 1fr')
      .columnsGap(12)
      .rowsGap(12)
      .rowsTemplate('1fr 1fr 1fr')
      .layoutWeight(1)
      .width('100%')
      .padding({ left: 20, right: 20 })
    }
    .width('100%')
    .height('100%')
    .backgroundColor(Palette.BG)
  }
}
