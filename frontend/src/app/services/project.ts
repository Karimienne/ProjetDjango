import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable, map } from 'rxjs';
import { environment } from '../../environments/environment';

/** Interface projet */
export interface Project {
  id?: number;
  title: string;
  name?: string; // Alias pour title
  description?: string;
  start_date?: string;
  end_date?: string;
  status?: 'planning' | 'active' | 'completed';
  owner?: number;
  creator?: number;
  creator_name?: string;
  members?: number[];
  members_details?: ProjectMember[];
  tasks?: any[];
  statistics?: {
    total: number;
    todo: number;
    in_progress: number;
    done: number;
    completion_percentage: number;
  };
  created_at?: string;
  updated_at?: string;
}

/** Interface membre de projet */
export interface ProjectMember {
  id: number;
  username: string;
  email: string;
  role?: string;
}

/**
 * Service des projets
 * Gère: création, modification, suppression, gestion des membres
 */
@Injectable({
  providedIn: 'root'
})
export class ProjectService {
  private apiUrl = `${environment.apiUrl}/api/${environment.endpoints.projets}`;

  constructor(private http: HttpClient) {}

  /**
   * Récupère tous les projets
   */
  getProjects(): Observable<Project[]> {
    return this.http.get<any>(this.apiUrl).pipe(
      map(response => this.parseProjectResponse(response))
    );
  }

  /**
   * Récupère un projet par ID
   */
  getProject(id: number): Observable<Project> {
    return this.http.get<Project>(`${this.apiUrl}${id}/`);
  }

  /**
   * Crée un nouveau projet
   */
  createProject(projectData: Partial<Project>): Observable<Project> {
    return this.http.post<Project>(this.apiUrl, projectData);
  }

  /**
   * Modifie un projet existant
   */
  updateProject(id: number, projectData: Partial<Project>): Observable<Project> {
    return this.http.put<Project>(`${this.apiUrl}${id}/`, projectData);
  }

  /**
   * Supprime un projet
   */
  deleteProject(id: number): Observable<void> {
    return this.http.delete<void>(`${this.apiUrl}${id}/`);
  }

  /**
   * Ajoute un membre au projet
   */
  addMember(projectId: number, userId: number): Observable<any> {
    return this.http.post(`${this.apiUrl}${projectId}/add_member/`, { user_id: userId });
  }

  /**
   * Retire un membre du projet
   */
  removeMember(projectId: number, userId: number): Observable<any> {
    return this.http.post(`${this.apiUrl}${projectId}/remove_member/`, { user_id: userId });
  }

  /**
   * Récupère les membres d'un projet
   */
  getMembers(projectId: number): Observable<ProjectMember[]> {
    return this.http.get<ProjectMember[]>(`${this.apiUrl}${projectId}/members/`);
  }

  /**
   * Parse une réponse API projets (peut être pagée)
   */
  private parseProjectResponse(response: any): Project[] {
    if (response?.results && Array.isArray(response.results)) {
      return response.results;
    }
    return Array.isArray(response) ? response : [];
  }
}
