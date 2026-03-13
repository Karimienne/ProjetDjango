import { Component, OnInit, OnDestroy } from '@angular/core';
import { RouterOutlet, RouterModule, Router } from '@angular/router';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Subscription } from 'rxjs';
import { AuthService } from './services/auth';
import { NotificationService } from './services/notification';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [RouterOutlet, RouterModule, CommonModule, FormsModule],
  templateUrl: './app.html',
  styleUrl: './app.css'
})
export class App implements OnInit, OnDestroy {
  titre = 'Gestion des Tâches ESMT';
  compteurNotifications = 0;
  rechercheTexte = '';
  avatarUrl: string | null = null;
  private notifSubscription?: Subscription;
  private avatarSubscription?: Subscription;

  constructor(
    public authService: AuthService,
    private notificationService: NotificationService,
    private router: Router
  ) {}

  ngOnInit(): void {
    if (this.authService.isLoggedIn()) {
      // S'abonner aux notifications
      this.notifSubscription = this.notificationService.compteurNonLu$.subscribe((count: number) => {
        this.compteurNotifications = count;
      });
      this.notificationService.refreshUnreadCount();

      // S'abonner aux changements d'avatar
      this.avatarSubscription = this.authService.avatarUrl$.subscribe(url => {
        this.avatarUrl = url;
      });

      // Charger l'avatar initial
      const user = this.authService.getStoredUser();
      if (user?.avatar_url) {
        this.avatarUrl = user.avatar_url;
      }
    }
  }

  ngOnDestroy(): void {
    this.notifSubscription?.unsubscribe();
    this.avatarSubscription?.unsubscribe();
  }

  deconnexion(): void {
    this.authService.logout();
    this.router.navigate(['/login']);
  }

  rechercher(): void {
    if (this.rechercheTexte.trim()) {
      this.router.navigate(['/tasks'], {
        queryParams: { search: this.rechercheTexte.trim() }
      });
    }
  }

  onRechercheKeyup(event: KeyboardEvent): void {
    if (event.key === 'Enter') {
      this.rechercher();
    }
  }

  getRole(): string {
    return this.authService.getRole() === 'professor' ? 'Professeur' : 'Etudiant';
  }

  getNomUtilisateur(): string {
    const user = this.authService.getStoredUser();
    return user?.username || '';
  }
}
