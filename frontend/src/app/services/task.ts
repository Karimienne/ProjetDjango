import { Injectable } from '@angular/core';
import { HttpClient, HttpParams } from '@angular/common/http';
import { Observable, map } from 'rxjs';
import { environment } from '../../environments/environment';

/** Interface tâche */
export interface Task {
  id?: number;
  title: string;
  description: string;
  deadline: string;
  status: 'todo' | 'in_progress' | 'done';
  project: number;
  project_name?: string;
  assigned_to: number;
  assigned_to_name?: string;
  created_at?: string;
  completed_at?: string;
  is_overdue?: boolean;
}

/** Filtres pour les tâches */
export interface TaskFilter {
  status?: string;
  project?: number;
  assigned_to?: number;
  deadline_from?: string;
  deadline_to?: string;
  is_overdue?: boolean;
  search?: string;
  period?: 'quarter' | 'year';
}

/**
 * Service des tâches
 * Gère: création, modification, suppression, filtrage de tâches
 */
@Injectable({
  providedIn: 'root'
})
export class TaskService {
  private apiUrl = `${environment.apiUrl}/api/${environment.endpoints.taches}`;

  constructor(private http: HttpClient) {}

  /**
   * Récupère toutes les tâches avec filtres optionnels
   */
  getTasks(filters?: TaskFilter): Observable<Task[]> {
    let params = new HttpParams();

    if (filters) {
      if (filters.status) params = params.set('status', filters.status);
      if (filters.project) params = params.set('project', filters.project.toString());
      if (filters.assigned_to) params = params.set('assigned_to', filters.assigned_to.toString());
      if (filters.deadline_from) params = params.set('deadline_from', filters.deadline_from);
      if (filters.deadline_to) params = params.set('deadline_to', filters.deadline_to);
      if (filters.is_overdue !== undefined) params = params.set('is_overdue', filters.is_overdue.toString());
      if (filters.search) params = params.set('search', filters.search);
      if (filters.period) params = params.set('period', filters.period);
    }

    return this.http.get<any>(this.apiUrl, { params }).pipe(
      map(response => this.parseTaskResponse(response))
    );
  }

  /**
   * Récupère une tâche par ID
   */
  getTask(id: number): Observable<Task> {
    return this.http.get<Task>(`${this.apiUrl}${id}/`);
  }

  /**
   * Crée une nouvelle tâche
   */
  createTask(task: Partial<Task>): Observable<Task> {
    return this.http.post<Task>(this.apiUrl, task);
  }

  /**
   * Modifie une tâche existante
   */
  updateTask(id: number, task: Partial<Task>): Observable<Task> {
    return this.http.put<Task>(`${this.apiUrl}${id}/`, task);
  }

  /**
   * Mise à jour partielle d'une tâche
   */
  patchTask(id: number, data: Partial<Task>): Observable<Task> {
    return this.http.patch<Task>(`${this.apiUrl}${id}/`, data);
  }

  /**
   * Supprime une tâche
   */
  deleteTask(id: number): Observable<void> {
    return this.http.delete<void>(`${this.apiUrl}${id}/`);
  }

  /**
   * Récupère les tâches assignées à l'utilisateur connecté
   */
  getMyTasks(): Observable<Task[]> {
    return this.http.get<any>(`${this.apiUrl}my_tasks/`).pipe(
      map(response => this.parseTaskResponse(response))
    );
  }

  /**
   * Récupère les tâches en retard
   */
  getOverdueTasks(): Observable<Task[]> {
    return this.http.get<any>(`${this.apiUrl}overdue/`).pipe(
      map(response => this.parseTaskResponse(response))
    );
  }

  /**
   * Récupère les tâches d'un projet spécifique
   */
  getTasksByProject(projectId: number): Observable<Task[]> {
    return this.http.get<any>(`${this.apiUrl}by_project/`, {
      params: new HttpParams().set('project_id', projectId.toString())
    }).pipe(
      map(response => this.parseTaskResponse(response))
    );
  }

  /**
   * Met à jour le statut d'une tâche
   */
  updateStatus(id: number, status: 'todo' | 'in_progress' | 'done'): Observable<Task> {
    return this.http.post<Task>(`${this.apiUrl}${id}/update_status/`, { status });
  }

  /**
   * Parse une réponse API tâches (peut être pagée ou simple array)
   */
  private parseTaskResponse(response: any): Task[] {
    if (response?.results && Array.isArray(response.results)) {
      return response.results;
    }
    return Array.isArray(response) ? response : [];
  }
}
