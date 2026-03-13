import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterModule } from '@angular/router';
import { FormsModule } from '@angular/forms';
import { forkJoin } from 'rxjs';
import { TaskService, Task, TaskFilter } from '../../services/task';
import { UserService, User } from '../../services/user';
import { ProjectService } from '../../services/project';

@Component({
  selector: 'app-tasks',
  standalone: true,
  imports: [CommonModule, RouterModule, FormsModule],
  templateUrl: './tasks.html',
  styleUrl: './tasks.css'
})
export class TasksComponent implements OnInit {
  taches: Task[] = [];
  tachesFiltrees: Task[] = [];
  chargement = true;
  utilisateurActuel: User | null = null;

  filtreStatut = '';
  rechercheTexte = '';

  afficherModal = false;
  tacheEnEdition: Task | null = null;
  formulaireTache: Partial<Task> = {
    title: '',
    description: '',
    deadline: '',
    status: 'todo',
    project: 0,
    assigned_to: 0
  };

  utilisateurs: User[] = [];
  projets: any[] = [];

  constructor(
    private tacheService: TaskService,
    private utilisateurService: UserService,
    private projetService: ProjectService,
    private cdr: ChangeDetectorRef
  ) {}

  ngOnInit(): void {
    this.chargerDonnees();
  }

