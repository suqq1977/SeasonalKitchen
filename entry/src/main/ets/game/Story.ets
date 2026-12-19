import { Clue, Ending, Scene } from './GameTypes';

/** 四季食记：学会的时令菜 */
export const CLUES: Clue[] = [
  {
    id: 'chunbing',
    name: '春饼手记',
    desc: '烫面、擀饼、烙到半透，卷上豆芽与酱肉。奶奶写：面要烫，菜要脆，春天就得有个春天的样子。',
    where: '柜台抽屉里的《四时食记》'
  },
  {
    id: 'qingtuan',
    name: '青团旧方',
    desc: '艾草汁一点点揉进糯米粉，收口要匀，蒸出来绿得透亮才不发乌。',
    where: '和奶奶一起做青团'
  },
  {
    id: 'liangmian',
    name: '夏至凉面',
    desc: '面要过三遍井水，麻酱用温水慢慢澥开，最后撒一把黄瓜丝。',
    where: '夏至的后厨'
  },
  {
    id: 'mooncake',
    name: '月饼木模',
    desc: '旧木模上刻着“团圆”两个字；模子压出来的月饼，花纹才立得住。',
    where: '柜顶的旧木模'
  },
  {
    id: 'laba',
    name: '腊八粥方',
    desc: '红豆、莲子、桂圆、糯米，小火慢熬一下午，粥面结出一层亮亮的米油。',
    where: '立冬的灶台边'
  },
  {
    id: 'dumpling',
    name: '冬至饺子',
    desc: '中间厚、边上薄的饺子皮，一捏一个弯月。奶奶说：冬至吃饺子，冻不坏耳朵。',
    where: '冬至前夜的灯下'
  }
];

/** 五个结局 */
export const ENDINGS: Ending[] = [
  {
    id: 'true',
    kind: '圆满',
    title: '四时食记',
    desc: '你守住了老灶，学全了四季的食记，也守住了这间开了四十年的小馆。',
    image: 'ending_true',
    hint: '学全六道时令菜、留下老灶、与家人保持信任、别让压力超过 70，然后在最后选择“留在老街”。'
  },
  {
    id: 'shop',
    kind: '未竟',
    title: '小馆还在',
    desc: '你留了下来。店还开着，只是食记本的最后几页还空着。',
    image: 'ending_shop',
    hint: '选择“留在老街”，但四时食记、老灶、亲情或压力中有一项没有满足。'
  },
  {
    id: 'famous',
    kind: '遗憾',
    title: '流量来了',
    desc: '连锁店开起来了，招牌换了，老味道却留在了门口。',
    image: 'ending_famous',
    hint: '在最后选择“接受投资，做成连锁品牌”。'
  },
  {
    id: 'away',
    kind: '未竟',
    title: '他乡新灶',
    desc: '你去了更大的厨房，老街的灯还亮着。',
    image: 'ending_away',
    hint: '在最后选择“去大城市学厨”。'
  },
  {
    id: 'close',
    kind: '悲剧',
    title: '打烊',
    desc: '压力与亏损让这间小店撑不下去了。',
    image: 'ending_close',
    hint: '压力值达到 100，或在最后选择“把店盘出去”。'
  }
];

