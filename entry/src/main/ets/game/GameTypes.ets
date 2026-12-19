/**
 * 四时食记 —— 数据模型定义
 * 所有剧情、线索、结局与运行时状态都在这里建模。
 */

/** 选择或场景带来的状态变化 */
export interface Effect {
  clues?: string[];
  flags?: string[];
  trust?: number;
  suspicion?: number;
  time?: number;
}

/** 条件判断：clue / noClue / flag / noFlag / clueCount / trustMin / suspicionMin */
export interface Condition {
  kind: string;
  key?: string;
  value?: number;
}

/** 一个可选项：target 指向下一个场景；action 用于结尾处的最终抉择 */
export interface Choice {
  id: string;
  text: string;
  target?: string;
  action?: string;
  require?: Condition[];
  effects?: Effect;
  lockedHint?: string;
}

/** 根据状态追加的剧情段落 */
export interface VariantLine {
  when: Condition;
  text: string;
}

/** 剧情场景 */
export interface Scene {
  id: string;
  chapter: string;
  location: string;
  title: string;
  image: string;
  text: string;
  variants?: VariantLine[];
  onEnter?: Effect;
  choices: Choice[];
  ending?: string;
}

/** 四季食记 */
export interface Clue {
  id: string;
  name: string;
  desc: string;
  where: string;
}

/** 结局 */
export interface Ending {
  id: string;
  kind: string;
  title: string;
  desc: string;
  image: string;
  hint: string;
}

/**
 * 运行时状态：存档直接序列化为 JSON。
 */
export class GameState {
  currentSceneId: string = 'start';
  clues: string[] = [];
  flags: string[] = [];
  time: number = 0;
  trust: number = 50;
  suspicion: number = 0;
  endingId: string = '';
  history: string[] = [];
  visited: string[] = [];
  version: number = 1;

  clone(): GameState {
    const s = new GameState();
    s.currentSceneId = this.currentSceneId;
    s.clues = this.clues.slice();
    s.flags = this.flags.slice();
    s.time = this.time;
    s.trust = this.trust;
    s.suspicion = this.suspicion;
    s.endingId = this.endingId;
    s.history = this.history.slice();
    s.visited = this.visited.slice();
    s.version = this.version;
    return s;
  }

  hasClue(id: string): boolean {
    return this.clues.indexOf(id) >= 0;
  }

  hasFlag(id: string): boolean {
    return this.flags.indexOf(id) >= 0;
  }

  addClue(id: string): boolean {
    if (this.clues.indexOf(id) >= 0) {
      return false;
    }
    this.clues.push(id);
    return true;
  }

  addFlag(id: string): boolean {
    if (this.flags.indexOf(id) >= 0) {
      return false;
    }
    this.flags.push(id);
    return true;
  }
}
