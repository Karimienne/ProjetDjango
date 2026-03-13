import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable, BehaviorSubject, interval } from 'rxjs';
import { tap, switchMap, map } from 'rxjs/operators';
import { environment } from '../../environments/environment';

/** Interface de notification */
export interface Notification {
  id: number;
  notification_type: string;
  title: string;
  message: string;
  task?: number;
  task_title?: string;
  is_read: boolean;
  is_email_sent: boolean;
  created_at: string;
}

/**
 * Service des notifications
 * Gère: récupération, marquage comme lus, compteur des non-lus
 */
@Injectable({
  providedIn: 'root'
})
export class NotificationService {
  private apiUrl = `${environment.apiUrl}/api/${environment.endpoints.notifications}`;
  private unreadCountSubject = new BehaviorSubject<number>(0);

  unreadCount$ = this.unreadCountSubject.asObservable();
  compteurNonLu$ = this.unreadCountSubject.asObservable();

  constructor(private http: HttpClient) {}

  /**
   * Récupère toutes les notifications
   */
  getNotifications(): Observable<Notification[]> {
    return this.http.get<any>(this.apiUrl).pipe(
      map(response => this.parseResponse(response))
    );
  }

  /**
   * Récupère le nombre exact de notifications non-lues
   */
  getUnreadCount(): Observable<{unread_count: number}> {
    return this.http.get<{unread_count: number}>(`${this.apiUrl}unread_count/`).pipe(
      tap(response => this.unreadCountSubject.next(response.unread_count))
    );
  }

  /**
   * Récupère les notifications non-lues
   */
  getUnreadNotifications(): Observable<Notification[]> {
    return this.http.get<any>(`${this.apiUrl}unread/`).pipe(
      map(response => this.parseResponse(response)),
      tap(notifications => this.unreadCountSubject.next(notifications.length))
    );
  }

  /**
   * Marque une notification comme lue
   */
  markAsRead(id: number): Observable<any> {
    return this.http.post(`${this.apiUrl}${id}/mark_read/`, {}).pipe(
      tap(() => this.decrementUnreadCount())
    );
  }

  /**
   * Marque toutes les notifications comme lues
   */
  markAllAsRead(): Observable<any> {
    return this.http.post(`${this.apiUrl}mark_all_read/`, {}).pipe(
      tap(() => this.unreadCountSubject.next(0))
    );
  }

  /**
   * Rafraîchit le compteur des non-lus
   */
  refreshUnreadCount(): void {
    this.getUnreadCount().subscribe();
  }

  /**
   * Démarre le polling automatique des notifications (toutes les 60s)
   */
  startPolling(): Observable<Notification[]> {
    return interval(60000).pipe(
      switchMap(() => this.getUnreadNotifications())
    );
  }

  /**
   * Parse une réponse API (peut être pagée ou simple array)
   */
  private parseResponse(response: any): Notification[] {
    if (response?.results && Array.isArray(response.results)) {
      return response.results;
    }
    return Array.isArray(response) ? response : [];
  }

  /**
   * Décrémente le compteur des non-lus
   */
  private decrementUnreadCount(): void {
    const current = this.unreadCountSubject.value;
    if (current > 0) {
      this.unreadCountSubject.next(current - 1);
    }
  }
}
