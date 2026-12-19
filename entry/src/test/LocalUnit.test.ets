import { describe, it, expect } from '@ohos/hypium';
import { GameEngine, GameError, ChoiceView } from '../main/ets/game/GameEngine';
import { GameState } from '../main/ets/game/GameTypes';
import { GameSession } from '../main/ets/game/GameSession';
import { GameStorage, MemoryStorage } from '../main/ets/game/GameStorage';

/**
 * Mock 存储：记录读写次数，并可模拟写入失败
 */
class MockStorage implements GameStorage {
  data: Map<string, string> = new Map<string, string>();
  reads: number = 0;
  writes: number = 0;
  failWrite: boolean = false;

  async read(key: string): Promise<string | null> {
    this.reads++;
    const v = this.data.get(key);
    return v === undefined ? null : v;
  }

  async write(key: string, value: string): Promise<void> {
    this.writes++;
    if (this.failWrite) {
      throw new Error('mock write failed');
    }
    this.data.set(key, value);
  }

  async remove(key: string): Promise<void> {
    this.data.delete(key);
  }
}

function stateAt(sceneId: string, clues: string[], flags: string[]): GameState {
  const s = new GameState();
  s.currentSceneId = sceneId;
  s.clues = clues.slice();
  s.flags = flags.slice();
  s.visited = [sceneId];
  return s;
}

function viewOf(views: ChoiceView[], id: string): ChoiceView | undefined {
  for (const v of views) {
    if (v.choice.id === id) {
      return v;
    }
  }
  return undefined;
}

/** 完整“四时食记”结局的选项序列 */
const TRUE_PATH: string[] = [
  'read_book', 'to_stove', 'to_spring',
  'qingtuan', 'back', 'chunbing', 'back', 'stove_decide', 'keep', 'dad', 'promise',
  'to_summer', 'noodle', 'back', 'blogger', 'decline', 'platform', 'refuse',
  'to_autumn', 'mooncake', 'back', 'investor', 'reject', 'grandma', 'stay',
  'to_winter', 'laba', 'back', 'dumpling', 'back', 'finale', 'inherit'
];

/** 最短拿到“流量来了”结局的选项序列（用于会话层测试） */
const FAMOUS_PATH: string[] = [
  'read_book', 'to_spring', 'qingtuan', 'back', 'chunbing', 'back',
  'to_summer', 'noodle', 'back',
  'to_autumn', 'mooncake', 'back',
  'to_winter', 'laba', 'back', 'dumpling', 'back',
  'finale', 'franchise'
];