/** 剧情场景 */
export const SCENES: Scene[] = [
  // ---------------------------------------------------------------- 序章 · 立春
  {
    id: 'start',
    chapter: '序章',
    location: '老街 · 四时小馆',
    title: '立春',
    image: 'shop',
    text: '傍晚，你拖着行李站在“四时小馆”门口。门上的纸条是奶奶的字：“今日立春，卖了三十张春饼。小满，锅还热着。”' +
      '在城里上了三年班，你辞了职，回到这条老街，接手这间开了四十年的小店。',
    choices: [
      {
        id: 'read_book',
        text: '先翻奶奶的食记本',
        target: 'spring_book',
        effects: { time: 3 }
      },
      {
        id: 'see_stove',
        text: '先进店看看那口老灶',
        target: 'spring_stove',
        effects: { time: 2 }
      },
      {
        id: 'go_market',
        text: '先去街口菜市场',
        target: 'spring_market',
        effects: { time: 4 }
      }
    ]
  },
  {
    id: 'spring_book',
    chapter: '序章',
    location: '小馆 · 柜台',
    title: '四时食记',
    image: 'kitchen',
    text: '柜台抽屉里压着一本牛皮纸笔记，封面上是奶奶的字：“四时食记”。头一页写着春饼的方子：' +
      '“面要烫，菜要脆，春天就得有个春天的样子。”',
    onEnter: { clues: ['chunbing'] },
    choices: [
      {
        id: 'to_stove',
        text: '合上本子，去看看老灶',
        target: 'spring_stove',
        effects: { time: 2 }
      },
      {
        id: 'to_market',
        text: '带着本子去菜市场',
        target: 'spring_market',
        effects: { time: 3 }
      },
      {
        id: 'to_spring',
        text: '把本子收好，回店里准备开张',
        target: 'spring',
        effects: { time: 2 }
      }
    ]
  },
  {
    id: 'spring_stove',
    chapter: '序章',
    location: '小馆 · 后厨',
    title: '一口老灶',
    image: 'kitchen',
    text: '灶台是爷爷砌的，四十年没挪过位置。灶膛里还有余温，铁锅上贴着亮亮的一层油光。',
    onEnter: { flags: ['saw_stove'] },
    choices: [
      {
        id: 'to_book',
        text: '去柜台翻翻食记',
        target: 'spring_book',
        effects: { time: 2 }
      },
      {
        id: 'to_market',
        text: '去菜市场',
        target: 'spring_market',
        effects: { time: 3 }
      },
      {
        id: 'to_spring',
        text: '回店里准备开张',
        target: 'spring',
        effects: { time: 2 }
      }
    ]
  },
  {
    id: 'spring_market',
    chapter: '序章',
    location: '街口菜市场',
    title: '老周的菜摊',
    image: 'market',
    text: '街口菜市场正要收摊。卖春菜的老周眯着眼打量你：“哟，这眉眼……是老陈家的孙子吧？你奶奶的春饼，' +
      '当年一条街的人都排队。”',
    onEnter: { flags: ['met_zhou'] },
    choices: [
      {
        id: 'to_book',
        text: '买完菜回去翻食记',
        target: 'spring_book',
        effects: { time: 2 }
      },
      {
        id: 'to_stove',
        text: '回店里看灶',
        target: 'spring_stove',
        effects: { time: 2 }
      },
      {
        id: 'to_spring',
        text: '回店里',
        target: 'spring',
        effects: { time: 2 }
      }
    ]
  },

  // ---------------------------------------------------------------- 第一章 · 春
  {
    id: 'spring',
    chapter: '第一章',
    location: '小馆',
    title: '春 · 立春之后',
    image: 'shop',
    text: '立春之后，老街醒了过来。小馆的门板每天准时卸下，你也慢慢找回掌勺的手感。台面上摊着食记本，' +
      '灶膛里的火不紧不慢。',
    variants: [
      {
        when: { kind: 'flag', key: 'old_stove' },
        text: '爷爷的老灶还占着后厨最亮的位置，火候全凭你一双眼睛。'
      },
      {
        when: { kind: 'flag', key: 'new_stove' },
        text: '新灶火苗很稳，只是后厨的旧砖少了一块，像少了点什么。'
      }
    ],
    choices: [
      {
        id: 'read_book',
        text: '翻翻食记本（春饼）',
        target: 'spring_book',
        require: [{ kind: 'noClue', key: 'chunbing' }],
        lockedHint: '春饼的方子已经记熟了',
        effects: { time: 2 }
      },
      {
        id: 'chunbing',
        text: '按食记做一次春饼',
        target: 'spring_chunbing',
        require: [{ kind: 'clue', key: 'chunbing' }],
        lockedHint: '还没找到春饼的方子',
        effects: { time: 5 }
      },
      {
        id: 'qingtuan',
        text: '和奶奶一起做青团',
        target: 'spring_qingtuan',
        effects: { time: 5 }
      },
      {
        id: 'stove_decide',
        text: '决定后厨的灶台留不留',
        target: 'spring_stove_decision',
        require: [{ kind: 'flag', key: 'saw_stove' }],
        lockedHint: '先去看看那口老灶',
        effects: { time: 2 }
      },
      {
        id: 'dad',
        text: '去和父亲谈谈租店的事',
        target: 'spring_dad',
        effects: { time: 4 }
      },
      {
        id: 'to_summer',
        text: '入夏：准备夏至的凉面',
        target: 'summer',
        require: [{ kind: 'clueCount', value: 2 }],
        lockedHint: '先把春天的两道时令菜学会',
        effects: { time: 6 }
      }
    ]
  },
  {
    id: 'spring_chunbing',
    chapter: '第一章',
    location: '小馆 · 后厨',
    title: '三十张春饼',
    image: 'kitchen',
    text: '烫面、擀饼、烙到半透，再卷上豆芽与酱肉。王阿姨接过饼咬了一口，眼睛亮了：“还是这个味儿。”' +
      '奶奶坐在门口，没说话，只把拐杖在地上轻轻点了两下。',
    onEnter: { trust: 5 },
    choices: [
      {
        id: 'back',
        text: '回到店里',
        target: 'spring',
        effects: { time: 2 }
      }
    ]
  },
  {
    id: 'spring_qingtuan',
    chapter: '第一章',
    location: '小馆 · 后厨',
    title: '青团',
    image: 'kitchen',
    text: '奶奶把艾草汁一点点揉进糯米粉里：“青团要绿得透亮，蒸出来才不发乌。”她手把手教你收口，' +
      '蒸笼掀开的一瞬，满屋子的青草气。',
    onEnter: { clues: ['qingtuan'], trust: 5 },
    choices: [
      {
        id: 'back',
        text: '把蒸笼端上柜台',
        target: 'spring',
        effects: { time: 2 }
      }
    ]
  },
  {
    id: 'spring_stove_decision',
    chapter: '第一章',
    location: '小馆 · 后厨',
    title: '留不留这口灶',
    image: 'kitchen',
    text: '修灶师傅来看了看：“老灶能用，但火候难控。换个新燃气灶，出餐快一半。”奶奶坐在一边，没插话。',
    choices: [
      {
        id: 'keep',
        text: '留下老灶，自己守着火候',
        target: 'spring',
        effects: { flags: ['old_stove'], trust: 5, time: 3 }
      },
      {
        id: 'replace',
        text: '换新灶，先把生意稳住',
        target: 'spring',
        effects: { flags: ['new_stove'], suspicion: 10, time: 3 }
      },
      {
        id: 'wait_decide',
        text: '先不急，等忙完这阵',
        target: 'spring',
        effects: { time: 2 }
      }
    ]
  },
  {
    id: 'spring_dad',
    chapter: '第一章',
    location: '老屋 · 堂屋',
    title: '父亲的条件',
    image: 'home',
    text: '父亲把一份租赁合同摊在桌上：“房东出了价。你回来玩几个月可以，店不能一直开下去。”',
    onEnter: { flags: ['dad_talk'] },
    choices: [
      {
        id: 'promise',
        text: '答应他：年底前做出个样子',
        target: 'spring',
        effects: { trust: 5, time: 2 }
      },
      {
        id: 'argue',
        text: '和他争：这是奶奶的店',
        target: 'spring',
        effects: { trust: -10, suspicion: 10, time: 2 }
      },
      {
        id: 'ask',
        text: '请他再给一点时间',
        target: 'spring',
        effects: { trust: 2, time: 2 }
      }
    ]
  },

  // ---------------------------------------------------------------- 第二章 · 夏
  {
    id: 'summer',
    chapter: '第二章',
    location: '小馆',
    title: '夏 · 夏至',
    image: 'shop',
    text: '蝉声起的时候，小馆门前的梧桐已经绿得发亮。夏至快到了，老街的客人喜欢在傍晚来一碗凉面。',
    choices: [
      {
        id: 'noodle',
        text: '学做夏至凉面',
        target: 'summer_noodle',
        effects: { time: 5 }
      },
      {
        id: 'blogger',
        text: '接待来探店的美食博主',
        target: 'summer_blogger',
        effects: { time: 4 }
      },
      {
        id: 'platform',
        text: '和外卖平台经理谈谈',
        target: 'summer_platform',
        effects: { time: 4 }
      },
      {
        id: 'to_autumn',
        text: '入秋：准备中秋的月饼',
        target: 'autumn',
        require: [{ kind: 'clueCount', value: 3 }],
        lockedHint: '先把春夏的时令食记凑齐',
        effects: { time: 6 }
      }
    ]
  },
  {
    id: 'summer_noodle',
    chapter: '第二章',
    location: '小馆 · 后厨',
    title: '一碗凉面',
    image: 'kitchen',
    text: '奶奶的方子上写着：面要过三遍井水，麻酱要用温水慢慢澥开，最后撒一把黄瓜丝。第一碗你自己吃完，' +
      '暑气顺着汗散了。',
    onEnter: { clues: ['liangmian'], trust: 3 },
    choices: [
      {
        id: 'back',
        text: '回到店里',
        target: 'summer',
        effects: { time: 2 }
      }
    ]
  },
  {
    id: 'summer_blogger',
    chapter: '第二章',
    location: '小馆',
    title: '探店博主',
    image: 'table',
    text: '一个举着手机的年轻人推门进来：“老板，我是做美食探店的，要不要合作拍条视频？保证你们火。”',
    choices: [
      {
        id: 'film',
        text: '配合拍摄，让他把招牌拍出来',
        target: 'summer',
        effects: { flags: ['viral'], suspicion: 15, time: 3 }
      },
      {
        id: 'decline',
        text: '婉拒：先把味道做好',
        target: 'summer',
        effects: { trust: 5, time: 2 }
      },
      {
        id: 'check',
        text: '先看看他之前拍过的店',
        target: 'summer',
        effects: { flags: ['seen_video'], time: 3 }
      }
    ]
  },
  {
    id: 'summer_platform',
    chapter: '第二章',
    location: '小馆',
    title: '外卖平台',
    image: 'table',
    text: '外卖平台的经理递来一叠单页：“上线外卖，抽成两成，单量能翻倍。不过出餐慢了会被差评。”',
    choices: [
      {
        id: 'join',
        text: '先上线再说',
        target: 'summer',
        effects: { flags: ['delivery'], suspicion: 10, time: 3 }
      },
      {
        id: 'refuse',
        text: '不接外卖，只守堂食',
        target: 'summer',
        effects: { trust: 2, time: 2 }
      },
      {
        id: 'ponder',
        text: '要一份合同，回去慢慢看',
        target: 'summer',
        effects: { flags: ['contract_read'], time: 2 }
      }
    ]
  },

  // ---------------------------------------------------------------- 第三章 · 秋
  {
    id: 'autumn',
    chapter: '第三章',
    location: '小馆',
    title: '秋 · 秋分',
    image: 'shop',
    text: '秋风一起，老街飘起糖炒栗子的香。小馆的招牌被雨水洗得更亮，食记本也翻到了“秋分”。',
    choices: [
      {
        id: 'mooncake',
        text: '跟奶奶学做月饼',
        target: 'autumn_mooncake',
        effects: { time: 5 }
      },
      {
        id: 'investor',
        text: '见一位想加盟的投资人',
        target: 'autumn_investor',
        effects: { time: 4 }
      },
      {
        id: 'grandma',
        text: '陪奶奶去医院复查',
        target: 'autumn_grandma',
        effects: { time: 5 }
      },
      {
        id: 'to_winter',
        text: '入冬：准备腊八粥',
        target: 'winter',
        require: [{ kind: 'clueCount', value: 4 }],
        lockedHint: '先学会秋分的月饼',
        effects: { time: 6 }
      }
    ]
  },
  {
    id: 'autumn_mooncake',
    chapter: '第三章',
    location: '小馆 · 后厨',
    title: '月饼木模',
    image: 'kitchen',
    text: '奶奶从柜顶摸出一只旧木模，上面刻着“团圆”两个字：“你太奶奶那辈就用它。模子压出来的月饼，花纹才立得住。”',
    onEnter: { clues: ['mooncake'], trust: 5 },
    choices: [
      {
        id: 'back',
        text: '把木模擦干净收好',
        target: 'autumn',
        effects: { time: 2 }
      }
    ]
  },
  {
    id: 'autumn_investor',
    chapter: '第三章',
    location: '小馆',
    title: '加盟的人',
    image: 'table',
    text: '西装革履的年轻人翻开平板：“我们做过调研，你们的口味可以复制。开十家分店，统一供应链，一年回本。”',
    choices: [
      {
        id: 'discuss',
        text: '认真聊聊，听听他的方案',
        target: 'autumn',
        effects: { flags: ['investor_talk'], time: 3 }
      },
      {
        id: 'reject',
        text: '直接拒绝：小馆复制不了',
        target: 'autumn',
        effects: { trust: 5, time: 2 }
      },
      {
        id: 'hesitant',
        text: '说考虑考虑',
        target: 'autumn',
        effects: { time: 2 }
      }
    ]
  },
  {
    id: 'autumn_grandma',
    chapter: '第三章',
    location: '医院',
    title: '复查',
    image: 'home',
    text: '医院走廊的灯很白。奶奶坚持自己走，回头还嘱咐你：“别耽误中午的生意。回去熬粥的时候记得小火。”',
    onEnter: { flags: ['grandma_check'] },
    choices: [
      {
        id: 'stay',
        text: '留下来陪她把检查做完',
        target: 'autumn',
        effects: { trust: 10, time: 5 }
      },
      {
        id: 'go',
        text: '店里还有客人，先回去',
        target: 'autumn',
        effects: { suspicion: 10, trust: -5, time: 3 }
      },
      {
        id: 'doctor',
        text: '仔细问医生需要注意什么',
        target: 'autumn',
        effects: { trust: 5, time: 4 }
      }
    ]
  },

  // ---------------------------------------------------------------- 第四章 · 冬
  {
    id: 'winter',
    chapter: '第四章',
    location: '小馆',
    title: '冬 · 立冬',
    image: 'lantern',
    text: '立冬那天落了一场薄雪。小馆门口支起了两个红灯笼，老街上的人都把手揣进了袖口。食记本只剩下最后两页。',
    choices: [
      {
        id: 'laba',
        text: '熬一锅腊八粥',
        target: 'winter_laba',
        effects: { time: 5 }
      },
      {
        id: 'dumpling',
        text: '包冬至的饺子',
        target: 'winter_dumpling',
        effects: { time: 5 }
      },
      {
        id: 'rest',
        text: '这一天什么都不做，好好歇一歇',
        target: 'winter',
        effects: { suspicion: -15, time: 2 }
      },
      {
        id: 'finale',
        text: '大寒到了，做最后的决定',
        target: 'finale',
        require: [{ kind: 'clueCount', value: 6 }],
        lockedHint: '食记还差几页，先把这一年的味道学全',
        effects: { time: 4 }
      }
    ]
  },
  {
    id: 'winter_laba',
    chapter: '第四章',
    location: '小馆 · 后厨',
    title: '腊八粥',
    image: 'kitchen',
    text: '红豆、莲子、桂圆、糯米，小火慢熬一下午，粥面结出一层亮亮的米油。奶奶盛了一碗放在门口：' +
      '“给街坊留一碗，年年有余。”',
    onEnter: { clues: ['laba'], trust: 5 },
    choices: [
      {
        id: 'back',
        text: '把粥分给街坊',
        target: 'winter',
        effects: { time: 2 }
      }
    ]
  },
  {
    id: 'winter_dumpling',
    chapter: '第四章',
    location: '小馆 · 后厨',
    title: '冬至饺子',
    image: 'kitchen',
    text: '冬至前一晚，你和奶奶坐在灯下包饺子。她擀的皮中间厚、边上薄，一捏一个弯月。“冬至吃饺子，冻不坏耳朵。”',
    onEnter: { clues: ['dumpling'], trust: 5 },
    choices: [
      {
        id: 'back',
        text: '把饺子下锅',
        target: 'winter',
        effects: { time: 2 }
      }
    ]
  },

  // ---------------------------------------------------------------- 终章
  {
    id: 'finale',
    chapter: '终章',
    location: '小馆',
    title: '大寒 · 年夜',
    image: 'lantern',
    text: '除夕前夜，老街家家挂起灯笼，小馆里坐满了来吃年夜饭的街坊。食记本摊在柜台上，最后一页还空着。' +
      '父亲坐在角落，奶奶把笔递给你。',
    variants: [
      {
        when: { kind: 'flag', key: 'old_stove' },
        text: '后厨那口老灶烧得正旺，火光把墙上的老照片映得发暖。'
      },
      {
        when: { kind: 'flag', key: 'new_stove' },
        text: '新灶火苗很稳，只是后厨的旧砖少了一块，像少了点什么。'
      },
      {
        when: { kind: 'flag', key: 'viral' },
        text: '门外还有人举着手机，想拍“网红小馆”的招牌。'
      },
      {
        when: { kind: 'flag', key: 'investor_talk' },
        text: '投资人发来消息：“考虑得怎么样？”'
      },
      {
        when: { kind: 'flag', key: 'grandma_check' },
        text: '奶奶的病历本收在抽屉里，医生说，慢慢养。'
      }
    ],
    choices: [
      {
        id: 'inherit',
        text: '写下《四时食记》的最后一页，留在老街',
        action: 'inherit'
      },
      {
        id: 'franchise',
        text: '接受投资，把四时小馆做成连锁品牌',
        action: 'franchise'
      },
      {
        id: 'away',
        text: '把小馆托付给街坊，去大城市学厨',
        action: 'away'
      },
      {
        id: 'close',
        text: '把店盘出去，让奶奶好好休养',
        action: 'close'
      }
    ]
  },

  // ---------------------------------------------------------------- 结局
  {
    id: 'ending_true',
    chapter: '结局',
    location: '老街',
    title: '四时食记',
    image: 'ending_true',
    ending: 'true',
    text: '你在食记本最后一页写下：“春饼、青团、凉面、月饼、腊八粥、饺子。四时有序，烟火不断。”' +
      '开春那天，小馆门口又排起了队，灶膛里的火从爷爷那辈一直烧到今天，没有断过。',
    choices: []
  },
  {
    id: 'ending_shop',
    chapter: '结局',
    location: '老街',
    title: '小馆还在',
    image: 'ending_shop',
    ending: 'shop',
    text: '你没有走。小馆还开着，只是食记本的最后几页仍然空着；有些味道，还没来得及学会，有些话，还没来得及说。',
    choices: []
  },
  {
    id: 'ending_famous',
    chapter: '结局',
    location: '城市',
    title: '流量来了',
    image: 'ending_famous',
    ending: 'famous',
    text: '“四时小馆”的第一家分店在商场里开业，招牌是新做的，配方是统一的。你在明亮的后厨里，' +
      '偶尔会想起老街那口烧了很多年的老灶。',
    choices: []
  },
  {
    id: 'ending_away',
    chapter: '结局',
    location: '车站',
    title: '他乡新灶',
    image: 'ending_away',
    ending: 'away',
    text: '你把围裙挂在门后，拖着行李箱走向车站。奶奶站在小馆门口朝你挥手，像你回来那天一样。' +
      '远方的大厨房里，你会把“四时食记”的方子继续写下去。',
    choices: []
  },
  {
    id: 'ending_close',
    chapter: '结局',
    location: '小馆',
    title: '打烊',
    image: 'ending_close',
    ending: 'close',
    text: '你把最后一块门板合上，把“营业中”的木牌翻过去。招牌上的漆已经有些旧了，风一吹，门上的纸条轻轻晃了晃。',
    choices: []
  }
];
