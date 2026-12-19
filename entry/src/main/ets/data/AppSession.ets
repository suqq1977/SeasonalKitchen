import { common } from '@kit.AbilityKit';
import { GameSession } from '../game/GameSession';
import { PreferencesStorage } from './PreferencesStorage';

let instance: GameSession | null = null;

/** 首次进入时用 Ability 上下文创建会话（Preferences 需要上下文） */
export function initSession(context: common.UIAbilityContext): GameSession {
  if (instance === null) {
    instance = new GameSession(new PreferencesStorage(context));
  }
  return instance;
}

/** 页面之间共享同一个会话对象 */
export function getSession(): GameSession {
  if (instance === null) {
    throw new Error('Session is not initialized');
  }
  return instance;
}
