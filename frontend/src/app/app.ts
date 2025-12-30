import { Component } from '@angular/core';
import { CommonModule } from '@angular/common';
import { RecommendationFormComponent } from './components/recommendation-form/recommendation-form';
import { MovieListComponent } from './components/movie-list/movie-list';
import { ApiService } from './services/api.service';
import { MovieRecommendation, RecommendationRequest } from './models/movie.model';

@Component({
  selector: 'app-root',
  standalone: true,
  imports: [CommonModule, RecommendationFormComponent, MovieListComponent],
  templateUrl: './app.html',
  styleUrls: ['./app.scss']
})
export class App {
  title = 'Film Recommender System';
  movies: MovieRecommendation[] = [];
  loading: boolean = false;
  totalFound: number = 0;
  error: string | null = null;

  constructor(private apiService: ApiService) {}

  onSearchRecommendations(request: RecommendationRequest) {
    this.loading = true;
    this.error = null;

    this.apiService.getRecommendations(request).subscribe({
      next: (response) => {
        this.movies = response.recommendations;
        this.totalFound = response.totalFound;
        this.loading = false;

        if (this.movies.length > 0) {
          setTimeout(() => {
            const resultsElement = document.getElementById('results-section');
            resultsElement?.scrollIntoView({ behavior: 'smooth', block: 'start' });
          }, 100);
        }
      },
      error: (err) => {
        console.error('Errore nella ricerca:', err);
        this.error = 'Si è verificato un errore durante la ricerca. Riprova.';
        this.loading = false;
        this.movies = [];
      }
    });
  }
}
