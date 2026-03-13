import { Routes } from '@angular/router';
import { LoginComponent } from './pages/login/login';
import { DashboardComponent } from './pages/dashboard/dashboard';
import { authGuard } from './services/auth-guard';
import { CreateProjectComponent } from './pages/create-project/create-project';
import { ProjectDetailComponent } from './pages/project-detail/project-detail';
import { EditProjectComponent } from './pages/edit-project/edit-project';
import { TasksComponent } from './pages/tasks/tasks';
import { RegisterComponent } from './pages/register/register';
import { ProfileComponent } from './pages/profile/profile';
import { StatisticsComponent } from './pages/statistics/statistics';
import { ProjectsListComponent } from './pages/projects-list/projects-list';
import { BoardComponent } from './pages/board/board';
import { NotificationsComponent } from './pages/notifications/notifications';
import { CalendarComponent } from './pages/calendar/calendar';
import { ChatComponent } from './pages/chat/chat';

export const routes: Routes = [
  // Route racine : redirection vers login
  { path: '', redirectTo: '/login', pathMatch: 'full' },

  // Authentification
  { path: 'login', component: LoginComponent },
  { path: 'register', component: RegisterComponent },

  // Tableau de bord (apres connexion)
  { path: 'dashboard', component: DashboardComponent, canActivate: [authGuard] },

  // Projets
  { path: 'projects', component: ProjectsListComponent, canActivate: [authGuard] },
  { path: 'projects/create', component: CreateProjectComponent, canActivate: [authGuard] },
  { path: 'projects/:id', component: ProjectDetailComponent, canActivate: [authGuard] },
  { path: 'projects/:id/edit', component: EditProjectComponent, canActivate: [authGuard] },

  // Tableau Kanban
  { path: 'board', component: BoardComponent, canActivate: [authGuard] },

  // Taches
  { path: 'tasks', component: TasksComponent, canActivate: [authGuard] },

  // Calendrier
  { path: 'calendar', component: CalendarComponent, canActivate: [authGuard] },

  // Chat
  { path: 'chat', component: ChatComponent, canActivate: [authGuard] },

  // Notifications
  { path: 'notifications', component: NotificationsComponent, canActivate: [authGuard] },

  // Profil utilisateur
  { path: 'profile', component: ProfileComponent, canActivate: [authGuard] },

  // Statistiques
  { path: 'statistics', component: StatisticsComponent, canActivate: [authGuard] },

  // Redirection par defaut vers login
  { path: '**', redirectTo: '/login' }
];
