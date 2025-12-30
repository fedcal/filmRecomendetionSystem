import { Injectable } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Observable } from 'rxjs';
import {
  RecommendationRequest,
  RecommendationResponse,
  GenresResponse,
  StatsResponse,
  EveningTypesResponse
} from '../models/movie.model';

@Injectable({
  providedIn: 'root'
})
export class ApiService {
  private readonly API_URL = 'http://localhost:8000/api';

  constructor(private http: HttpClient) {}

  /**
   * Ottiene raccomandazioni film
   */
  getRecommendations(request: RecommendationRequest): Observable<RecommendationResponse> {
    return this.http.post<RecommendationResponse>(`${this.API_URL}/recommend`, request);
  }

  /**
   * Ottiene lista generi disponibili
   */
  getGenres(): Observable<GenresResponse> {
    return this.http.get<GenresResponse>(`${this.API_URL}/genres`);
  }

  /**
   * Ottiene statistiche dataset
   */
  getStats(): Observable<StatsResponse> {
    return this.http.get<StatsResponse>(`${this.API_URL}/stats`);
  }

  /**
   * Ottiene tipi di serata disponibili
   */
  getEveningTypes(): Observable<EveningTypesResponse> {
    return this.http.get<EveningTypesResponse>(`${this.API_URL}/evening-types`);
  }

  /**
   * Costruisce URL completo per poster TMDB
   */
  getPosterUrl(posterPath: string | null, size: string = 'w500'): string {
    if (!posterPath) {
      return 'assets/no-poster.png';
    }
    return `https://image.tmdb.org/t/p/${size}${posterPath}`;
  }
}