export default function localUnitTest() {
  describe('GameEngineNormalTest', () => {
    it('newGame_initial_state', 0, () => {
      const s = GameEngine.newGame();
      expect(s.currentSceneId).assertEqual('start');
      expect(s.clues.length).assertEqual(0);
      expect(s.trust).assertEqual(50);
      expect(s.visited.length).assertEqual(1);
    });

    it('choose_moves_scene_and_adds_time', 0, () => {
      const s1 = GameEngine.newGame();
      const s2 = GameEngine.choose(s1, 'read_book');
      expect(s2.currentSceneId).assertEqual('spring_book');
      expect(s2.time).assertEqual(3);
      expect(s2.history[0]).assertEqual('start:read_book');
      // 原状态不被修改（纯函数）
      expect(s1.currentSceneId).assertEqual('start');
      expect(s1.time).assertEqual(0);
    });

    it('first_visit_applies_on_enter', 0, () => {
      let s = GameEngine.newGame();
      s = GameEngine.choose(s, 'read_book');
      expect(s.clues.indexOf('chunbing') >= 0).assertTrue();
      expect(s.currentSceneId).assertEqual('spring_book');
    });

    it('revisit_does_not_repeat_effect', 0, () => {
      let s = GameEngine.newGame();
      s = GameEngine.choose(s, 'read_book');
      s = GameEngine.choose(s, 'to_spring');
      s = GameEngine.choose(s, 'qingtuan');
      const firstTrust = s.trust;
      s = GameEngine.choose(s, 'back');
      s = GameEngine.choose(s, 'qingtuan');
      expect(s.trust).assertEqual(firstTrust);
      expect(s.clues.length).assertEqual(2);
    });

    it('true_ending_path', 0, () => {
      let s = GameEngine.newGame();
      for (const id of TRUE_PATH) {
        s = GameEngine.choose(s, id);
      }
      expect(s.endingId).assertEqual('true');
      expect(s.currentSceneId).assertEqual('ending_true');
      expect(s.clues.length).assertEqual(6);
      expect(s.flags.indexOf('old_stove') >= 0).assertTrue();
      expect(s.trust).assertEqual(100);
      expect(s.suspicion).assertEqual(0);
      expect(s.time).assertEqual(110);
      expect(GameEngine.computeScore(s) > 0).assertTrue();
    });
  });

  describe('GameEngineBoundaryTest', () => {
    it('finale_locked_until_six_recipes', 0, () => {
      const five = stateAt('winter', ['chunbing', 'qingtuan', 'liangmian', 'mooncake', 'laba'], []);
      const v5 = viewOf(GameEngine.choiceViews(five), 'finale');
      if (v5 !== undefined) {
        expect(v5.locked).assertTrue();
        expect(v5.reason).assertEqual('食记还差几页，先把这一年的味道学全');
      }
      const six = stateAt('winter', ['chunbing', 'qingtuan', 'liangmian', 'mooncake', 'laba', 'dumpling'], []);
      const v6 = viewOf(GameEngine.choiceViews(six), 'finale');
      if (v6 !== undefined) {
        expect(v6.locked).assertFalse();
      }
    });

    it('chunbing_locked_without_recipe', 0, () => {
      const bare = stateAt('spring', [], []);
      const v1 = viewOf(GameEngine.choiceViews(bare), 'chunbing');
      if (v1 !== undefined) {
        expect(v1.locked).assertTrue();
        expect(v1.reason).assertEqual('还没找到春饼的方子');
      }
      const ready = stateAt('spring', ['chunbing'], []);
      const v2 = viewOf(GameEngine.choiceViews(ready), 'chunbing');
      if (v2 !== undefined) {
        expect(v2.locked).assertFalse();
      }
    });

    it('inherit_requires_recipes_stove_trust_and_calm', 0, () => {
      const s = stateAt('finale', ['chunbing', 'qingtuan', 'liangmian', 'mooncake', 'laba', 'dumpling'], ['old_stove']);
      s.trust = 19;
      s.suspicion = 10;
      expect(GameEngine.resolveEnding(s, 'inherit')).assertEqual('shop');
      s.trust = 20;
      expect(GameEngine.resolveEnding(s, 'inherit')).assertEqual('true');
      s.suspicion = 71;
      expect(GameEngine.resolveEnding(s, 'inherit')).assertEqual('shop');
      s.suspicion = 70;
      expect(GameEngine.resolveEnding(s, 'inherit')).assertEqual('true');
      const noStove = stateAt('finale', ['chunbing', 'qingtuan', 'liangmian', 'mooncake', 'laba', 'dumpling'], []);
      noStove.trust = 50;
      noStove.suspicion = 10;
      expect(GameEngine.resolveEnding(noStove, 'inherit')).assertEqual('shop');
    });

    it('other_final_choices_map_to_endings', 0, () => {
      const s = stateAt('finale', [], []);
      expect(GameEngine.resolveEnding(s, 'franchise')).assertEqual('famous');
      expect(GameEngine.resolveEnding(s, 'away')).assertEqual('away');
      expect(GameEngine.resolveEnding(s, 'close')).assertEqual('close');
      expect(GameEngine.resolveEnding(s, 'unknown')).assertEqual('shop');
    });

    it('stress_limit_boundary', 0, () => {
      const s1 = stateAt('summer_blogger', [], []);
      s1.suspicion = 84;
      const r1 = GameEngine.choose(s1, 'film');
      expect(r1.endingId).assertEqual('');
      expect(r1.suspicion).assertEqual(99);
      const s2 = stateAt('summer_blogger', [], []);
      s2.suspicion = 85;
      const r2 = GameEngine.choose(s2, 'film');
      expect(r2.suspicion).assertEqual(100);
      expect(r2.endingId).assertEqual('close');
      expect(r2.currentSceneId).assertEqual('ending_close');
    });

    it('score_boundary', 0, () => {
      const s = stateAt('start', [], []);
      s.trust = 0;
      s.suspicion = 0;
      s.endingId = '';
      s.time = 0;
      expect(GameEngine.computeScore(s)).assertEqual(160);
      s.time = 150;
      expect(GameEngine.computeScore(s)).assertEqual(10);
      s.time = 500;
      expect(GameEngine.computeScore(s)).assertEqual(10);
      s.endingId = 'true';
      expect(GameEngine.computeScore(s)).assertEqual(60);
      s.endingId = 'close';
      expect(GameEngine.computeScore(s)).assertEqual(10);
    });

    it('deserialize_rejects_bad_data', 0, () => {
      expect(GameEngine.deserialize('')).assertNull();
      expect(GameEngine.deserialize('{not json')).assertNull();
      expect(GameEngine.deserialize('{"currentSceneId":"ghost"}')).assertNull();
      expect(GameEngine.deserialize('{"currentSceneId":123}')).assertNull();
    });

    it('deserialize_roundtrip_and_cleanup', 0, () => {
      let s = GameEngine.newGame();
      s = GameEngine.choose(s, 'read_book');
      const json = GameEngine.serialize(s);
      const back = GameEngine.deserialize(json);
      expect(back !== null).assertTrue();
      if (back !== null) {
        expect(back.currentSceneId).assertEqual('spring_book');
        expect(back.clues.length).assertEqual(1);
        expect(back.time).assertEqual(3);
      }
      const badEnding = stateAt('finale', ['chunbing'], []);
      badEnding.endingId = 'not-a-real-ending';
      const back2 = GameEngine.deserialize(GameEngine.serialize(badEnding));
      if (back2 !== null) {
        expect(back2.endingId).assertEqual('');
      }
    });
  });

  describe('GameEngineExceptionTest', () => {
    it('choose_unknown_choice_throws', 0, () => {
      let code = '';
      try {
        GameEngine.choose(GameEngine.newGame(), 'no_such_choice');
      } catch (err) {
        const e = err as GameError;
        code = e.code;
      }
      expect(code).assertEqual('CHOICE_NOT_FOUND');
    });

    it('choose_locked_choice_throws', 0, () => {
      let code = '';
      const s = stateAt('spring', [], []);
      try {
        GameEngine.choose(s, 'to_summer');
      } catch (err) {
        const e = err as GameError;
        code = e.code;
      }
      expect(code).assertEqual('CHOICE_LOCKED');
    });

    it('unknown_scene_throws', 0, () => {
      let code = '';
      try {
        GameEngine.scene('not_exist');
      } catch (err) {
        const e = err as GameError;
        code = e.code;
      }
      expect(code).assertEqual('SCENE_NOT_FOUND');
    });

    it('ending_scene_has_no_choices', 0, () => {
      let s = GameEngine.newGame();
      for (const id of TRUE_PATH) {
        s = GameEngine.choose(s, id);
      }
      expect(GameEngine.choiceViews(s).length).assertEqual(0);
      let code = '';
      try {
        GameEngine.choose(s, 'anything');
      } catch (err) {
        const e = err as GameError;
        code = e.code;
      }
      expect(code).assertEqual('CHOICE_NOT_FOUND');
    });
  });

  describe('GameSessionMockTest', () => {
    it('mock_storage_save_and_restore', 0, async () => {
      const mock = new MockStorage();
      const s1 = new GameSession(mock);
      await s1.boot();
      expect(s1.hasSave).assertFalse();
      await s1.startNew();
      await s1.choose('read_book');
      await s1.choose('to_stove');
      expect(mock.writes > 0).assertTrue();

      // 模拟关闭 App 后重新启动
      const s2 = new GameSession(mock);
      await s2.boot();
      expect(s2.hasSave).assertTrue();
      expect(s2.state.currentSceneId).assertEqual('spring_stove');
      expect(s2.state.clues.length).assertEqual(1);
      expect(s2.state.time).assertEqual(5);
    });

    it('mock_storage_unlock_ending_and_best_score', 0, async () => {
      const mock = new MockStorage();
      const s = new GameSession(mock);
      await s.boot();
      await s.startNew();
      for (const id of FAMOUS_PATH) {
        await s.choose(id);
      }
      expect(s.state.endingId).assertEqual('famous');
      expect(s.unlocked.length).assertEqual(1);
      expect(s.unlocked[0]).assertEqual('famous');
      expect(s.bestScore > 0).assertTrue();
      const bestFirst = s.bestScore;

      const s2 = new GameSession(mock);
      await s2.boot();
      expect(s2.unlocked.length).assertEqual(1);
      expect(s2.bestScore).assertEqual(bestFirst);
    });

    it('mock_write_failure_propagates', 0, async () => {
      const mock = new MockStorage();
      mock.failWrite = true;
      const s = new GameSession(mock);
      await s.boot();
      let failed = false;
      try {
        await s.startNew();
      } catch (err) {
        failed = true;
      }
      expect(failed).assertTrue();
    });

    it('clear_save_resets_session', 0, async () => {
      const store = new MemoryStorage();
      const s = new GameSession(store);
      await s.boot();
      await s.startNew();
      await s.choose('read_book');
      await s.clearSave();
      expect(s.hasSave).assertFalse();
      expect(s.state.currentSceneId).assertEqual('start');
      const s2 = new GameSession(store);
      await s2.boot();
      expect(s2.hasSave).assertFalse();
    });

    it('corrupted_save_falls_back_to_new_game', 0, async () => {
      const mock = new MockStorage();
      mock.data.set(GameSession.KEY_SAVE, '{broken');
      const s = new GameSession(mock);
      await s.boot();
      expect(s.hasSave).assertFalse();
      expect(s.state.currentSceneId).assertEqual('start');
    });
  });
}
