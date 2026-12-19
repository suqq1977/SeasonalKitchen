import { Choice, Clue, Condition, Effect, Ending, GameState, Scene } from './GameTypes';
import { CLUES, ENDINGS, SCENES } from './Story';

/** 引擎异常，带错误码便于测试断言 */
export class GameError extends Error {
  code: string;

  constructor(code: string, message: string) {
    super(message);
    this.code = code;
    this.name = 'GameError';
  }
}

/** 供界面渲染的选项视图：是否锁定以及锁定原因 */
export class ChoiceView {
  index: number;
  choice: Choice;
  locked: boolean;
  reason: string;

  constructor(index: number, choice: Choice, locked: boolean, reason: string) {
    this.index = index;
    this.choice = choice;
    this.locked = locked;
    this.reason = reason;
  }
}

/**
 * 游戏规则引擎：纯逻辑，不依赖任何 UI 与系统能力，便于单元测试。
 */
export class GameEngine {
  static readonly START_SCENE: string = 'start';
  static readonly MAX_TIME_BONUS: number = 150;
  static readonly STRESS_LIMIT: number = 100;

  static newGame(): GameState {
    const state = new GameState();
    state.currentSceneId = GameEngine.START_SCENE;
    state.visited.push(GameEngine.START_SCENE);
    GameEngine.applyEffect(state, GameEngine.scene(GameEngine.START_SCENE).onEnter);
    return state;
  }

  static scene(id: string): Scene {
    for (const s of SCENES) {
      if (s.id === id) {
        return s;
      }
    }
    throw new GameError('SCENE_NOT_FOUND', '场景不存在：' + id);
  }

  static sceneOf(state: GameState): Scene {
    return GameEngine.scene(state.currentSceneId);
  }

  static hasScene(id: string): boolean {
    for (const s of SCENES) {
      if (s.id === id) {
        return true;
      }
    }
    return false;
  }

  static hasEnding(id: string): boolean {
    for (const e of ENDINGS) {
      if (e.id === id) {
        return true;
      }
    }
    return false;
  }

  /** 取食记定义，供界面展示 */
  static clue(id: string): Clue | undefined {
    for (const c of CLUES) {
      if (c.id === id) {
        return c;
      }
    }
    return undefined;
  }

  static allClues(): Clue[] {
    return CLUES;
  }

  static allEndings(): Ending[] {
    return ENDINGS;
  }

  static ending(id: string): Ending | undefined {
    for (const e of ENDINGS) {
      if (e.id === id) {
        return e;
      }
    }
    return undefined;
  }

  static endingOf(state: GameState): Ending | undefined {
    if (state.endingId === '') {
      return undefined;
    }
    return GameEngine.ending(state.endingId);
  }

  /** 条件判断 */
  static conditionMet(state: GameState, cond: Condition): boolean {
    const key = cond.key === undefined ? '' : cond.key;
    const value = cond.value === undefined ? 0 : cond.value;
    switch (cond.kind) {
      case 'clue':
        return state.hasClue(key);
      case 'noClue':
        return !state.hasClue(key);
      case 'flag':
        return state.hasFlag(key);
      case 'noFlag':
        return !state.hasFlag(key);
      case 'clueCount':
        return state.clues.length >= value;
      case 'trustMin':
        return state.trust >= value;
      case 'suspicionMin':
        return state.suspicion >= value;
      default:
        return false;
    }
  }

  /** 应用一次状态变化，数值做了边界收敛 */
  static applyEffect(state: GameState, effect: Effect | undefined): void {
    if (effect === undefined) {
      return;
    }
    if (effect.clues !== undefined) {
      for (const c of effect.clues) {
        state.addClue(c);
      }
    }
    if (effect.flags !== undefined) {
      for (const f of effect.flags) {
        state.addFlag(f);
      }
    }
    if (effect.trust !== undefined) {
      state.trust = GameEngine.clamp(state.trust + effect.trust, 0, 100);
    }
    if (effect.suspicion !== undefined) {
      state.suspicion = GameEngine.clamp(state.suspicion + effect.suspicion, 0, 100);
    }
    if (effect.time !== undefined) {
      state.time = Math.max(0, state.time + effect.time);
    }
  }

