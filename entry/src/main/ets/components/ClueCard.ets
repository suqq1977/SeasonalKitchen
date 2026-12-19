import { Palette } from '../theme/Theme';

/** 线索卡片：已发现显示内容，未发现只显示获取途径 */
@Component
export struct ClueCard {
  @Prop index: number = 0;
  @Prop name: string = '';
  @Prop desc: string = '';
  @Prop where: string = '';
  @Prop found: boolean = false;

  build() {
    Row() {
      Text((this.index + 1).toString())
        .fontSize(14)
        .fontWeight(FontWeight.Bold)
        .fontColor(this.found ? '#1A1206' : Palette.MUTED)
        .textAlign(TextAlign.Center)
        .width(30)
        .height(30)
        .borderRadius(15)
        .backgroundColor(this.found ? Palette.GOLD : Palette.LINE)
      Column() {
        Row() {
          Text(this.found ? this.name : '还没学会的食记')
            .fontSize(15)
            .fontWeight(FontWeight.Medium)
            .fontColor(this.found ? Palette.TEXT : Palette.MUTED)
          if (this.found) {
            Text('已收录')
              .fontSize(10)
              .fontColor(Palette.GREEN)
              .margin({ left: 8 })
          }
        }
        .width('100%')

        Text(this.found ? this.desc : ('所在位置：' + this.where))
          .fontSize(13)
          .fontColor(this.found ? Palette.MUTED : Palette.GOLD_DIM)
          .lineHeight(20)
          .margin({ top: 6 })
          .width('100%')
      }
      .layoutWeight(1)
      .margin({ left: 12 })
      .alignItems(HorizontalAlign.Start)
    }
    .width('100%')
    .padding(14)
    .backgroundColor(Palette.CARD)
    .borderRadius(14)
    .border({ width: 1, color: this.found ? Palette.CARD2 : Palette.LINE })
  }
}
