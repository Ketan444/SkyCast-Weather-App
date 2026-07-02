import { MapContainer, Marker, Popup, TileLayer } from "react-leaflet";
import L from "leaflet";
import type { CurrentWeatherData } from "../types/weather";

interface WeatherMapProps {
  city: CurrentWeatherData | null;
  coordinates: { lat: number; lng: number };
}

const markerIcon = new L.DivIcon({
  html: "🌤",
  className: "weather-map-marker",
  iconSize: [36, 36],
  iconAnchor: [18, 36],
});

function WeatherMap({ city, coordinates }: WeatherMapProps) {
  if (!city) {
    return (
      <div className="map-card empty-state">
        <p>Search for a city to view the live map.</p>
      </div>
    );
  }

  return (
    <div className="map-card">
      <div className="map-header">
        <div>
          <p className="eyebrow">Live map</p>
          <h3>{city.city}</h3>
        </div>
        <span className="map-chip">Interactive</span>
      </div>

      <MapContainer center={[coordinates.lat, coordinates.lng]} zoom={8} scrollWheelZoom>
        <TileLayer
          attribution='&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'
          url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png"
        />
        <Marker position={[coordinates.lat, coordinates.lng]} icon={markerIcon}>
          <Popup>
            <strong>{city.city}</strong>
            <br />
            {Math.round(city.temperature)}°C • {city.description}
          </Popup>
        </Marker>
      </MapContainer>
    </div>
  );
}

export default WeatherMap;
