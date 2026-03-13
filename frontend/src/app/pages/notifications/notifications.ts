import { Component, OnInit, ChangeDetectionStrategy, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterModule } from '@angular/router';
import { NotificationService, Notification } from '../../services/notification';

/**
 * Composant Notifications
 * Affiche la liste des notifications de l'utilisateur
 */
@Component({
  selector: 'app-notifications',
  standalone: true,
  imports: [CommonModule, RouterModule],
  templateUrl: './notifications.html',
  styleUrl: './notifications.css',
  changeDetection: ChangeDetectionStrategy.OnPush
})
export class NotificationsComponent implements OnInit {
  notifications: Notification[] = [];
  isLoading = true;

  /** Correspondance type de notification -> icône Bootstrap */
  private readonly iconMap: Record<string, string> = {
    reminder: 'bi-bell',
    deadline: 'bi-clock',
    assignment: 'bi-person-plus',
    completion: 'bi-check-circle'
  };

  constructor(
    private notificationService: NotificationService,
    private cdr: ChangeDetectorRef
  ) {}

  ngOnInit(): void {
    this.loadNotifications();
  }

  /**
   * Charge toutes les notifications depuis l'API
   */
  loadNotifications(): void {
    this.isLoading = true;
    this.notificationService.getNotifications().subscribe({
      next: (notifications) => {
        this.notifications = notifications;
        this.isLoading = false;
        this.cdr.markForCheck();
      },
      error: () => {
        this.notifications = [];
        this.isLoading = false;
        this.cdr.markForCheck();
      }
    });
  }

  /**
   * Marque une notification comme lue
   */
  markAsRead(notification: Notification): void {
    if (notification.is_read) return;

    this.notificationService.markAsRead(notification.id).subscribe({
      next: () => {
        notification.is_read = true;
        this.cdr.markForCheck();
      }
    });
  }

  /**
   * Marque toutes les notifications comme lues
   */
  markAllAsRead(): void {
    this.notificationService.markAllAsRead().subscribe({
      next: () => {
        this.notifications.forEach(n => n.is_read = true);
        this.cdr.markForCheck();
      }
    });
  }

  /**
   * Obtient l'icône pour un type de notification
   */
  getNotificationIcon(type: string): string {
    return this.iconMap[type] || 'bi-info-circle';
  }

  /**
   * Formate une date ISO en format lisible FR
   */
  formatDate(dateString: string): string {
    try {
      const date = new Date(dateString);
      return date.toLocaleDateString('fr-FR', {
        day: '2-digit',
        month: '2-digit',
        year: 'numeric',
        hour: '2-digit',
        minute: '2-digit'
      });
    } catch {
      return dateString;
    }
  }

  /**
   * Vérifie s'il y a des notifications
   */
  get hasNotifications(): boolean {
    return this.notifications.length > 0;
  }
}
