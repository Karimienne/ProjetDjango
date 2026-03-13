import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { RouterModule } from '@angular/router';
import { forkJoin } from 'rxjs';
import { UserService, User, UserStatistics } from '../../services/user';

@Component({
  selector: 'app-statistics',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterModule],
  templateUrl: './statistics.html',
  styleUrl: './statistics.css'
})
export class StatisticsComponent implements OnInit {
  utilisateur: User | null = null;
  statistiques: UserStatistics | null = null;
  chargement = true;
  periodeSelectionnee: 'all' | 'quarter' | 'year' = 'all';

  constructor(
    private utilisateurService: UserService,
    private cdr: ChangeDetectorRef
  ) {}

  ngOnInit(): void {
    this.chargerDonnees();
  }

  chargerDonnees(): void {
    this.chargement = true;
    forkJoin({
      profil: this.utilisateurService.getProfile(),
      stats: this.utilisateurService.getStatistics(this.periodeSelectionnee)
    }).subscribe({
      next: ({ profil, stats }) => {
        this.utilisateur = profil;
        this.statistiques = stats;
        this.chargement = false;
        this.cdr.detectChanges();
      },
      error: () => {
        this.chargement = false;
        this.cdr.detectChanges();
      }
    });
  }

  onChangementPeriode(): void {
    this.utilisateurService.getStatistics(this.periodeSelectionnee).subscribe({
      next: (stats) => {
        this.statistiques = stats;
        this.cdr.detectChanges();
      }
    });
  }

  getLibellePeriode(periode: string): string {
    return { 'all': 'Toutes periodes', 'quarter': 'Ce trimestre', 'year': 'Cette annee' }[periode] || periode;
  }

  getClasseBarreProgression(): string {
    if (!this.statistiques) return 'bg-secondary';
    const pct = this.statistiques.percentage;
    if (pct >= 100) return 'bg-success';
    if (pct >= 90) return 'bg-info';
    if (pct >= 50) return 'bg-warning';
    return 'bg-danger';
  }

  formaterPrime(prime: number): string {
    return new Intl.NumberFormat('fr-FR').format(prime) + ' FCFA';
  }
}
