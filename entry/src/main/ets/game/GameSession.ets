import { GameState } from './GameTypes';
import { GameEngine } from './GameEngine';
import { GameStorage } from './GameStorage';

/**
 * 会话层：把规则引擎、存档与"已解锁结局 / 最佳口碑分"串起来。
 * 与界面解耦，页面只负责展示与转发用户操作。
 */
export class GameSession {
  static readonly KEY_SAVE: string = 'food_save_v1';
  static readonly KEY_ENDINGS: string = 'food_endings_v1';
  static readonly KEY_BEST: string = 'food_best_v1';

  storage: GameStorage;
  state: GameState;
  unlocked: string[];
  bestScore: number;
  hasSave: boolean;

  constructor(storage: GameStorage) {
    this.storage = storage;
    this.state = GameEngine.newGame();
    this.unlocked = [];
    this.bestScore = 0;
    this.hasSave = false;
  }

  /** 启动时读取存档、结局图鉴与最佳成绩；损坏的存档会被忽略 */
  async boot(): Promise<void> {
    const saveJson = await this.storage.read(GameSession.KEY_SAVE);
    let loaded: GameState | null = null;
    if (saveJson !== null) {
      loaded = GameEngine.deserialize(saveJson);
    }
    if (loaded !== null) {
      this.state = loaded;
      this.hasSave = true;
    } else {
      this.state = GameEngine.newGame();
      this.hasSave = false;
    }

    const endingsJson = await this.storage.read(GameSession.KEY_ENDINGS);
    this.unlocked = GameSession.parseStringArray(endingsJson);

    const bestText = await this.storage.read(GameSession.KEY_BEST);
    let best = 0;
    if (bestText !== null) {
      const n = parseInt(bestText, 10);
      if (!isNaN(n) && n > 0) {
        best = n;
      }
    }
    this.bestScore = best;
  }

  /** 开始一局新游戏并立刻落盘 */
  async startNew(): Promise<GameState> {
    this.state = GameEngine.newGame();
    this.hasSave = true;
    await this.saveState();
    return this.state;
  }

  async saveState(): Promise<void> {
    await this.storage.write(GameSession.KEY_SAVE, GameEngine.serialize(this.state));
    this.hasSave = true;
  }

  /** 执行一次选择：推进状态、自动存档；到达结局时解锁图鉴并刷新最佳成绩 */
  async choose(choiceId: string): Promise<GameState> {
    const next = GameEngine.choose(this.state, choiceId);
    this.state = next;
    await this.saveState();
    if (next.endingId !== '') {
      if (this.unlocked.indexOf(next.endingId) < 0) {
        this.unlocked.push(next.endingId);
        await this.storage.write(GameSession.KEY_ENDINGS, JSON.stringify(this.unlocked));
      }
      const score = GameEngine.computeScore(next);
      if (score > this.bestScore) {
        this.bestScore = score;
        await this.storage.write(GameSession.KEY_BEST, String(score));
      }
    }
    return next;
  }

  /** 放弃当前存档 */
  async clearSave(): Promise<void> {
    await this.storage.remove(GameSession.KEY_SAVE);
    this.state = GameEngine.newGame();
    this.hasSave = false;
  }

  /** 解析字符串数组形式的存档字段，非法内容返回空数组 */
  static parseStringArray(json: string | null): string[] {
    const out: string[] = [];
    if (json === null) {
      return out;
    }
    try {
      const arr = JSON.parse(json) as string[];
      if (Array.isArray(arr)) {
        for (const item of arr) {
          if (typeof item === 'string') {
            out.push(item);
          }
        }
      }
    } catch (err) {
      return out;
    }
    return out;
  }
}
