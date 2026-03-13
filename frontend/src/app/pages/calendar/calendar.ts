import { Component, OnInit, ChangeDetectionStrategy, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { RouterModule } from '@angular/router';
import { CalendarService, CalendarEvent } from '../../services/calendar';

@Component({
  selector: 'app-calendar',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterModule],
  templateUrl: './calendar.html',
  styleUrl: './calendar.css',
  changeDetection: ChangeDetectionStrategy.OnPush
})
export class CalendarComponent implements OnInit {
  events: CalendarEvent[] = [];
  currentDate = new Date();
  currentMonth: number;
  currentYear: number;
  daysInMonth: (number | null)[] = [];
  loading = true;
  error = '';

  weekDays = ['Lun', 'Mar', 'Mer', 'Jeu', 'Ven', 'Sam', 'Dim'];
  monthNames = [
    'Janvier', 'Fevrier', 'Mars', 'Avril', 'Mai', 'Juin',
    'Juillet', 'Aout', 'Septembre', 'Octobre', 'Novembre', 'Decembre'
  ];

  showEventModal = false;
  newEvent = {
    title: '',
    description: '',
    event_type: 'reminder',
    start_datetime: '',
    color: '#3788d8'
  };

  constructor(
    private calendarService: CalendarService,
    private cdr: ChangeDetectorRef
  ) {
    this.currentMonth = this.currentDate.getMonth();
    this.currentYear = this.currentDate.getFullYear();
  }

  ngOnInit(): void {
    this.generateCalendar();
    this.loadEvents();
  }

  generateCalendar(): void {
    const firstDay = new Date(this.currentYear, this.currentMonth, 1);
    const lastDay = new Date(this.currentYear, this.currentMonth + 1, 0);
    const daysCount = lastDay.getDate();

    let startingDay = firstDay.getDay() - 1;
    if (startingDay < 0) startingDay = 6;

    this.daysInMonth = [];

    for (let i = 0; i < startingDay; i++) {
      this.daysInMonth.push(null);
    }

    for (let i = 1; i <= daysCount; i++) {
      this.daysInMonth.push(i);
    }
  }

  loadEvents(): void {
    this.loading = true;
    this.calendarService.getMonthEvents(this.currentYear, this.currentMonth + 1).subscribe({
      next: (events) => {
        this.events = events;
        this.loading = false;
        this.cdr.markForCheck();
      },
      error: () => {
        this.error = 'Erreur lors du chargement des evenements';
        this.loading = false;
        this.cdr.markForCheck();
      }
    });
  }

  previousMonth(): void {
    this.currentMonth--;
    if (this.currentMonth < 0) {
      this.currentMonth = 11;
      this.currentYear--;
    }
    this.generateCalendar();
    this.cdr.markForCheck();
    this.loadEvents();
  }

  nextMonth(): void {
    this.currentMonth++;
    if (this.currentMonth > 11) {
      this.currentMonth = 0;
      this.currentYear++;
    }
    this.generateCalendar();
    this.cdr.markForCheck();
    this.loadEvents();
  }

  goToToday(): void {
    const today = new Date();
    this.currentMonth = today.getMonth();
    this.currentYear = today.getFullYear();
    this.generateCalendar();
    this.cdr.markForCheck();
    this.loadEvents();
  }

  getEventsForDay(day: number | null): CalendarEvent[] {
    if (!day) return [];
    return this.events.filter(event => {
      const eventDate = new Date(event.start_datetime);
      return eventDate.getDate() === day &&
             eventDate.getMonth() === this.currentMonth &&
             eventDate.getFullYear() === this.currentYear;
    });
  }

  isToday(day: number | null): boolean {
    if (!day) return false;
    const today = new Date();
    return day === today.getDate() &&
           this.currentMonth === today.getMonth() &&
           this.currentYear === today.getFullYear();
  }

  syncTasks(): void {
    this.calendarService.syncTasksToCalendar().subscribe({
      next: (result) => {
        alert(result.message);
        this.cdr.markForCheck();
        this.loadEvents();
      },
      error: () => {
        alert('Erreur lors de la synchronisation');
        this.cdr.markForCheck();
      }
    });
  }

  openEventModal(): void {
    this.newEvent = {
      title: '',
      description: '',
      event_type: 'reminder',
      start_datetime: '',
      color: '#3788d8'
    };
    this.showEventModal = true;
  }

  closeEventModal(): void {
    this.showEventModal = false;
  }

  createEvent(): void {
    if (!this.newEvent.title || !this.newEvent.start_datetime) {
      alert('Veuillez remplir le titre et la date');
      return;
    }

    this.calendarService.createEvent(this.newEvent).subscribe({
      next: () => {
        this.closeEventModal();
        this.cdr.markForCheck();
        this.loadEvents();
      },
      error: () => {
        alert('Erreur lors de la creation de l\'evenement');
        this.cdr.markForCheck();
      }
    });
  }

  getEventTypeLabel(type: string): string {
    const labels: { [key: string]: string } = {
      'task_deadline': 'Deadline',
      'project_milestone': 'Jalon',
      'meeting': 'Reunion',
      'reminder': 'Rappel'
    };
    return labels[type] || type;
  }
}

