import { Component, OnInit, OnDestroy, ChangeDetectionStrategy, ChangeDetectorRef } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { RouterModule } from '@angular/router';
import { ChatService, ChatRoom, Message, DirectMessage } from '../../services/chat';
import { UserService, User } from '../../services/user';
import { WebSocketService, WebSocketMessage } from '../../services/websocket';
import { Subscription } from 'rxjs';

@Component({
  selector: 'app-chat',
  standalone: true,
  imports: [CommonModule, FormsModule, RouterModule],
  templateUrl: './chat.html',
  styleUrl: './chat.css',
  changeDetection: ChangeDetectionStrategy.OnPush
})
export class ChatComponent implements OnInit, OnDestroy {
  chatRooms: ChatRoom[] = [];
  users: User[] = [];
  currentRoom: ChatRoom | null = null;
  currentUser: User | null = null;
  currentConversationUser: User | null = null;

  messages: Message[] = [];
  directMessages: DirectMessage[] = [];
  roomMembers: User[] = [];

  newMessage = '';
  loading = true;
  activeTab: 'rooms' | 'direct' = 'rooms';
  showRoomInfo = false;

  unreadCount = 0;
  private wsSubscription: Subscription | null = null;

  constructor(
    private chatService: ChatService,
    private userService: UserService,
    private wsService: WebSocketService,
    private cdr: ChangeDetectorRef
  ) {}

  ngOnInit(): void {
    this.loadCurrentUser();
    this.loadChatRooms();
    this.loadUsers();
    this.loadUnreadCount();
    // Auto-sélectionner la première salle si disponible
    setTimeout(() => {
      if (this.chatRooms.length > 0 && !this.currentRoom) {
        this.selectRoom(this.chatRooms[0]);
      }
    }, 300);
  }

  ngOnDestroy(): void {
    this.wsService.disconnect();
    if (this.wsSubscription) {
      this.wsSubscription.unsubscribe();
    }
  }

  loadCurrentUser(): void {
    this.userService.getProfile().subscribe({
      next: (user) => {
        this.currentUser = user;
        this.cdr.markForCheck();
      },
      error: () => console.error('Erreur chargement utilisateur')
    });
  }

  loadChatRooms(): void {
    this.loading = true;
    this.chatService.getChatRooms().subscribe({
      next: (response) => {
        this.chatRooms = response.results || response;
        this.loading = false;
        this.cdr.markForCheck();
      },
      error: () => {
        this.loading = false;
        this.cdr.markForCheck();
      }
    });
  }

  loadUsers(): void {
    this.userService.getUsers().subscribe({
      next: (users) => {
        this.users = users.filter(u => u.id !== this.currentUser?.id);
        this.cdr.markForCheck();
      },
      error: () => console.error('Erreur chargement utilisateurs')
    });
  }

  loadUnreadCount(): void {
    this.chatService.getUnreadCount().subscribe({
      next: (data) => {
        this.unreadCount = data.unread_count;
        this.cdr.markForCheck();
      },
      error: () => {}
    });
  }

  selectRoom(room: ChatRoom): void {
    this.currentRoom = room;
    this.currentConversationUser = null;
    this.showRoomInfo = false;
    this.cdr.markForCheck();
    // S'assurer que l'utilisateur est participant
    this.chatService.joinRoom(room.id).subscribe({
      next: () => {
        this.loadRoomMessages(room.id);
        this.loadRoomMembers(room.id);
        this.connectToRoomWebSocket(room.id);
      },
      error: () => {
        // Continuer même si join échoue (peut-être déjà participant)
        this.loadRoomMessages(room.id);
        this.loadRoomMembers(room.id);
        this.connectToRoomWebSocket(room.id);
      }
    });
  }

  loadRoomMessages(roomId: number): void {
    this.chatService.getRoomMessages(roomId).subscribe({
      next: (messages) => {
        this.messages = messages;
        this.cdr.markForCheck();
      },
      error: () => console.error('Erreur chargement messages')
    });
  }

