import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable, of, tap } from 'rxjs';
import { environment } from '../../environments/environment';
import { User } from './user';
import { CacheService } from './cache';

/** Interface salon de chat */
export interface ChatRoom {
  id: number;
  name: string;
  project?: number;
  participants: number[];
  participants_detail?: User[];
  last_message?: Message;
  created_at: string;
}

/** Interface message de salon */
export interface Message {
  id: number;
  room: number;
  sender: number;
  sender_detail?: User;
  content: string;
  created_at: string;
  is_read: boolean;
}

/** Interface message direct */
export interface DirectMessage {
  id: number;
  sender: number;
  sender_detail?: User;
  receiver: number;
  receiver_detail?: User;
  content: string;
  created_at: string;
  is_read: boolean;
}

/**
 * Service de chat
 * Gère: salons, messages, conversations directes
 */
@Injectable({
  providedIn: 'root'
})
export class ChatService {
  private chatRoomsUrl = `${environment.apiUrl}/api/${environment.endpoints.salonsChat}`;
  private directMessagesUrl = `${environment.apiUrl}/api/${environment.endpoints.messagesDirects}`;
  private cacheTimeout = 2 * 60 * 1000; // 2 minutes

  constructor(
    private http: HttpClient,
    private cacheService: CacheService
  ) {}

  // ===== SALONS DE CHAT =====

  /**
   * Récupère tous les salons
   */
  getChatRooms(): Observable<any> {
    return this.http.get<any>(this.chatRoomsUrl);
  }

  /**
   * Récupère un salon spécifique
   */
  getChatRoom(id: number): Observable<ChatRoom> {
    return this.http.get<ChatRoom>(`${this.chatRoomsUrl}${id}/`);
  }

  /**
   * Crée un nouveau salon
   */
  createChatRoom(name: string, projectId?: number): Observable<ChatRoom> {
    return this.http.post<ChatRoom>(this.chatRoomsUrl, {
      name,
      project: projectId
    });
  }

  /**
   * Récupère les messages d'un salon (avec cache)
   */
  getRoomMessages(roomId: number): Observable<Message[]> {
    const cacheKey = this.cacheService.getRoomMessagesKey(roomId);
    const cached = this.cacheService.get<Message[]>(cacheKey);

    if (cached) {
      return of(cached);
    }

    return this.http.get<Message[]>(`${this.chatRoomsUrl}${roomId}/messages/`).pipe(
      tap(messages => this.cacheService.set(cacheKey, messages, this.cacheTimeout))
    );
  }

  /**
   * Envoie un message dans un salon
   */
  sendRoomMessage(roomId: number, content: string): Observable<Message> {
    return this.http.post<Message>(`${this.chatRoomsUrl}${roomId}/send_message/`, { content });
  }

  /**
   * Rejoint un salon
   */
  joinRoom(roomId: number): Observable<any> {
    return this.http.post(`${this.chatRoomsUrl}${roomId}/join/`, {});
  }

  /**
   * Quitte un salon
   */
  leaveRoom(roomId: number): Observable<any> {
    return this.http.post(`${this.chatRoomsUrl}${roomId}/leave/`, {});
  }

  /**
   * Ajoute un membre au salon
   */
  addMember(roomId: number, userId: number): Observable<any> {
    return this.http.post(`${this.chatRoomsUrl}${roomId}/add_member/`, { user_id: userId });
  }

  /**
   * Retire un membre du salon
   */
  removeMember(roomId: number, userId: number): Observable<any> {
    return this.http.post(`${this.chatRoomsUrl}${roomId}/remove_member/`, { user_id: userId });
  }

  /**
   * Récupère les membres d'un salon
   */
  getRoomMembers(roomId: number): Observable<User[]> {
    return this.http.get<User[]>(`${this.chatRoomsUrl}${roomId}/members/`);
  }

  // ===== MESSAGES DIRECTS =====

  /**
   * Récupère tous les messages directs
   */
  getDirectMessages(): Observable<any> {
    return this.http.get<any>(this.directMessagesUrl);
  }

  /**
   * Récupère une conversation avec un utilisateur (avec cache)
   */
  getConversation(userId: number): Observable<DirectMessage[]> {
    const cacheKey = this.cacheService.getConversationKey(userId);
    const cached = this.cacheService.get<DirectMessage[]>(cacheKey);

    if (cached) {
      return of(cached);
    }

    return this.http.get<DirectMessage[]>(`${this.directMessagesUrl}conversation/`, {
      params: { user_id: userId.toString() }
    }).pipe(
      tap(messages => this.cacheService.set(cacheKey, messages, this.cacheTimeout))
    );
  }

  /**
   * Envoie un message direct
   */
  sendDirectMessage(receiverId: number, content: string): Observable<DirectMessage> {
    return this.http.post<DirectMessage>(`${this.directMessagesUrl}send/`, {
      receiver_id: receiverId,
      content
    });
  }

  /**
   * Récupère le compteur de messages non-lus
   */
  getUnreadCount(): Observable<{ unread_count: number }> {
    return this.http.get<{ unread_count: number }>(`${this.directMessagesUrl}unread_count/`);
  }

  /**
   * Marque les messages d'un utilisateur comme lus
   */
  markAsRead(senderId: number): Observable<any> {
    return this.http.post(`${this.directMessagesUrl}mark_read/`, { sender_id: senderId });
  }
}

