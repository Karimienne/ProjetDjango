import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { Router, RouterModule } from '@angular/router';
import { UserService, RegisterData } from '../../services/user';

@Component({
  selector: 'app-register',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterModule],
  templateUrl: './register.html',
  styleUrl: './register.css'
})
export class RegisterComponent {
  formData: RegisterData = {
    username: '',
    email: '',
    password: '',
    password_confirm: '',
    role: 'student',
    first_name: '',
    last_name: ''
  };

  loading = false;
  error = '';
  success = '';

  constructor(private userService: UserService, private router: Router) {}

  onSubmit(): void {
    this.loading = true;
    this.error = '';
    this.success = '';

    // Validation côté client
    if (this.formData.password !== this.formData.password_confirm) {
      this.error = 'Les mots de passe ne correspondent pas.';
      this.loading = false;
      return;
    }

    if (this.formData.password.length < 8) {
      this.error = 'Le mot de passe doit contenir au moins 8 caractères.';
      this.loading = false;
      return;
    }

    this.userService.register(this.formData).subscribe({
      next: (user) => {
        this.success = `Compte créé avec succès ! Bienvenue ${user.username}.`;
        this.loading = false;
        // Rediriger vers la page de connexion après 2 secondes
        setTimeout(() => {
          this.router.navigate(['/login']);
        }, 2000);
      },
      error: (err) => {
        this.loading = false;
        console.error('Erreur inscription:', err);

        if (err.error && typeof err.error === 'object') {
          // Extraire les erreurs du backend Django
          const messagesErreur: string[] = [];
          for (const cle in err.error) {
            const valeur = err.error[cle];
            if (Array.isArray(valeur)) {
              messagesErreur.push(...valeur);
            } else if (typeof valeur === 'string') {
              messagesErreur.push(valeur);
            }
          }
          this.error = messagesErreur.join(' ');
        } else if (typeof err.error === 'string') {
          this.error = err.error;
        } else {
          this.error = 'Une erreur est survenue. Veuillez réessayer.';
        }
      }
    });
  }
}