  loadRoomMembers(roomId: number): void {
    this.chatService.getRoomMembers(roomId).subscribe({
      next: (members) => {
        this.roomMembers = members;
        this.cdr.markForCheck();
      },
      error: () => console.error('Erreur chargement membres')
    });
  }

  toggleRoomInfo(): void {
    this.showRoomInfo = !this.showRoomInfo;
    this.cdr.markForCheck();
  }

  onMemberSelectChange(event: Event): void {
    const selectElement = event.target as HTMLSelectElement;
    const userId = +selectElement.value;
    if (userId) {
      this.addMemberToRoom(userId);
      selectElement.value = '';
    }
  }

  addMemberToRoom(userId: number): void {
    if (!this.currentRoom) return;
    this.chatService.addMember(this.currentRoom.id, userId).subscribe({
      next: () => {
        this.loadRoomMembers(this.currentRoom!.id);
        alert('Membre ajouté avec succès');
      },
      error: () => alert('Erreur lors de l\'ajout du membre')
    });
  }

  removeMemberFromRoom(userId: number): void {
    if (!this.currentRoom) return;
    this.chatService.removeMember(this.currentRoom.id, userId).subscribe({
      next: () => {
        this.loadRoomMembers(this.currentRoom!.id);
        alert('Membre retiré avec succès');
      },
      error: () => alert('Erreur lors de la suppression du membre')
    });
  }

  connectToRoomWebSocket(roomId: number): void {
    if (this.wsSubscription) {
      this.wsSubscription.unsubscribe();
    }

    this.wsSubscription = this.wsService.connectToChat(roomId).subscribe({
      next: (msg: WebSocketMessage) => {
        if (msg.message) {
          this.messages.push({
            id: Date.now(),
            room: roomId,
            sender: msg.user_id || 0,
            content: msg.message,
            created_at: new Date().toISOString(),
            is_read: false
          });
          this.cdr.markForCheck();
        }
      }
    });
  }

  selectUser(user: User): void {
    this.currentConversationUser = user;
    this.currentRoom = null;
    this.cdr.markForCheck();
    this.loadConversation(user.id);
  }

  loadConversation(userId: number): void {
    this.chatService.getConversation(userId).subscribe({
      next: (messages) => {
        this.directMessages = messages;
        this.cdr.markForCheck();
      },
      error: () => console.error('Erreur chargement conversation')
    });

    this.chatService.markAsRead(userId).subscribe();
    this.loadUnreadCount();
  }

  sendMessage(): void {
    if (!this.newMessage.trim()) return;

    if (this.currentRoom) {
      if (this.wsService.isConnected()) {
        this.wsService.sendMessage(this.newMessage, this.currentUser?.id);
      } else {
        this.chatService.sendRoomMessage(this.currentRoom.id, this.newMessage).subscribe({
          next: (message) => {
            this.messages.push(message);
            this.cdr.markForCheck();
          }
        });
      }
    } else if (this.currentConversationUser) {
      this.chatService.sendDirectMessage(this.currentConversationUser.id, this.newMessage).subscribe({
        next: (message) => {
          this.directMessages.push(message);
          this.cdr.markForCheck();
        }
      });
    }

    this.newMessage = '';
  }

  createRoom(): void {
    const name = prompt('Nom de la salle de chat:');
    if (name) {
      this.chatService.createChatRoom(name).subscribe({
        next: (room) => {
          this.chatRooms.push(room);
          this.cdr.markForCheck();
          this.selectRoom(room);
        },
        error: () => alert('Erreur lors de la creation de la salle')
      });
    }
  }

  getInitial(name: string): string {
    return name ? name.charAt(0).toUpperCase() : '?';
  }

  formatTime(dateString: string): string {
    const date = new Date(dateString);
    return date.toLocaleTimeString('fr-FR', { hour: '2-digit', minute: '2-digit' });
  }
}

