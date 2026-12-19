/** 场景图片映射：$r 只能使用字面量，所以集中在这里用 switch 分发 */
export function artOf(name: string): Resource {
  switch (name) {
    case 'shop':
      return $r('app.media.img_shop');
    case 'kitchen':
      return $r('app.media.img_kitchen');
    case 'market':
      return $r('app.media.img_market');
    case 'table':
      return $r('app.media.img_table');
    case 'home':
      return $r('app.media.img_home');
    case 'street':
      return $r('app.media.img_street');
    case 'lantern':
      return $r('app.media.img_lantern');
    case 'ending_true':
      return $r('app.media.img_ending_true');
    case 'ending_shop':
      return $r('app.media.img_ending_shop');
    case 'ending_famous':
      return $r('app.media.img_ending_famous');
    case 'ending_away':
      return $r('app.media.img_ending_away');
    case 'ending_close':
      return $r('app.media.img_ending_close');
    default:
      return $r('app.media.cover');
  }
}
