/**
 * Modelli TypeScript per le API
 */

export interface RecommendationRequest {
  numPeople: number;
  eveningType: string;
  genres: string[];
  minRating?: number;
  minYear?: number;
  maxRuntime?: number;
}

export interface MovieRecommendation {
  id: string;
  title: string;
  overview: string;
  genres: string;
  voteAverage: number;
  imdbRating: number | null;
  runtime: number | null;
  releaseDate: string;
  posterPath: string | null;
  cast: string | null;
  director: string | null;
  score: number;
}

export interface RecommendationResponse {
  recommendations: MovieRecommendation[];
  totalFound: number;
}

export interface EveningType {
  value: string;
  label: string;
  description: string;
  suggestedGenres: string[];
}

export interface EveningTypesResponse {
  eveningTypes: EveningType[];
}

export interface GenresResponse {
  genres: string[];
}

export interface StatsResponse {
  totalMovies: number;
  totalGenres: number;
  avgRating: number;
  avgRuntime: number;
  yearRange: {
    min: number;
    max: number;
  };
}
