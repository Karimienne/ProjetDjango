import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { tap, switchMap } from 'rxjs/operators';
import { Observable, BehaviorSubject } from 'rxjs';
import { environment } from '../../environments/environment';

/** Réponse du serveur avec tokens d'authentification */
interface TokenResponse {
  access: string;
  refresh: string;
}

/** Profil utilisateur */
interface UserProfile {
  id: number;
  username: string;
  email: string;
  role: 'student' | 'professor';
  avatar_url?: string;
  first_name?: string;
  last_name?: string;
}

/**
 * Service d'authentification
 * Gère: connexion/déconnexion, tokens, données utilisateur
 */
@Injectable({
  providedIn: 'root'
})
export class AuthService {

  private tokenUrl = `${environment.apiUrl}/api/${environment.endpoints.authentification}`;
  private refreshUrl = `${environment.apiUrl}/api/${environment.endpoints.tokenRefresh}`;
  private profileUrl = `${environment.apiUrl}/api/${environment.endpoints.utilisateurs}profile/`;
  private avatarUrlSubject = new BehaviorSubject<string | null>(null);

  avatarUrl$ = this.avatarUrlSubject.asObservable();

  constructor(private http: HttpClient) {}

  /**
   * Connexion utilisateur
   */
  login(username: string, password: string): Observable<UserProfile> {
    return this.http.post<TokenResponse>(this.tokenUrl, { username, password })
      .pipe(
        tap(response => this.storeTokens(response)),
        switchMap(() => this.fetchAndStoreProfile())
      );
  }

  /**
   * Récupère et stocke le profil utilisateur
   */
  private fetchAndStoreProfile(): Observable<UserProfile> {
    return this.http.get<UserProfile>(this.profileUrl).pipe(
      tap(user => {
        localStorage.setItem('user', JSON.stringify(user));
        if (user.avatar_url) {
          this.avatarUrlSubject.next(user.avatar_url);
        }
      })
    );
  }

  /**
   * Stocke les tokens
   */
  private storeTokens(response: TokenResponse): void {
    localStorage.setItem('access', response.access);
    localStorage.setItem('refresh', response.refresh);
  }

  /**
   * Met à jour l'avatar
   */
  updateUserAvatar(avatarUrl: string): void {
    this.avatarUrlSubject.next(avatarUrl);
    const user = this.getStoredUser();
    if (user) {
      user.avatar_url = avatarUrl;
      localStorage.setItem('user', JSON.stringify(user));
    }
  }

  /**
   * Déconnexion
   */
  logout(): void {
    localStorage.clear();
    this.avatarUrlSubject.next(null);
  }

  /**
   * Vérifie si connecté
   */
  isLoggedIn(): boolean {
    return !!localStorage.getItem('access');
  }

  /**
   * Obtient le token d'accès
   */
  getToken(): string | null {
    return localStorage.getItem('access');
  }

  /**
   * Obtient le token de rafraîchissement
   */
  getRefreshToken(): string | null {
    return localStorage.getItem('refresh');
  }

  /**
   * Obtient l'utilisateur stocké
   */
  getStoredUser(): UserProfile | null {
    const user = localStorage.getItem('user');
    return user ? JSON.parse(user) : null;
  }

  /**
   * Obtient l'ID utilisateur (extrait du stockage unique)
   */
  getUserId(): number | null {
    return this.getStoredUser()?.id ?? null;
  }

  /**
   * Obtient le rôle (extrait du stockage unique)
   */
  getRole(): string | null {
    return this.getStoredUser()?.role ?? null;
  }

  /**
   * Vérifie si professeur
   */
  isProfessor(): boolean {
    return this.getRole() === 'professor';
  }

  /**
   * Vérifie si étudiant
   */
  isStudent(): boolean {
    return this.getRole() === 'student';
  }

  /**
   * Rafraîchit le token
   */
  refreshToken(): Observable<TokenResponse> {
    const refresh = this.getRefreshToken();
    if (!refresh) {
      throw new Error('Pas de token de rafraîchissement');
    }
    return this.http.post<TokenResponse>(this.refreshUrl, { refresh })
      .pipe(
        tap(response => this.storeTokens(response))
      );
  }
}