  static clamp(v: number, min: number, max: number): number {
    if (v < min) {
      return min;
    }
    if (v > max) {
      return max;
    }
    return v;
  }

  /** 当前场景所有选项（含锁定状态） */
  static choiceViews(state: GameState): ChoiceView[] {
    const sc = GameEngine.sceneOf(state);
    const views: ChoiceView[] = [];
    let index = 0;
    for (const ch of sc.choices) {
      let locked = false;
      if (ch.require !== undefined) {
        for (const cond of ch.require) {
          if (!GameEngine.conditionMet(state, cond)) {
            locked = true;
            break;
          }
        }
      }
      let reason = '';
      if (locked) {
        reason = ch.lockedHint === undefined ? '条件未满足' : ch.lockedHint;
      }
      views.push(new ChoiceView(index, ch, locked, reason));
      index++;
    }
    return views;
  }

  /** 当前场景需要追加的剧情段落（由状态决定） */
  static variantTexts(state: GameState): string[] {
    const lines: string[] = [];
    const sc = GameEngine.sceneOf(state);
    if (sc.variants !== undefined) {
      for (const v of sc.variants) {
        if (GameEngine.conditionMet(state, v.when)) {
          lines.push(v.text);
        }
      }
    }
    return lines;
  }

  /**
   * 做出一次选择：返回全新状态，原状态不被修改。
   * 选项不存在、被锁定、目标场景缺失都会抛出 GameError。
   */
  static choose(state: GameState, choiceId: string): GameState {
    const sc = GameEngine.sceneOf(state);
    let picked: Choice | undefined = undefined;
    for (const ch of sc.choices) {
      if (ch.id === choiceId) {
        picked = ch;
        break;
      }
    }
    if (picked === undefined) {
      throw new GameError('CHOICE_NOT_FOUND', '选项不存在：' + choiceId);
    }
    const views = GameEngine.choiceViews(state);
    for (const v of views) {
      if (v.choice.id === choiceId && v.locked) {
        throw new GameError('CHOICE_LOCKED', '选项尚未解锁：' + choiceId);
      }
    }

    const next = state.clone();
    next.history.push(sc.id + ':' + picked.id);
    GameEngine.applyEffect(next, picked.effects);

    if (picked.action !== undefined && picked.action !== '') {
      const endingId = GameEngine.resolveEnding(next, picked.action);
      next.endingId = endingId;
      next.currentSceneId = 'ending_' + endingId;
    } else {
      const target = picked.target === undefined ? '' : picked.target;
      if (target === '') {
        throw new GameError('TARGET_MISSING', '选项缺少目标场景：' + choiceId);
      }
      const targetScene = GameEngine.scene(target);
      next.currentSceneId = targetScene.id;
      if (next.visited.indexOf(targetScene.id) < 0) {
        next.visited.push(targetScene.id);
        GameEngine.applyEffect(next, targetScene.onEnter);
      }
    }

    // 压力到顶：情绪与体力都撑不住了，直接进入“打烊”结局
    if (next.suspicion >= GameEngine.STRESS_LIMIT && next.endingId !== 'close') {
      next.endingId = 'close';
      next.currentSceneId = 'ending_close';
    }
    return next;
  }

  /**
   * 结局判定规则：
   * - 接受投资 → 流量来了
   * - 去大城市 → 他乡新灶
   * - 盘店 → 打烊
   * - 留在老街：六道时令菜齐全、留下老灶、亲情不低于 20、压力不高于 70 → 四时食记，否则小馆还在
   */
  static resolveEnding(state: GameState, action: string): string {
    if (action === 'franchise') {
      return 'famous';
    }
    if (action === 'away') {
      return 'away';
    }
    if (action === 'close') {
      return 'close';
    }
    if (action !== 'inherit') {
      return 'shop';
    }
    const recipesReady = state.clues.length >= 6;
    const stoveReady = state.hasFlag('old_stove');
    const familyReady = state.trust >= 20;
    const calmReady = state.suspicion <= 70;
    if (recipesReady && stoveReady && familyReady && calmReady) {
      return 'true';
    }
    return 'shop';
  }

