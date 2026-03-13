import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable, of, tap } from 'rxjs';
import { environment } from '../../environments/environment';
import { CacheService } from './cache';

/** Interface événement calendrier */
export interface CalendarEvent {
  id: number;
  title: string;
  description: string;
  event_type: 'task_deadline' | 'project_milestone' | 'meeting' | 'reminder';
  start_datetime: string;
  end_datetime?: string;
  all_day: boolean;
  user: number;
  task?: number;
  project?: number;
  task_detail?: any;
  project_detail?: any;
  google_event_id?: string;
  color: string;
  created_at: string;
  updated_at: string;
}

/** Interface création événement calendrier */
export interface CreateCalendarEvent {
  title: string;
  description?: string;
  event_type: string;
  start_datetime: string;
  end_datetime?: string;
  all_day?: boolean;
  task?: number;
  project?: number;
  color?: string;
}

/**
 * Service du calendrier
 * Gère: événements, synchronisation avec tâches, cache
 */
@Injectable({
  providedIn: 'root'
})
export class CalendarService {
  private apiUrl = `${environment.apiUrl}/api/${environment.endpoints.calendrier}`;
  private cacheTimeout = 5 * 60 * 1000; // 5 minutes

  constructor(
    private http: HttpClient,
    private cacheService: CacheService
  ) {}

  /**
   * Récupère tous les événements
   */
  getEvents(): Observable<any> {
    return this.http.get<any>(this.apiUrl);
  }

  /**
   * Récupère un événement spécifique
   */
  getEvent(id: number): Observable<CalendarEvent> {
    return this.http.get<CalendarEvent>(`${this.apiUrl}${id}/`);
  }

  /**
   * Crée un nouvel événement
   */
  createEvent(event: CreateCalendarEvent): Observable<CalendarEvent> {
    return this.http.post<CalendarEvent>(this.apiUrl, event).pipe(
      tap(() => this.invalidateMonthCache())
    );
  }

  /**
   * Met à jour un événement
   */
  updateEvent(id: number, event: Partial<CreateCalendarEvent>): Observable<CalendarEvent> {
    return this.http.patch<CalendarEvent>(`${this.apiUrl}${id}/`, event).pipe(
      tap(() => this.invalidateMonthCache())
    );
  }

  /**
   * Supprime un événement
   */
  deleteEvent(id: number): Observable<void> {
    return this.http.delete<void>(`${this.apiUrl}${id}/`).pipe(
      tap(() => this.invalidateMonthCache())
    );
  }

  /**
   * Récupère les événements d'un mois (avec cache)
   */
  getMonthEvents(year: number, month: number): Observable<CalendarEvent[]> {
    const cacheKey = this.cacheService.getMonthKey(year, month);
    const cached = this.cacheService.get<CalendarEvent[]>(cacheKey);

    if (cached) {
      return of(cached);
    }

    return this.http.get<CalendarEvent[]>(`${this.apiUrl}month/`, {
      params: { year: year.toString(), month: month.toString() }
    }).pipe(
      tap(events => this.cacheService.set(cacheKey, events, this.cacheTimeout))
    );
  }

  /**
   * Récupère les événements de la semaine
   */
  getWeekEvents(): Observable<CalendarEvent[]> {
    return this.http.get<CalendarEvent[]>(`${this.apiUrl}week/`);
  }

  /**
   * Récupère les prochains événements
   */
  getUpcomingEvents(): Observable<CalendarEvent[]> {
    return this.http.get<CalendarEvent[]>(`${this.apiUrl}upcoming/`);
  }

  /**
   * Récupère les événements d'une plage de dates
   */
  getRangeEvents(start: string, end: string): Observable<CalendarEvent[]> {
    return this.http.get<CalendarEvent[]>(`${this.apiUrl}range/`, {
      params: { start, end }
    });
  }

  /**
   * Synchronise les tâches vers le calendrier
   */
  syncTasksToCalendar(): Observable<{ message: string; count: number }> {
    return this.http.post<{ message: string; count: number }>(`${this.apiUrl}sync_tasks/`, {}).pipe(
      tap(() => this.invalidateMonthCache())
    );
  }

  /**
   * Invalide le cache du mois courant
   */
  private invalidateMonthCache(): void {
    const now = new Date();
    const cacheKey = this.cacheService.getMonthKey(now.getFullYear(), now.getMonth() + 1);
    this.cacheService.delete(cacheKey);
  }
}
