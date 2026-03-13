import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterModule } from '@angular/router';
import { FormsModule } from '@angular/forms';
import { forkJoin } from 'rxjs';
import { TaskService, Task } from '../../services/task';
import { ProjectService } from '../../services/project';
import { UserService, User } from '../../services/user';

@Component({
  selector: 'app-board',
  standalone: true,
  imports: [CommonModule, RouterModule, FormsModule],
  templateUrl: './board.html',
  styleUrl: './board.css'
})
export class BoardComponent implements OnInit {
  // Colonnes Kanban
  tachesAFaire: Task[] = [];
  tachesEnCours: Task[] = [];
  tachesTerminees: Task[] = [];

  projets: any[] = [];
  utilisateurs: User[] = [];
  utilisateurActuel: User | null = null;

  chargement = true;
  projetSelectionne: number | null = null;

  // Modal création tâche
  afficherModalTache = false;
  nouvelleTache: Partial<Task> = {
    title: '',
    description: '',
    deadline: '',
    status: 'todo',
    project: 0,
    assigned_to: 0
  };
  erreurTache = '';

  constructor(
    private tacheService: TaskService,
    private projetService: ProjectService,
    private utilisateurService: UserService,
    private cdr: ChangeDetectorRef
  ) {}

  ngOnInit(): void {
    this.chargerDonnees();
  }

  /**
   * Charge toutes les données en parallèle pour éviter les multiples chargements
   */
  chargerDonnees(): void {
    this.chargement = true;

    forkJoin({
      profil: this.utilisateurService.getProfile(),
      utilisateurs: this.utilisateurService.getUsers(),
      projets: this.projetService.getProjects(),
      taches: this.tacheService.getMyTasks()
    }).subscribe({
      next: ({ profil, utilisateurs, projets, taches }) => {
        this.utilisateurActuel = profil;

        // Filtrer utilisateurs selon le rôle (étudiant ne voit que étudiants)
        if (profil.role === 'student') {
          this.utilisateurs = utilisateurs.filter(u => u.role === 'student');
        } else {
          this.utilisateurs = utilisateurs;
        }

        this.projets = projets;
        if (this.projets.length > 0 && !this.projetSelectionne) {
          this.projetSelectionne = this.projets[0].id;
        }

        // Distribuer les tâches par statut
        this.distribuerTaches(taches);
        this.chargement = false;
        this.cdr.detectChanges();
      },
      error: (err) => {
        console.error('Erreur chargement:', err);
        this.chargement = false;
        this.cdr.detectChanges();
      }
    });
  }

  /**
   * Distribue les tâches dans les colonnes Kanban
   */
  distribuerTaches(taches: Task[]): void {
    // Filtrer par projet si sélectionné
    let tachesFiltrees = taches;
    if (this.projetSelectionne) {
      tachesFiltrees = taches.filter(t => t.project === this.projetSelectionne);
    }

    this.tachesAFaire = tachesFiltrees.filter(t => t.status === 'todo');
    this.tachesEnCours = tachesFiltrees.filter(t => t.status === 'in_progress');
    this.tachesTerminees = tachesFiltrees.filter(t => t.status === 'done');
  }

  chargerUtilisateurs(): void {
    // Filtrer selon le rôle (étudiant ne voit que étudiants)
    const roleFiltre = this.utilisateurActuel?.role === 'student' ? 'student' : undefined;
    this.utilisateurService.getUsers(roleFiltre).subscribe({
      next: (users) => {
        this.utilisateurs = Array.isArray(users) ? users : [];
        this.cdr.detectChanges();
      },
      error: (err) => console.error('Erreur chargement utilisateurs:', err)
    });
  }

