import { Component, Input } from '@angular/core';
import { CommonModule } from '@angular/common';
import { MovieRecommendation } from '../../models/movie.model';
import { MovieCardComponent } from '../movie-card/movie-card';

@Component({
  selector: 'app-movie-list',
  standalone: true,
  imports: [CommonModule, MovieCardComponent],
  templateUrl: './movie-list.html',
  styleUrls: ['./movie-list.scss']
})
export class MovieListComponent {
  @Input() movies: MovieRecommendation[] = [];
  @Input() loading: boolean = false;
  @Input() totalFound: number = 0;
}
