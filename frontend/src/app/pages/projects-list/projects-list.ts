import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterModule } from '@angular/router';
import { FormsModule } from '@angular/forms';
import { forkJoin } from 'rxjs';
import { ProjectService } from '../../services/project';
import { UserService, User } from '../../services/user';

@Component({
  selector: 'app-projects-list',
  standalone: true,
  imports: [CommonModule, RouterModule, FormsModule],
  templateUrl: './projects-list.html',
  styleUrl: './projects-list.css'
})
export class ProjectsListComponent implements OnInit {
  projets: any[] = [];
  projetsFiltres: any[] = [];
  utilisateurActuel: User | null = null;
  utilisateursDisponibles: User[] = [];
  chargement = true;
  recherche = '';

  afficherModalProjet = false;
  creationEnCours = false;
  nouveauProjet = { name: '', description: '' };
  membresSelectionnes: number[] = [];
  erreurProjet = '';

  constructor(
    private projectService: ProjectService,
    private userService: UserService,
    private cdr: ChangeDetectorRef
  ) {}

  ngOnInit(): void {
    this.chargerDonnees();
  }

  chargerDonnees(): void {
    this.chargement = true;
    forkJoin({
      profil: this.userService.getProfile(),
      projets: this.projectService.getProjects(),
      utilisateurs: this.userService.getUsers()
    }).subscribe({
      next: ({ profil, projets, utilisateurs }) => {
        this.utilisateurActuel = profil;
        this.projets = projets;
        this.utilisateursDisponibles = utilisateurs.filter(u => u.id !== profil.id);
        this.appliquerFiltres();
        this.chargement = false;
        this.cdr.detectChanges();
      },
      error: () => {
        this.projets = [];
        this.chargement = false;
        this.cdr.detectChanges();
      }
    });
  }

  appliquerFiltres(): void {
    const query = this.recherche.toLowerCase();
    this.projetsFiltres = this.projets.filter(p =>
      !query || p.name.toLowerCase().includes(query) || (p.description || '').toLowerCase().includes(query)
    );
  }

  ouvrirModalProjet(): void {
    this.nouveauProjet = { name: '', description: '' };
    this.membresSelectionnes = [];
    this.erreurProjet = '';
    this.afficherModalProjet = true;
  }

  fermerModalProjet(): void {
    this.afficherModalProjet = false;
    this.creationEnCours = false;
  }

  creerProjet(): void {
    if (!this.nouveauProjet.name.trim()) {
      this.erreurProjet = 'Le nom du projet est obligatoire';
      return;
    }
    if (this.creationEnCours) return;
    this.creationEnCours = true;

    const donnees: any = {
      name: this.nouveauProjet.name.trim(),
      description: this.nouveauProjet.description?.trim() || ''
    };
    if (this.membresSelectionnes.length > 0) {
      donnees.members = this.membresSelectionnes.map(id => Number(id));
    }

    this.projectService.createProject(donnees).subscribe({
      next: (projet) => {
        this.projets.unshift(projet);
        this.appliquerFiltres();
        this.fermerModalProjet();
        this.creationEnCours = false;
        this.cdr.detectChanges();
      },
      error: (err) => {
        this.erreurProjet = err.error?.name || err.error?.detail || 'Erreur lors de la création';
        this.creationEnCours = false;
        this.cdr.detectChanges();
      }
    });
  }

  supprimerProjet(id: number, event: Event): void {
    event.stopPropagation();
    if (confirm('Supprimer ce projet ?')) {
      this.projectService.deleteProject(id).subscribe({
        next: () => {
          this.projets = this.projets.filter(p => p.id !== id);
          this.appliquerFiltres();
          this.cdr.detectChanges();
        },
        error: (err) => alert(err.error?.detail || 'Erreur')
      });
    }
  }

  estCreateur(projet: any): boolean {
    return projet.creator === this.utilisateurActuel?.id;
  }

  getPourcentageCompletion(projet: any): number {
    if (!projet.tasks_count) return 0;
    return Math.round((projet.completed_tasks_count || 0) / projet.tasks_count * 100);
  }

  getProjectColor(index: number): string {
    const colors = ['#2c3e50', '#0052CC', '#36B37E', '#FF5630', '#6554C0', '#00B8D9', '#FF8B00', '#172B4D'];
    return colors[index % colors.length];
  }

  getLibelleRole(role: string): string {
    return role === 'professor' ? 'Professeur' : 'Étudiant';
  }
}

