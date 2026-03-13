import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { ActivatedRoute, RouterModule } from '@angular/router';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { forkJoin } from 'rxjs';
import { ProjectService, Project } from '../../services/project';
import { TaskService, Task } from '../../services/task';
import { UserService, User } from '../../services/user';

@Component({
  selector: 'app-project-detail',
  standalone: true,
  imports: [CommonModule, RouterModule, FormsModule],
  templateUrl: './project-detail.html',
  styleUrl: './project-detail.css'
})
export class ProjectDetailComponent implements OnInit {
  projet: Project | null = null;
  taches: Task[] = [];
  utilisateurs: User[] = [];
  utilisateurActuel: User | null = null;
  chargement = true;

  afficherModalTache = false;
  formulaireTache: Partial<Task> = {};
  erreurTache = '';

  afficherModalMembre = false;
  utilisateurSelectionne = 0;
  erreurMembre = '';

  private idProjet!: number;

  constructor(
    private route: ActivatedRoute,
    private projetService: ProjectService,
    private tacheService: TaskService,
    private utilisateurService: UserService,
    private cdr: ChangeDetectorRef
  ) {}

  ngOnInit(): void {
    this.idProjet = Number(this.route.snapshot.paramMap.get('id'));
    this.chargerDonnees();
  }

  // Getters pour mapper les propriétés du projet
  getProjetName(): string {
    if (!this.projet) return '';
    return (this.projet.name || this.projet.title) as string;
  }

  getCreatorName(): string {
    return this.projet?.creator_name || 'Inconnu';
  }

  chargerDonnees(): void {
    this.chargement = true;
    forkJoin({
      projet: this.projetService.getProject(this.idProjet),
      utilisateurs: this.utilisateurService.getUsers(),
      profil: this.utilisateurService.getProfile()
    }).subscribe({
      next: ({ projet, utilisateurs, profil }) => {
        this.projet = projet;
        this.taches = projet.tasks || [];
        this.utilisateurs = Array.isArray(utilisateurs) ? utilisateurs : [];
        this.utilisateurActuel = profil;
        this.chargement = false;
        this.cdr.detectChanges();
      },
      error: () => {
        this.chargement = false;
        this.cdr.detectChanges();
      }
    });
  }

  rafraichirProjet(): void {
    this.projetService.getProject(this.idProjet).subscribe({
      next: (data) => {
        this.projet = data;
        this.taches = data.tasks || [];
        this.cdr.detectChanges();
      }
    });
  }

  getUtilisateursAssignables(): User[] {
    if (this.utilisateurActuel?.role === 'student') {
      return this.utilisateurs.filter(u => u.role === 'student');
    }
    return this.utilisateurs;
  }

  estCreateur(): boolean {
    return this.projet?.creator === this.utilisateurActuel?.id;
  }

  ouvrirModalTache(): void {
    this.formulaireTache = {
      title: '', description: '', deadline: '', status: 'todo',
      assigned_to: this.utilisateurActuel?.id || 0
    };
    this.erreurTache = '';
    this.afficherModalTache = true;
  }

  fermerModalTache(): void {
    this.afficherModalTache = false;
  }

  creerTache(): void {
    if (!this.projet?.id) {
      this.erreurTache = 'Projet invalide';
      return;
    }
    const donnees = {
      ...this.formulaireTache,
      project: this.projet.id,
      assigned_to: Number(this.formulaireTache.assigned_to)
    };

    this.tacheService.createTask(donnees).subscribe({
      next: (tache) => {
        this.taches.push(tache);
        this.fermerModalTache();
        this.cdr.detectChanges();
      },
      error: (err) => {
        this.erreurTache = err.error?.assigned_to || err.error?.detail || 'Erreur';
        this.cdr.detectChanges();
      }
    });
  }

  changerStatutTache(tache: Task, statut: 'todo' | 'in_progress' | 'done'): void {
    this.tacheService.updateStatus(tache.id!, statut).subscribe({
      next: (maj) => {
        const idx = this.taches.findIndex(t => t.id === tache.id);
        if (idx !== -1) this.taches[idx] = maj;
        this.cdr.detectChanges();
      }
    });
  }

  supprimerTache(tache: Task): void {
    if (confirm(`Supprimer "${tache.title}" ?`)) {
      this.tacheService.deleteTask(tache.id!).subscribe({
        next: () => {
          this.taches = this.taches.filter(t => t.id !== tache.id);
          this.cdr.detectChanges();
        }
      });
    }
  }

  getClasseStatut(statut: string): string {
    return { 'todo': 'bg-secondary', 'in_progress': 'bg-warning', 'done': 'bg-success' }[statut] || 'bg-secondary';
  }

  getLibelleStatut(statut: string): string {
    return { 'todo': 'A faire', 'in_progress': 'En cours', 'done': 'Termine' }[statut] || statut;
  }

  estEnRetard(tache: Task): boolean {
    return tache.status !== 'done' && new Date(tache.deadline) < new Date();
  }

  ouvrirModalMembre(): void {
    this.utilisateurSelectionne = 0;
    this.erreurMembre = '';
    this.afficherModalMembre = true;
  }

  fermerModalMembre(): void {
    this.afficherModalMembre = false;
  }

  getUtilisateursDisponibles(): User[] {
    if (!this.projet) return [];
    const membresIds = this.projet.members || [];
    return this.utilisateurs.filter(u =>
      u.id !== this.projet?.creator && !membresIds.includes(u.id)
    );
  }

  ajouterMembre(): void {
    if (!this.utilisateurSelectionne) {
      this.erreurMembre = 'Selectionnez un utilisateur';
      return;
    }

    if (!this.projet?.id) {
      this.erreurMembre = 'Projet invalide';
      return;
    }

    this.projetService.addMember(this.projet.id, this.utilisateurSelectionne).subscribe({
      next: () => {
        this.rafraichirProjet();
        this.fermerModalMembre();
      },
      error: (err) => {
        this.erreurMembre = err.error?.error || 'Erreur';
        this.cdr.detectChanges();
      }
    });
  }

  retirerMembre(userId: number): void {
    if (!this.projet) return;
    const membre = this.projet.members_details?.find((m: any) => m.id === userId);
    if (confirm(`Retirer ${membre?.username || 'ce membre'} ?`)) {
      this.projetService.removeMember(this.projet.id!, userId).subscribe({
        next: () => this.rafraichirProjet(),
        error: (err) => alert(err.error?.error || 'Erreur')
      });
    }
  }
}
