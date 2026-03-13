import { Component, OnInit, ChangeDetectorRef } from '@angular/core';
import { ActivatedRoute, Router, RouterModule } from '@angular/router';
import { FormsModule } from '@angular/forms';
import { CommonModule } from '@angular/common';
import { forkJoin } from 'rxjs';
import { ProjectService } from '../../services/project';
import { UserService, User } from '../../services/user';

@Component({
  selector: 'app-edit-project',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterModule],
  templateUrl: './edit-project.html'
})
export class EditProjectComponent implements OnInit {
  id!: number;
  project: any = { name: '', description: '', members: [] };
  availableUsers: User[] = [];
  selectedMembers: number[] = [];
  loading = true;
  error = '';

  constructor(
    private route: ActivatedRoute,
    private projectService: ProjectService,
    private userService: UserService,
    private router: Router,
    private cdr: ChangeDetectorRef
  ) {}

  ngOnInit() {
    this.id = Number(this.route.snapshot.paramMap.get('id'));
    this.loadData();
  }

  /**
   * Charge le projet et les utilisateurs en parallèle
   */
  loadData(): void {
    this.loading = true;
    this.error = '';

    forkJoin({
      project: this.projectService.getProject(this.id),
      users: this.userService.getUsers()
    }).subscribe({
      next: ({ project, users }) => {
        this.project = project;
        this.availableUsers = users;

        // Extraire les IDs des membres (s'assurer qu'ils sont des numbers)
        if (project.members) {
          this.selectedMembers = project.members.map((m: any) =>
            typeof m === 'object' ? Number(m.id) : Number(m)
          );
        }

        this.loading = false;
        this.cdr.detectChanges();
      },
      error: (err) => {
        console.error('Erreur chargement:', err);
        this.error = 'Impossible de charger les données';
        this.loading = false;
        this.cdr.detectChanges();
      }
    });
  }

  updateProject() {
    const projectData = {
      name: this.project.name,
      description: this.project.description,
      // S'assurer que les membres sont des numbers (le select multiple renvoie des strings)
      members: this.selectedMembers.map(id => Number(id))
    };

    this.projectService.updateProject(this.id, projectData).subscribe({
      next: () => {
        this.router.navigate(['/projects', this.id]);
      },
      error: (err) => {
        console.error('Erreur mise à jour:', err);
        this.error = err.error?.detail || 'Erreur lors de la mise à jour';
        this.cdr.detectChanges();
      }
    });
  }

  getRoleLabel(role: string): string {
    return role === 'professor' ? 'Professeur' : 'Étudiant';
  }
}
