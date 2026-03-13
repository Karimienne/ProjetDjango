import { Injectable } from '@angular/core';
import { Observable, Subject } from 'rxjs';
import { environment } from '../../environments/environment';

export interface WebSocketMessage {
  type: string;
  message?: string;
  username?: string;
  user_id?: number;
  title?: string;
  notification_type?: string;
}

@Injectable({
  providedIn: 'root'
})
export class WebSocketService {
  private socket: WebSocket | null = null;
  private messagesSubject = new Subject<WebSocketMessage>();

  constructor() {}

  connectToChat(roomId: string | number): Observable<WebSocketMessage> {
    this.disconnect();

    const wsUrl = `ws://${environment.wsHost}/ws/chat/${roomId}/`;
    this.socket = new WebSocket(wsUrl);

    this.socket.onopen = () => {
      console.log('WebSocket connecte au chat');
    };

    this.socket.onmessage = (event) => {
      const data = JSON.parse(event.data);
      this.messagesSubject.next(data);
    };

    this.socket.onerror = (error) => {
      console.error('Erreur WebSocket:', error);
    };

    this.socket.onclose = () => {
      console.log('WebSocket deconnecte');
    };

    return this.messagesSubject.asObservable();
  }

  connectToNotifications(userId: string | number): Observable<WebSocketMessage> {
    this.disconnect();

    const wsUrl = `ws://${environment.wsHost}/ws/notifications/${userId}/`;
    this.socket = new WebSocket(wsUrl);

    this.socket.onopen = () => {
      console.log('WebSocket connecte aux notifications');
    };

    this.socket.onmessage = (event) => {
      const data = JSON.parse(event.data);
      this.messagesSubject.next(data);
    };

    this.socket.onerror = (error) => {
      console.error('Erreur WebSocket notifications:', error);
    };

    this.socket.onclose = () => {
      console.log('WebSocket notifications deconnecte');
    };

    return this.messagesSubject.asObservable();
  }

  sendMessage(message: string, userId?: number): void {
    if (this.socket && this.socket.readyState === WebSocket.OPEN) {
      this.socket.send(JSON.stringify({
        message,
        user_id: userId
      }));
    }
  }

  disconnect(): void {
    if (this.socket) {
      this.socket.close();
      this.socket = null;
    }
  }

  isConnected(): boolean {
    return this.socket !== null && this.socket.readyState === WebSocket.OPEN;
  }
}

