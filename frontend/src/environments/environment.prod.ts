// Configuration de l'environnement de production

export const environment = {
  production: true,
  // apiUrl doit pointer vers le backend Django sans inclure /api/
  apiUrl: 'https://api.esmt-tasks.sn',
  wsHost: 'wss://api.esmt-tasks.sn',

  // URLs des endpoints - cohérent avec la configuration de développement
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

