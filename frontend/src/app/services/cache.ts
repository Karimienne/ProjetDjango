import { Injectable } from '@angular/core';

export interface CacheItem<T> {
  value: T;
  timestamp: number;
  ttl: number; // en millisecondes
}

@Injectable({
  providedIn: 'root'
})
export class CacheService {
  private cache = new Map<string, CacheItem<any>>();

  /**
   * Récupérer une valeur du cache
   */
  get<T>(key: string): T | null {
    const item = this.cache.get(key);

    if (!item) {
      return null;
    }

    // Vérifier l'expiration
    const now = Date.now();
    if (now - item.timestamp > item.ttl) {
      this.cache.delete(key);
      return null;
    }

    return item.value as T;
  }

  /**
   * Stocker une valeur dans le cache
   * @param key Clé unique
   * @param value Valeur à stocker
   * @param ttl Durée de vie en millisecondes (défaut: 5 minutes)
   */
  set<T>(key: string, value: T, ttl: number = 5 * 60 * 1000): void {
    this.cache.set(key, {
      value,
      timestamp: Date.now(),
      ttl
    });
  }

  /**
   * Vérifier si une clé existe et est valide
   */
  has(key: string): boolean {
    return this.get(key) !== null;
  }

  /**
   * Supprimer une entrée du cache
   */
  delete(key: string): void {
    this.cache.delete(key);
  }

  /**
   * Vider tout le cache
   */
  clear(): void {
    this.cache.clear();
  }

  /**
   * Générer une clé pour les événements d'un mois
   */
  getMonthKey(year: number, month: number): string {
    return `calendar_month_${year}_${month}`;
  }

  /**
   * Générer une clé pour une conversation
   */
  getConversationKey(userId: number): string {
    return `chat_conversation_${userId}`;
  }

  /**
   * Générer une clé pour les messages d'une salle
   */
  getRoomMessagesKey(roomId: number, page: number = 1): string {
    return `chat_room_messages_${roomId}_page_${page}`;
  }
}