  /** 口碑分：食记、用时、亲情、抗压与结局综合计算 */
  static computeScore(state: GameState): number {
    const recipeScore = state.clues.length * 10;
    const timeScore = Math.max(0, GameEngine.MAX_TIME_BONUS - state.time);
    const trustScore = Math.floor(Math.max(0, state.trust) / 10) * 2;
    const calmScore = Math.floor(Math.max(0, 100 - state.suspicion) / 10);
    let endingScore = 10;
    if (state.endingId === 'true') {
      endingScore = 50;
    } else if (state.endingId === 'close' || state.endingId === '') {
      endingScore = 0;
    }
    return recipeScore + timeScore + trustScore + calmScore + endingScore;
  }

  /** 描述一个条件（用于调试输出） */
  static describeCondition(cond: Condition): string {
    const key = cond.key === undefined ? '' : cond.key;
    const value = cond.value === undefined ? 0 : cond.value;
    switch (cond.kind) {
      case 'clue':
        return '需要食记 ' + key;
      case 'noClue':
        return '尚未获得食记 ' + key;
      case 'flag':
        return '需要标记 ' + key;
      case 'noFlag':
        return '尚未触发标记 ' + key;
      case 'clueCount':
        return '食记数不少于 ' + value;
      case 'trustMin':
        return '信任度不少于 ' + value;
      case 'suspicionMin':
        return '压力值不少于 ' + value;
      default:
        return '未知条件 ' + cond.kind;
    }
  }

  /** 存档序列化 */
  static serialize(state: GameState): string {
    return JSON.stringify(state);
  }

  /**
   * 反序列化：损坏、字段缺失、非法场景/结局都会返回 null，由调用方回退到新游戏。
   */
  static deserialize(json: string): GameState | null {
    if (json === null || json === undefined || json === '') {
      return null;
    }
    let raw: GameState | null = null;
    try {
      raw = JSON.parse(json) as GameState;
    } catch (err) {
      return null;
    }
    if (raw === null || raw === undefined) {
      return null;
    }
    if (typeof raw.currentSceneId !== 'string' || raw.currentSceneId === '') {
      return null;
    }
    if (!GameEngine.hasScene(raw.currentSceneId)) {
      return null;
    }
    const state = new GameState();
    state.currentSceneId = raw.currentSceneId;
    state.clues = GameEngine.readStringArray(raw.clues);
    state.flags = GameEngine.readStringArray(raw.flags);
    state.history = GameEngine.readStringArray(raw.history);
    state.visited = GameEngine.readStringArray(raw.visited);
    if (state.visited.indexOf(state.currentSceneId) < 0) {
      state.visited.push(state.currentSceneId);
    }
    state.time = typeof raw.time === 'number' && raw.time >= 0 ? raw.time : 0;
    state.trust = typeof raw.trust === 'number' ? GameEngine.clamp(raw.trust, 0, 100) : 50;
    state.suspicion = typeof raw.suspicion === 'number' ? GameEngine.clamp(raw.suspicion, 0, 100) : 0;
    state.version = typeof raw.version === 'number' ? raw.version : 1;
    const endingId = typeof raw.endingId === 'string' ? raw.endingId : '';
    state.endingId = endingId !== '' && GameEngine.hasEnding(endingId) ? endingId : '';
    return state;
  }

  static readStringArray(value: string[] | undefined): string[] {
    const out: string[] = [];
    if (value === undefined || value === null) {
      return out;
    }
    for (const item of value) {
      if (typeof item === 'string') {
        out.push(item);
      }
    }
    return out;
  }
}
