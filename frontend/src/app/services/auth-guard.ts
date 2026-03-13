import { Injectable } from '@angular/core';
import { Router, CanActivateFn } from '@angular/router';
import { ServiceAuthentification } from './authentification';
import { inject } from '@angular/core';

/**
 * Guard pour protéger les routes - redirection vers login si non connecté
 */
export const authGuard: CanActivateFn = (route, state) => {
  const authService = inject(ServiceAuthentification);
  const router = inject(Router);

  if (authService.estConnecte()) {
    return true;
  }

  // Redirection vers la page de connexion si l'utilisateur n'est pas authentifié
  router.navigate(['/login']);
  return false;
};

