import { Palette } from '../theme/Theme';

/** 剧情选项卡片：锁定选项会给出原因，不可点击 */
@Component
export struct ChoiceCard {
  @Prop index: number = 0;
  @Prop text: string = '';
  @Prop locked: boolean = false;
  @Prop reason: string = '';
  onTap: () => void = () => {
  };

  build() {
    Column() {
      Row() {
        Text((this.index + 1).toString())
          .fontSize(13)
          .fontWeight(FontWeight.Bold)
          .fontColor(this.locked ? Palette.MUTED : '#1A1206')
          .textAlign(TextAlign.Center)
          .width(24)
          .height(24)
          .borderRadius(12)
          .backgroundColor(this.locked ? Palette.LINE : Palette.GOLD)
        Text(this.text)
          .fontSize(16)
          .fontColor(this.locked ? Palette.MUTED : Palette.TEXT)
          .margin({ left: 12 })
          .layoutWeight(1)
        if (this.locked) {
          Text('未解锁')
            .fontSize(11)
            .fontColor(Palette.GOLD_DIM)
            .border({ width: 1, color: Palette.GOLD_DIM })
            .borderRadius(8)
            .padding({ left: 6, right: 6, top: 2, bottom: 2 })
        } else {
          Text('›')
            .fontSize(22)
            .fontColor(Palette.GOLD)
        }
      }
      .width('100%')
      .alignItems(VerticalAlign.Center)

      if (this.locked) {
        Text(this.reason)
          .fontSize(12)
          .fontColor(Palette.GOLD_DIM)
          .width('100%')
          .margin({ top: 8, left: 36 })
      }
    }
    .width('100%')
    .padding({ left: 14, right: 14, top: 14, bottom: 14 })
    .backgroundColor(this.locked ? Palette.BG2 : Palette.CARD)
    .borderRadius(14)
    .border({ width: 1, color: this.locked ? Palette.LINE : Palette.CARD2 })
    .onClick(() => {
      if (!this.locked) {
        this.onTap();
      }
    })
  }
}
