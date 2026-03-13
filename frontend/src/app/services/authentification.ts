import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { tap, switchMap } from 'rxjs/operators';
import { Observable, BehaviorSubject } from 'rxjs';
import { environment } from '../../environments/environment';

/** Réponse du serveur avec les tokens d'authentification */
interface RéponseToken {
  access: string;
  refresh: string;
}

/** Interface du profil utilisateur */
interface ProfilUtilisateur {
  id: number;
  nom_utilisateur: string;
  email: string;
  role: 'etudiant' | 'professeur';
  url_avatar?: string;
  prenom?: string;
  nom?: string;
}

/**
 * Service d'authentification - Gère la connexion, les tokens et les données utilisateur
 */
@Injectable({
  providedIn: 'root'
})
export class ServiceAuthentification {

  private urlToken = `${environment.apiUrl}/api/${environment.endpoints.authentification}`;
  private urlRafraichirToken = `${environment.apiUrl}/api/${environment.endpoints.tokenRefresh}`;
  private urlProfil = `${environment.apiUrl}/api/${environment.endpoints.utilisateurs}profile/`;
  private sujetUrlAvatar = new BehaviorSubject<string | null>(null);

  /** Observateur de l'URL de l'avatar */
  urlAvatar$ = this.sujetUrlAvatar.asObservable();

  constructor(private http: HttpClient) {}

  /**
   * Connexion avec identifiants
   * @param nomUtilisateur - Nom d'utilisateur
   * @param motDePasse - Mot de passe
   */
  connexion(nomUtilisateur: string, motDePasse: string): Observable<ProfilUtilisateur> {
    return this.http.post<RéponseToken>(this.urlToken, {
      username: nomUtilisateur,
      password: motDePasse
    })
      .pipe(
        tap(response => {
          this.conserverTokens(response);
        }),
        switchMap(() => this.chargerEtConserverProfil())
      );
  }

  /**
   * Charge le profil utilisateur depuis le serveur
   */
  private chargerEtConserverProfil(): Observable<ProfilUtilisateur> {
    return this.http.get<ProfilUtilisateur>(this.urlProfil).pipe(
      tap(utilisateur => {
        this.conserverUtilisateur(utilisateur);
        if (utilisateur.url_avatar) {
          this.sujetUrlAvatar.next(utilisateur.url_avatar);
        }
      })
    );
  }

  /**
   * Conserve les tokens en localStorage
   */
  private conserverTokens(response: RéponseToken): void {
    localStorage.setItem('access', response.access);
    localStorage.setItem('refresh', response.refresh);
  }

  /**
   * Conserve les données utilisateur en localStorage
   */
  private conserverUtilisateur(utilisateur: ProfilUtilisateur): void {
    localStorage.setItem('utilisateur', JSON.stringify(utilisateur));
  }

  /**
   * Met à jour l'avatar de l'utilisateur
   */
  mettreAJourAvatar(urlAvatar: string): void {
    this.sujetUrlAvatar.next(urlAvatar);
    const utilisateur = this.obtenirUtilisateurConserve();
    if (utilisateur) {
      utilisateur.url_avatar = urlAvatar;
      this.conserverUtilisateur(utilisateur);
    }
  }

  /** Déconnexion - efface les données stockées */
  deconnexion(): void {
    localStorage.clear();
  }

  /** Vérifie si l'utilisateur est connecté */
  estConnecte(): boolean {
    return !!localStorage.getItem('access');
  }

  /** Obtient le token d'accès */
  obtenirToken(): string | null {
    return localStorage.getItem('access');
  }

  /** Obtient le token de rafraîchissement */
  obtenirTokenRafraichissement(): string | null {
    return localStorage.getItem('refresh');
  }

  /** Obtient l'utilisateur stocké */
  obtenirUtilisateurConserve(): ProfilUtilisateur | null {
    const utilisateur = localStorage.getItem('utilisateur');
    return utilisateur ? JSON.parse(utilisateur) : null;
  }

  /** Obtient l'ID de l'utilisateur actuel */
  obtenirIdUtilisateur(): number | null {
    const utilisateur = this.obtenirUtilisateurConserve();
    return utilisateur ? utilisateur.id : null;
  }

  /** Obtient le rôle de l'utilisateur */
  obtenirRole(): 'etudiant' | 'professeur' | null {
    const utilisateur = this.obtenirUtilisateurConserve();
    return utilisateur ? utilisateur.role : null;
  }

  /** Vérifie si l'utilisateur est professeur */
  estProfesseur(): boolean {
    return this.obtenirRole() === 'professeur';
  }

  /** Vérifie si l'utilisateur est étudiant */
  estEtudiant(): boolean {
    return this.obtenirRole() === 'etudiant';
  }

  /** Rafraîchit le token d'accès */
  rafraichirToken(): Observable<RéponseToken> {
    const token = this.obtenirTokenRafraichissement();
    if (!token) {
      throw new Error('Aucun token de rafraîchissement disponible');
    }
    return this.http.post<RéponseToken>(this.urlRafraichirToken, { refresh: token })
      .pipe(
        tap(response => {
          this.conserverTokens(response);
        })
      );
  }
}

