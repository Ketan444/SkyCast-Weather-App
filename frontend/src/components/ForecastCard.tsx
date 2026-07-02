import { motion } from "framer-motion";
import { CloudLightning, CloudRain, CloudSun, Sparkles, Sun } from "lucide-react";
import type { ForecastDay } from "../types/weather";
import { formatDate } from "../services/weatherService";

interface ForecastCardProps {
  day: ForecastDay;
  index: number;
}

const getForecastIcon = (weather: string) => {
  const normalized = weather.toLowerCase();

  if (normalized.includes("thunder") || normalized.includes("storm")) {
    return <CloudLightning size={20} />;
  }

  if (normalized.includes("rain") || normalized.includes("drizzle") || normalized.includes("shower")) {
    return <CloudRain size={20} />;
  }

  if (normalized.includes("cloud")) {
    return <CloudSun size={20} />;
  }

  return <Sun size={20} />;
};

function ForecastCard({ day, index }: ForecastCardProps) {
  return (
    <motion.article
      className="forecast-card"
      initial={{ opacity: 0, y: 18 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ delay: index * 0.05, duration: 0.24 }}
    >
      <div className="forecast-top">
        <span className="forecast-day">{formatDate(day.date)}</span>
        <span className="forecast-badge">
          <Sparkles size={12} />
          {day.weather}
        </span>
      </div>

      <div className="forecast-icon">{getForecastIcon(day.weather)}</div>

      <div className="forecast-temperatures">
        <strong>{Math.round(day.max_temperature)}°</strong>
        <span>{Math.round(day.min_temperature)}°</span>
      </div>

      <div className="forecast-meta">
        <span>Rain {Math.round(day.rain_probability)}%</span>
        <span>Wind {Math.round(day.max_wind_speed)} km/h</span>
      </div>
    </motion.article>
  );
}

export default ForecastCard;
