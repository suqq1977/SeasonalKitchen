import { preferences } from '@kit.ArkData';
import { common } from '@kit.AbilityKit';
import { GameStorage } from '../game/GameStorage';

/** 基于首选项（Preferences）的持久化实现 */
export class PreferencesStorage implements GameStorage {
  private prefs: preferences.Preferences | null = null;
  private context: common.UIAbilityContext;
  private readonly storeName: string;

  constructor(context: common.UIAbilityContext, storeName: string = 'seasonal_kitchen_store') {
    this.context = context;
    this.storeName = storeName;
  }

  private async getPrefs(): Promise<preferences.Preferences> {
    if (this.prefs === null) {
      this.prefs = await preferences.getPreferences(this.context, this.storeName);
    }
    return this.prefs;
  }

  async read(key: string): Promise<string | null> {
    const p = await this.getPrefs();
    const value = await p.get(key, '');
    if (typeof value === 'string' && value !== '') {
      return value;
    }
    return null;
  }

  async write(key: string, value: string): Promise<void> {
    const p = await this.getPrefs();
    await p.put(key, value);
    await p.flush();
  }

  async remove(key: string): Promise<void> {
    const p = await this.getPrefs();
    await p.delete(key);
    await p.flush();
  }
}
