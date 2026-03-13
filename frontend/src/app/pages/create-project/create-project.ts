import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Router, RouterModule } from '@angular/router';
import { ProjectService } from '../../services/project';
import { UserService } from '../../services/user';

@Component({
  selector: 'app-create-project',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterModule],
  templateUrl: './create-project.html'
})
export class CreateProjectComponent implements OnInit {
  nom = '';
  description = '';
  membresSelectionnes: number[] = [];
  utilisateursDisponibles: any[] = [];
  erreur = '';
  chargement = true;
  creationEnCours = false;

  constructor(
    private projetService: ProjectService,
    private utilisateurService: UserService,
    private router: Router,
    private cdr: ChangeDetectorRef
  ) {}

  ngOnInit(): void {
    this.chargerUtilisateurs();
  }

  chargerUtilisateurs(): void {
    this.utilisateurService.getUsers().subscribe({
      next: (users) => {
        this.utilisateursDisponibles = Array.isArray(users) ? users : [];
        this.chargement = false;
        this.cdr.detectChanges();
      },
      error: () => {
        this.utilisateursDisponibles = [];
        this.chargement = false;
        this.cdr.detectChanges();
      }
    });
  }

  creerProjet(): void {
    if (!this.nom.trim()) {
      this.erreur = 'Le nom du projet est obligatoire';
      return;
    }

    if (this.creationEnCours) return;
    this.creationEnCours = true;
    this.erreur = '';

    const donnees: any = {
      name: this.nom.trim(),
      description: this.description?.trim() || ''
    };

    if (this.membresSelectionnes.length > 0) {
      donnees.members = this.membresSelectionnes.map(id => Number(id));
    }

    this.projetService.createProject(donnees).subscribe({
      next: () => {
        this.router.navigate(['/projects']);
      },
      error: (err) => {
        this.erreur = err.error?.name || err.error?.detail || 'Erreur lors de la creation';
        this.creationEnCours = false;
        this.cdr.detectChanges();
      }
    });
  }

  getLibelleRole(role: string): string {
    return role === 'professor' ? 'Professeur' : 'Etudiant';
  }
}
