import { Component, OnInit } from '@angular/core';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';
import { Router, RouterModule } from '@angular/router';
import { AuthService } from '../../services/auth';

@Component({
  selector: 'app-login',
  standalone: true,
  imports: [FormsModule, CommonModule, RouterModule],
  templateUrl: './login.html'
})
export class LoginComponent implements OnInit {

  identifiant = '';
  motDePasse = '';
  erreur = '';
  chargement = false;

  constructor(
    private authService: AuthService,
    private router: Router
  ) {}

  ngOnInit(): void {
    if (this.authService.isLoggedIn()) {
      this.router.navigate(['/dashboard']);
    }
  }

  connexion(): void {
    this.chargement = true;
    this.erreur = '';

    this.authService.login(this.identifiant, this.motDePasse)
      .subscribe({
        next: () => {
          this.chargement = false;
          this.router.navigate(['/dashboard']);
        },
        error: () => {
          this.chargement = false;
          this.erreur = 'Identifiants invalides. Veuillez reessayer.';
        }
      });
  }
}
