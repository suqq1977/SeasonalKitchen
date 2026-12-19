/**
 * 存储接口：把存档持久化抽象出来，便于单元测试中使用 Mock 打桩。
 */
export interface GameStorage {
  read(key: string): Promise<string | null>;
  write(key: string, value: string): Promise<void>;
  remove(key: string): Promise<void>;
}

export class MemoryStorage implements GameStorage {
  data: Map<string, string> = new Map<string, string>();

  async read(key: string): Promise<string | null> {
    if (this.data.has(key)) {
      const v = this.data.get(key);
      if (v !== undefined) {
        return v;
      }
    }
    return null;
  }

  async write(key: string, value: string): Promise<void> {
    this.data.set(key, value);
  }

  async remove(key: string): Promise<void> {
    this.data.delete(key);
  }
}
