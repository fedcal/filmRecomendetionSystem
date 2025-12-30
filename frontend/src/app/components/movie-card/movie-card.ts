import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';
import { MovieRecommendation } from '../../models/movie.model';
import { ApiService } from '../../services/api.service';

@Component({
  selector: 'app-movie-card',
  standalone: true,
  imports: [CommonModule],
  templateUrl: './movie-card.html',
  styleUrls: ['./movie-card.scss']
})
export class MovieCardComponent {
  @Input() movie!: MovieRecommendation;
  @Input() rank!: number;

  constructor(private apiService: ApiService) {}

  getPosterUrl(): string {
    return this.apiService.getPosterUrl(this.movie.posterPath);
  }

  getRatingStars(): number[] {
    const rating = this.movie.imdbRating || this.movie.voteAverage;
    const stars = Math.round(rating / 2);
    return Array(stars).fill(0);
  }

  getEmptyStars(): number[] {
    const rating = this.movie.imdbRating || this.movie.voteAverage;
    const stars = Math.round(rating / 2);
    return Array(5 - stars).fill(0);
  }

  getRuntimeDisplay(): string {
    if (!this.movie.runtime) return 'N/A';
    const hours = Math.floor(this.movie.runtime / 60);
    const minutes = this.movie.runtime % 60;
    return `${hours}h ${minutes}m`;
  }
}
