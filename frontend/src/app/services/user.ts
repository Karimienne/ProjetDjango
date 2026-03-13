import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable, BehaviorSubject, tap, map } from 'rxjs';
import { environment } from '../../environments/environment';

/** Interface utilisateur */
export interface User {
  id: number;
  username: string;
  email: string;
  role: 'student' | 'professor';
  avatar_url?: string;
  first_name?: string;
  last_name?: string;
  bio?: string;
  phone?: string;
  is_online?: boolean;
  last_seen?: string;
}

/** Statistiques de l'utilisateur */
export interface UserStatistics {
  total_tasks: number;
  completed_count: number;
  on_time_count: number;
  percentage: number;
  prime: number;
  period: string;
}

/** Données d'inscription */
export interface RegisterData {
  username: string;
  email: string;
  password: string;
  password_confirm: string;
  role: 'student' | 'professor';
  first_name?: string;
  last_name?: string;
}

/**
 * Service utilisateur
 * Gère: profil, enregistrement, statistiques, avatars
 */
@Injectable({
  providedIn: 'root'
})
export class UserService {
  private registerUrl = `${environment.apiUrl}/api/${environment.endpoints.inscription}`;
  private usersUrl = `${environment.apiUrl}/api/${environment.endpoints.utilisateurs}`;
  private currentUserSubject = new BehaviorSubject<User | null>(null);

  /** Observable du profil utilisateur courant */
  currentUser$ = this.currentUserSubject.asObservable();

  constructor(private http: HttpClient) {}

  /**
   * Enregistre un nouvel utilisateur
   */
  register(data: RegisterData): Observable<User> {
    return this.http.post<User>(this.registerUrl, data);
  }

  /**
   * Récupère le profil de l'utilisateur connecté
   */
  getProfile(): Observable<User> {
    return this.http.get<User>(`${this.usersUrl}profile/`).pipe(
      tap(user => this.currentUserSubject.next(user))
    );
  }

  /**
   * Met à jour le profil utilisateur
   */
  updateProfile(data: Partial<User>, avatarFile?: File): Observable<User> {
    const formData = new FormData();

    // Ajouter les champs simples
    if (data.email) formData.append('email', data.email);
    if (data.first_name) formData.append('first_name', data.first_name);
    if (data.last_name) formData.append('last_name', data.last_name);
    if (data.bio) formData.append('bio', data.bio);
    if (data.phone) formData.append('phone', data.phone);

    // Ajouter l'avatar si fourni
    if (avatarFile) {
      formData.append('avatar', avatarFile);
    }

    return this.http.patch<User>(`${this.usersUrl}profile/`, formData).pipe(
      tap(user => this.currentUserSubject.next(user))
    );
  }

  /**
   * Télécharge un avatar pour l'utilisateur courant
   */
  uploadAvatar(avatarFile: File): Observable<User> {
    const formData = new FormData();
    formData.append('avatar', avatarFile);
    return this.http.patch<User>(`${this.usersUrl}profile/`, formData).pipe(
      tap(user => this.currentUserSubject.next(user))
    );
  }

  /**
   * Change le mot de passe
   */
  changePassword(oldPassword: string, newPassword: string): Observable<any> {
    return this.http.post(`${this.usersUrl}change_password/`, {
      old_password: oldPassword,
      new_password: newPassword
    });
  }

  /**
   * Récupère les statistiques de l'utilisateur
   */
  getStatistics(period: 'all' | 'quarter' | 'year' = 'all'): Observable<UserStatistics> {
    return this.http.get<UserStatistics>(`${this.usersUrl}statistics/`, {
      params: { period }
    });
  }

  /**
   * Récupère la liste des utilisateurs
   */
  getUsers(role?: 'student' | 'professor'): Observable<User[]> {
    const params: any = {};
    if (role) {
      params.role = role;
    }
    return this.http.get<any>(this.usersUrl, { params }).pipe(
      map(response => this.parseUserResponse(response))
    );
  }

  /**
   * Récupère un utilisateur spécifique
   */
  getUser(id: number): Observable<User> {
    return this.http.get<User>(`${this.usersUrl}${id}/`);
  }

  /**
   * Vérifie si l'utilisateur courant est professeur
   */
  isProfessor(): boolean {
    return this.currentUserSubject.value?.role === 'professor';
  }

  /**
   * Vérifie si l'utilisateur courant est étudiant
   */
  isStudent(): boolean {
    return this.currentUserSubject.value?.role === 'student';
  }

  /**
   * Récupère l'utilisateur courant
   */
  getCurrentUser(): User | null {
    return this.currentUserSubject.value;
  }

  /**
   * Efface l'utilisateur courant
   */
  clearCurrentUser(): void {
    this.currentUserSubject.next(null);
  }

  /**
   * Parse une réponse API utilisateurs (peut être pagée)
   */
  private parseUserResponse(response: any): User[] {
    if (response?.results && Array.isArray(response.results)) {
      return response.results;
    }
    return Array.isArray(response) ? response : [];
  }
}
