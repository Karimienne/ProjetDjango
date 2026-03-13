import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { RouterModule } from '@angular/router';
import { UserService, User } from '../../services/user';
import { AuthService } from '../../services/auth';

@Component({
  selector: 'app-profile',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterModule],
  templateUrl: './profile.html',
  styleUrl: './profile.css'
})
export class ProfileComponent implements OnInit {
  utilisateur: User | null = null;
  chargement = true;
  enregistrement = false;
  erreur = '';
  succes = '';

  formulaireProfil = {
    email: '',
    first_name: '',
    last_name: '',
    bio: '',
    phone: ''
  };

  avatarFile: File | null = null;
  avatarPreview: string | null = null;
  uploadingAvatar = false;

  formulaireMotDePasse = {
    old_password: '',
    new_password: '',
    confirm_password: ''
  };
  afficherFormulaireMotDePasse = false;
  erreurMotDePasse = '';
  succesMotDePasse = '';

  constructor(
    private utilisateurService: UserService,
    private authService: AuthService,
    private cdr: ChangeDetectorRef
  ) {}

  ngOnInit(): void {
    this.chargerProfil();
  }

  chargerProfil(): void {
    this.chargement = true;
    this.utilisateurService.getProfile().subscribe({
      next: (user) => {
        this.utilisateur = user;
        this.formulaireProfil = {
          email: user.email,
          first_name: user.first_name || '',
          last_name: user.last_name || '',
          bio: user.bio || '',
          phone: user.phone || ''
        };
        this.chargement = false;
        this.cdr.detectChanges();
      },
      error: () => {
        this.erreur = 'Impossible de charger le profil.';
        this.chargement = false;
        this.cdr.detectChanges();
      }
    });
  }

  onAvatarSelected(event: Event): void {
    const input = event.target as HTMLInputElement;
    if (input.files && input.files[0]) {
      this.avatarFile = input.files[0];

      const reader = new FileReader();
      reader.onload = (e) => {
        this.avatarPreview = e.target?.result as string;
        this.cdr.detectChanges();
      };
      reader.readAsDataURL(this.avatarFile);
    }
  }

  uploadAvatar(): void {
    if (!this.avatarFile) return;

    this.uploadingAvatar = true;
    this.utilisateurService.uploadAvatar(this.avatarFile).subscribe({
      next: (user: User) => {
        this.utilisateur = user;
        this.avatarFile = null;
        this.avatarPreview = null;
        this.succes = 'Avatar mis a jour avec succes !';
        this.uploadingAvatar = false;
        // Synchroniser l'avatar dans la navbar
        if (user.avatar_url) {
          this.authService.updateUserAvatar(user.avatar_url);
        }
        this.cdr.detectChanges();
      },
      error: () => {
        this.erreur = 'Erreur lors de la mise a jour de l\'avatar.';
        this.uploadingAvatar = false;
        this.cdr.detectChanges();
      }
    });
  }

  sauvegarderProfil(): void {
    this.enregistrement = true;
    this.erreur = '';
    this.succes = '';

    this.utilisateurService.updateProfile(this.formulaireProfil).subscribe({
      next: (user) => {
        this.utilisateur = user;
        this.succes = 'Profil mis a jour avec succes !';
        this.enregistrement = false;
        this.cdr.detectChanges();
      },
      error: () => {
        this.erreur = 'Erreur lors de la mise a jour du profil.';
        this.enregistrement = false;
        this.cdr.detectChanges();
      }
    });
  }

  changerMotDePasse(): void {
    this.erreurMotDePasse = '';
    this.succesMotDePasse = '';

    if (this.formulaireMotDePasse.new_password !== this.formulaireMotDePasse.confirm_password) {
      this.erreurMotDePasse = 'Les mots de passe ne correspondent pas.';
      return;
    }

    if (this.formulaireMotDePasse.new_password.length < 8) {
      this.erreurMotDePasse = 'Le nouveau mot de passe doit contenir au moins 8 caracteres.';
      return;
    }

    this.utilisateurService.changePassword(
      this.formulaireMotDePasse.old_password,
      this.formulaireMotDePasse.new_password
    ).subscribe({
      next: () => {
        this.succesMotDePasse = 'Mot de passe change avec succes !';
        this.formulaireMotDePasse = {
          old_password: '',
          new_password: '',
          confirm_password: ''
        };
      },
      error: () => {
        this.erreurMotDePasse = 'Erreur lors du changement de mot de passe.';
      }
    });
  }

  getLibelleRole(role: string): string {
    return role === 'professor' ? 'Professeur' : 'Etudiant';
  }
}

