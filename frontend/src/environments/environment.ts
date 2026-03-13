// Configuration de l'environnement de developpement

export const environment = {
  production: false,
  // apiUrl NE doit pas inclure /api/ car les services l'ajoutent
  apiUrl: 'http://127.0.0.1:8000',
  wsHost: 'ws://127.0.0.1:8000',

  // URLs des endpoints SANS le préfixe /api/
  endpoints: {
    authentification: 'authentification/',
    tokenRefresh: 'token/refresh/',
    inscription: 'inscription/',
    utilisateurs: 'utilisateurs/',
    projets: 'projets/',
    taches: 'taches/',
    notifications: 'notifications/',
    calendrier: 'calendrier/',
    salonsChat: 'salons-chat/',
    messagesDirects: 'messages-directs/',
  }
};

