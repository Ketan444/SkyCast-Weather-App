export interface CurrentWeatherData {
  city: string;
  latitude: number;
  longitude: number;
  temperature: number;
  humidity: number;
  wind_speed: number;
  description: string;
  feels_like?: number;
  pressure?: number;
  visibility?: number;
  uv_index?: number;
  cloud_cover?: number;
}

export interface ForecastDay {
  date: string;
  weather: string;
  max_temperature: number;
  min_temperature: number;
  rain_probability: number;
  max_wind_speed: number;
  sunrise: string;
  sunset: string;
}

export interface ForecastData {
  city: string;
  latitude: number;
  longitude: number;
  forecast: ForecastDay[];
}

export interface CurrentWeatherResponse {
  success: boolean;
  message: string;
  data: CurrentWeatherData;
}

export interface ForecastResponse {
  success: boolean;
  message: string;
  data: ForecastData;
}

export type WeatherCondition = "sunny" | "rain" | "cloudy" | "thunderstorm" | "night";

export interface SearchHistoryItem {
  city: string;
  favorite: boolean;
  searchedAt: string;
  temperature?: number;
  description?: string;
}

export interface WeatherDashboardData {
  current: CurrentWeatherData;
  forecast: ForecastDay[];
  coordinates: { lat: number; lng: number };
  condition: WeatherCondition;
}