  /**
   * Charge toutes les données en parallèle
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
        this.utilisateurs = utilisateurs;
        this.projets = projets;
        this.taches = taches;
        this.appliquerFiltres();
        this.chargement = false;
        this.cdr.detectChanges();
      },
      error: (err) => {
        console.error('Erreur chargement:', err);
        this.taches = [];
        this.chargement = false;
        this.cdr.detectChanges();
      }
    });
  }

  chargerProjets(): void {
    this.projetService.getProjects().subscribe({
      next: (projets) => {
        this.projets = projets;
        this.cdr.detectChanges();
      },
      error: (err) => console.error('Erreur chargement projets:', err)
    });
  }

  chargerTaches(): void {
    this.chargement = true;

    this.tacheService.getMyTasks().subscribe({
      next: (taches) => {
        this.taches = taches;
        this.appliquerFiltres();
        this.chargement = false;
        this.cdr.detectChanges();
      },
      error: () => {
        this.taches = [];
        this.tachesFiltrees = [];
        this.chargement = false;
      }
    });
  }

  chargerUtilisateurs(): void {
    const roleFiltre = this.utilisateurActuel?.role === 'student' ? 'student' : undefined;
    this.utilisateurService.getUsers(roleFiltre).subscribe({
      next: (users) => {
        this.utilisateurs = Array.isArray(users) ? users : [];
      },
      error: (err) => console.error('Erreur chargement utilisateurs:', err)
    });
  }

  appliquerFiltres(): void {
    this.tachesFiltrees = this.taches.filter(tache => {
      if (this.filtreStatut && tache.status !== this.filtreStatut) {
        return false;
      }
      if (this.rechercheTexte) {
        const texte = this.rechercheTexte.toLowerCase();
        if (!tache.title.toLowerCase().includes(texte) &&
            !tache.description.toLowerCase().includes(texte)) {
          return false;
        }
      }
      return true;
    });
  }

  onFiltreChange(): void {
    this.appliquerFiltres();
  }

  changerStatut(tache: Task, nouveauStatut: 'todo' | 'in_progress' | 'done'): void {
    this.tacheService.updateStatus(tache.id!, nouveauStatut).subscribe({
      next: (tacheMaj) => {
        const index = this.taches.findIndex(t => t.id === tache.id);
        if (index !== -1) {
          this.taches[index] = tacheMaj;
          this.appliquerFiltres();
        }
      },
      error: () => {
        alert('Erreur lors de la mise a jour du statut');
      }
    });
  }

  ouvrirModalCreation(): void {
    this.tacheEnEdition = null;
    this.formulaireTache = {
      title: '',
      description: '',
      deadline: '',
      status: 'todo',
      project: this.projets.length > 0 ? this.projets[0].id : 0,
      assigned_to: this.utilisateurActuel?.id || 0
    };
    this.afficherModal = true;
  }

  ouvrirModalEdition(tache: Task): void {
    this.tacheEnEdition = tache;
    this.formulaireTache = {
      ...tache,
      deadline: this.formaterDatePourInput(tache.deadline)
    };
    this.afficherModal = true;
  }

  formaterDatePourInput(dateString: string): string {
    if (!dateString) return '';
    const date = new Date(dateString);
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, '0');
    const day = String(date.getDate()).padStart(2, '0');
    const hours = String(date.getHours()).padStart(2, '0');
    const minutes = String(date.getMinutes()).padStart(2, '0');
    return `${year}-${month}-${day}T${hours}:${minutes}`;
  }

  fermerModal(): void {
    this.afficherModal = false;
    this.tacheEnEdition = null;
  }

  sauvegarderTache(): void {
    if (!this.formulaireTache.title?.trim()) {
      alert('Le titre est obligatoire');
      return;
    }
    if (!this.formulaireTache.project || Number(this.formulaireTache.project) === 0) {
      alert('Veuillez selectionner un projet');
      return;
    }
    if (!this.formulaireTache.deadline) {
      alert('La date limite est obligatoire');
      return;
    }
    if (!this.formulaireTache.assigned_to || Number(this.formulaireTache.assigned_to) === 0) {
      alert('Veuillez selectionner un utilisateur');
      return;
    }

    const donnees = {
      title: this.formulaireTache.title?.trim(),
      description: this.formulaireTache.description?.trim() || '',
      deadline: this.formulaireTache.deadline,
      status: this.formulaireTache.status || 'todo',
      assigned_to: Number(this.formulaireTache.assigned_to),
      project: Number(this.formulaireTache.project)
    };

    if (this.tacheEnEdition) {
      this.tacheService.updateTask(this.tacheEnEdition.id!, donnees).subscribe({
        next: (tacheMaj) => {
          const index = this.taches.findIndex(t => t.id === this.tacheEnEdition!.id);
          if (index !== -1) {
            this.taches[index] = tacheMaj;
            this.appliquerFiltres();
          }
          this.fermerModal();
        },
        error: (err) => {
          const msg = this.extraireMessageErreur(err);
          alert(msg);
        }
      });
    } else {
      this.tacheService.createTask(donnees).subscribe({
        next: (nouvelleTache) => {
          this.taches.push(nouvelleTache);
          this.appliquerFiltres();
          this.fermerModal();
        },
        error: (err) => {
          const msg = this.extraireMessageErreur(err);
          alert(msg);
        }
      });
    }
  }

  extraireMessageErreur(err: any): string {
    if (err.error) {
      const champs = ['assigned_to', 'project', 'deadline', 'title', 'detail', 'non_field_errors'];
      for (const champ of champs) {
        if (err.error[champ]) {
          const msg = Array.isArray(err.error[champ]) ? err.error[champ][0] : err.error[champ];
          return `${champ}: ${msg}`;
        }
      }
      if (typeof err.error === 'string') {
        return err.error;
      }
    }
    return 'Erreur lors de l\'operation';
  }

  supprimerTache(tache: Task): void {
    if (confirm(`Supprimer la tache "${tache.title}" ?`)) {
      this.tacheService.deleteTask(tache.id!).subscribe({
        next: () => {
          this.taches = this.taches.filter(t => t.id !== tache.id);
          this.appliquerFiltres();
        },
        error: () => {
          alert('Erreur lors de la suppression');
        }
      });
    }
  }

  getLibelleStatut(statut: string): string {
    const libelles: { [key: string]: string } = {
      'todo': 'A faire',
      'in_progress': 'En cours',
      'done': 'Termine'
    };
    return libelles[statut] || statut;
  }

  getClasseStatut(statut: string): string {
    const classes: { [key: string]: string } = {
      'todo': 'bg-secondary',
      'in_progress': 'bg-warning',
      'done': 'bg-success'
    };
    return classes[statut] || 'bg-secondary';
  }

  estEnRetard(tache: Task): boolean {
    if (tache.status === 'done') return false;
    return new Date(tache.deadline) < new Date();
  }
}
