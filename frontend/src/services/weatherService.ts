import API from "./api";
import type {
  CurrentWeatherResponse,
  ForecastResponse,
  ForecastDay,
  WeatherCondition,
  WeatherDashboardData,
} from "../types/weather";

const normalizeWeatherText = (value: string) => value.toLowerCase();

export const mapCondition = (text: string, forecast: ForecastDay[] = []): WeatherCondition => {
  const normalized = normalizeWeatherText(text);
  const firstForecast = forecast[0]?.weather?.toLowerCase() ?? "";
  const combined = `${normalized} ${firstForecast}`;

  if (combined.includes("thunder") || combined.includes("storm")) {
    return "thunderstorm";
  }

  if (combined.includes("rain") || combined.includes("drizzle") || combined.includes("shower")) {
    return "rain";
  }

  if (combined.includes("cloud") || combined.includes("overcast")) {
    return "cloudy";
  }

  if (combined.includes("night") || combined.includes("clear") || combined.includes("sunny")) {
    return combined.includes("night") ? "night" : "sunny";
  }

  return "cloudy";
};

export const buildWeatherDashboardData = async (city: string): Promise<WeatherDashboardData> => {
  const [currentWeatherResponse, forecastResponse] = await Promise.all([
    API.get<CurrentWeatherResponse>(`/live-weather/current?city=${encodeURIComponent(city)}`),
    API.get<ForecastResponse>(`/forecast/5-day?city=${encodeURIComponent(city)}`),
  ]);

  const current = currentWeatherResponse.data.data;
  const forecast = forecastResponse.data.data.forecast;
  const condition = mapCondition(current.description, forecast);

  return {
    current: {
      ...current,
      feels_like: current.feels_like ?? current.temperature,
      pressure: current.pressure ?? 1013,
      visibility: current.visibility ?? 10,
      uv_index: current.uv_index ?? 3,
      cloud_cover: current.cloud_cover ?? 20,
    },
    forecast,
    coordinates: { lat: current.latitude, lng: current.longitude },
    condition,
  };
};

export const formatTime = (value: string) => {
  if (!value) return "—";

  const date = new Date(value);

  if (Number.isNaN(date.getTime())) {
    return value;
  }

  return date.toLocaleTimeString([], {
    hour: "numeric",
    minute: "2-digit",
  });
};

export const formatDate = (value: string) => {
  if (!value) return "—";

  const date = new Date(value);

  if (Number.isNaN(date.getTime())) {
    return value;
  }

  return date.toLocaleDateString([], {
    weekday: "short",
    month: "short",
    day: "numeric",
  });
};
