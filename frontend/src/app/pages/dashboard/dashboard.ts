import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RouterModule } from '@angular/router';
import { ProjectService } from '../../services/project';

@Component({
  selector: 'app-dashboard',
  standalone: true,
  imports: [CommonModule, RouterModule],
  templateUrl: './dashboard.html',
  styleUrl: './dashboard.css'
})
export class DashboardComponent implements OnInit {
  projets: any[] = [];
  chargement = true;

  constructor(
    private projetService: ProjectService,
    private cdr: ChangeDetectorRef
  ) {}

  ngOnInit(): void {
    this.chargerProjets();
  }

  chargerProjets(): void {
    this.chargement = true;
    this.projetService.getProjects().subscribe({
      next: (projets) => {
        this.projets = projets;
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

  supprimerProjet(id: number): void {
    if (confirm('Supprimer ce projet ? Cette action est irreversible.')) {
      this.projetService.deleteProject(id).subscribe({
        next: () => {
          this.projets = this.projets.filter(p => p.id !== id);
          this.cdr.detectChanges();
        },
        error: () => alert('Erreur lors de la suppression.')
      });
    }
  }

  getTotalTaches(): number {
    return this.projets.reduce((total, p) => total + (p.tasks_count || 0), 0);
  }

  getTachesTerminees(): number {
    return this.projets.reduce((total, p) => total + (p.completed_tasks_count || 0), 0);
  }

  getTachesEnCours(): number {
    return this.getTotalTaches() - this.getTachesTerminees();
  }

  getPourcentageCompletion(projet: any): number {
    if (!projet.tasks_count) return 0;
    return Math.round((projet.completed_tasks_count || 0) / projet.tasks_count * 100);
  }
}
