import { Palette } from '../theme/Theme';

/** 数据小卡片：@Prop 保证数值随状态刷新 */
@Component
export struct StatCard {
  @Prop label: string = '';
  @Prop value: string = '';
  @Prop valueSize: number = 20;

  build() {
    Column() {
      Text(this.value)
        .fontSize(this.valueSize)
        .fontWeight(FontWeight.Bold)
        .fontColor(Palette.GOLD_SOFT)
      Text(this.label)
        .fontSize(11)
        .fontColor(Palette.MUTED)
        .margin({ top: 4 })
    }
    .layoutWeight(1)
    .padding({ top: 12, bottom: 12 })
    .backgroundColor(Palette.CARD)
    .borderRadius(14)
    .border({ width: 1, color: Palette.LINE })
  }
}