  chargerTaches(): void {
    this.chargement = true;

    this.tacheService.getMyTasks().subscribe({
      next: (taches) => {
        this.distribuerTaches(taches);
        this.chargement = false;
        this.cdr.detectChanges();
      },
      error: () => {
        this.tachesAFaire = [];
        this.tachesEnCours = [];
        this.tachesTerminees = [];
        this.chargement = false;
        this.cdr.detectChanges();
      }
    });
  }

  changerProjet(): void {
    this.chargerTaches();
  }

  // Changer le statut d'une tâche (drag & drop simulé)
  changerStatut(tache: Task, nouveauStatut: 'todo' | 'in_progress' | 'done'): void {
    if (tache.status === nouveauStatut) return;

    this.tacheService.updateStatus(tache.id!, nouveauStatut).subscribe({
      next: (tacheMaj) => {
        // Retirer de l'ancienne colonne
        this.retirerTacheDeColonne(tache);
        // Ajouter à la nouvelle colonne
        this.ajouterTacheAColonne(tacheMaj);
      },
      error: (err) => alert('Erreur: ' + (err.error?.detail || 'Impossible de changer le statut'))
    });
  }

  retirerTacheDeColonne(tache: Task): void {
    this.tachesAFaire = this.tachesAFaire.filter(t => t.id !== tache.id);
    this.tachesEnCours = this.tachesEnCours.filter(t => t.id !== tache.id);
    this.tachesTerminees = this.tachesTerminees.filter(t => t.id !== tache.id);
  }

  ajouterTacheAColonne(tache: Task): void {
    switch (tache.status) {
      case 'todo':
        this.tachesAFaire.push(tache);
        break;
      case 'in_progress':
        this.tachesEnCours.push(tache);
        break;
      case 'done':
        this.tachesTerminees.push(tache);
        break;
    }
  }

  // Modal création tâche
  ouvrirModalTache(statut: 'todo' | 'in_progress' | 'done' = 'todo'): void {
    this.nouvelleTache = {
      title: '',
      description: '',
      deadline: '',
      status: statut,
      project: this.projetSelectionne || 0,
      assigned_to: this.utilisateurActuel?.id || 0
    };
    this.erreurTache = '';
    this.afficherModalTache = true;
  }

  fermerModalTache(): void {
    this.afficherModalTache = false;
  }

  creerTache(): void {
    if (!this.nouvelleTache.title?.trim()) {
      this.erreurTache = 'Le titre est obligatoire';
      return;
    }
    if (!this.nouvelleTache.project) {
      this.erreurTache = 'Sélectionnez un projet';
      return;
    }
    if (!this.nouvelleTache.deadline) {
      this.erreurTache = 'La date limite est obligatoire';
      return;
    }
    if (!this.nouvelleTache.assigned_to) {
      this.erreurTache = 'Sélectionnez un utilisateur à assigner';
      return;
    }

    // Préparer les données avec conversion des types
    const taskData = {
      title: this.nouvelleTache.title?.trim(),
      description: this.nouvelleTache.description?.trim() || '',
      deadline: this.nouvelleTache.deadline,
      status: this.nouvelleTache.status || 'todo',
      assigned_to: Number(this.nouvelleTache.assigned_to),
      project: Number(this.nouvelleTache.project)
    };

    this.tacheService.createTask(taskData).subscribe({
      next: (tache) => {
        this.ajouterTacheAColonne(tache);
        this.fermerModalTache();
      },
      error: (err) => {
        this.erreurTache = err.error?.assigned_to?.[0] ||
                           err.error?.deadline?.[0] ||
                           err.error?.title?.[0] ||
                           err.error?.detail ||
                           'Erreur lors de la création';
      }
    });
  }

  // Vérifier si une tâche est en retard
  estEnRetard(tache: Task): boolean {
    if (tache.status === 'done') return false;
    return new Date(tache.deadline) < new Date();
  }

  // Obtenir le nom du projet
  getNomProjet(): string {
    const projet = this.projets.find(p => p.id === this.projetSelectionne);
    return projet?.name || 'Tous les projets';
  }
}

