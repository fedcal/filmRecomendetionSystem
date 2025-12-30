import { Component, EventEmitter, OnInit, Output } from '@angular/core';
import { CommonModule } from '@angular/common';
import { FormsModule } from '@angular/forms';
import { ApiService } from '../../services/api.service';
import { RecommendationRequest, EveningType } from '../../models/movie.model';

@Component({
  selector: 'app-recommendation-form',
  standalone: true,
  imports: [CommonModule, FormsModule],
  templateUrl: './recommendation-form.html',
  styleUrls: ['./recommendation-form.scss']
})
export class RecommendationFormComponent implements OnInit {
  @Output() searchRecommendations = new EventEmitter<RecommendationRequest>();

  numPeople: number = 2;
  selectedEveningType: string = '';
  selectedGenres: string[] = [];
  minRating: number = 6.0;
  minYear: number = 2000;
  maxRuntime: number = 180;

  availableGenres: string[] = [];
  eveningTypes: EveningType[] = [];
  loading: boolean = false;
  showAdvancedFilters: boolean = false;

  constructor(private apiService: ApiService) {}

  ngOnInit() {
    this.loadGenres();
    this.loadEveningTypes();
  }

  loadGenres() {
    this.apiService.getGenres().subscribe({
      next: (response) => {
        this.availableGenres = response.genres;
      },
      error: (err) => console.error('Errore caricamento generi:', err)
    });
  }

  loadEveningTypes() {
    this.apiService.getEveningTypes().subscribe({
      next: (response) => {
        this.eveningTypes = response.eveningTypes;
      },
      error: (err) => console.error('Errore caricamento tipi serata:', err)
    });
  }

  toggleGenre(genre: string) {
    const index = this.selectedGenres.indexOf(genre);
    if (index > -1) {
      this.selectedGenres.splice(index, 1);
    } else {
      this.selectedGenres.push(genre);
    }
  }

  isGenreSelected(genre: string): boolean {
    return this.selectedGenres.includes(genre);
  }

  onSubmit() {
    if (!this.selectedEveningType) {
      alert('Seleziona un tipo di serata!');
      return;
    }

    if (this.selectedGenres.length === 0) {
      alert('Seleziona almeno un genere!');
      return;
    }

    const request: RecommendationRequest = {
      numPeople: this.numPeople,
      eveningType: this.selectedEveningType,
      genres: this.selectedGenres,
      minRating: this.minRating,
      minYear: this.minYear,
      maxRuntime: this.maxRuntime
    };

    this.searchRecommendations.emit(request);
  }

  toggleAdvancedFilters() {
    this.showAdvancedFilters = !this.showAdvancedFilters;
  }
}
