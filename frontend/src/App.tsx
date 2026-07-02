import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [city, setCity] = useState("");
  const [weather, setWeather] = useState<any>(null);
  const [forecast, setForecast] = useState<any[]>([]);
  const [loading, setLoading] = useState(false);

  const searchWeather = async () => {
    if (!city) return;

    try {
      setLoading(true);

      // Current Weather
      const weatherResponse = await axios.get(
        `http://127.0.0.1:8000/live-weather/current?city=${city}`
      );

      setWeather(weatherResponse.data.data);

      // Forecast
      const forecastResponse = await axios.get(
        `http://127.0.0.1:8000/forecast/5-day?city=${city}`
      );

      // IMPORTANT
      setForecast(forecastResponse.data.data.forecast);
    } catch (error) {
      console.error(error);
      alert("Unable to fetch weather");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <div className="container">
        <h1>🌤 SkyCast Weather</h1>

        <p className="subtitle">Live Weather Dashboard</p>

        <div className="search-box">
          <input
            type="text"
            placeholder="Enter city..."
            value={city}
            onChange={(e) => setCity(e.target.value)}
          />

          <button onClick={searchWeather}>Search</button>
        </div>

        <div className="card">
          <h2>Current Weather</h2>

          {loading ? (
            <p>Loading...</p>
          ) : weather ? (
            <>
              <p>📍 City : {weather.city}</p>
              <p>🌡 Temperature : {weather.temperature} °C</p>
              <p>💧 Humidity : {weather.humidity}%</p>
              <p>💨 Wind Speed : {weather.wind_speed} km/h</p>
              <p>☁ Description : {weather.description}</p>
            </>
          ) : (
            <p>Search a city to view weather.</p>
          )}
        </div>

        <div className="card">
          <h2>📅 5-Day Forecast</h2>

          {forecast.length === 0 ? (
            <p>No forecast available.</p>
          ) : (
            <div className="forecast-grid">
              {forecast.map((day, index) => (
                <div className="forecast-item" key={index}>
                  <h3>{day.date}</h3>

                  <p>🌤 {day.weather}</p>

                  <p>🌡 Max : {day.max_temperature}°C</p>

                  <p>❄ Min : {day.min_temperature}°C</p>

                  <p>🌧 Rain : {day.rain_probability}%</p>

                  <p>💨 Wind : {day.max_wind_speed} km/h</p>
                </div>
              ))}
            </div>
          )}
        </div>

        <footer>
          <h2>👨‍💻 Developed By</h2>

          <p>
            <strong>Ketan Malviya</strong>
          </p>

          <p>AI Engineer Intern Candidate</p>

          <hr />

          <h2>🚀 About PM Accelerator</h2>

          <p>
            PM Accelerator empowers aspiring Product Managers,
            AI Engineers, UI/UX Designers and Data Scientists
            through mentorship, real-world projects and career
            development.
          </p>

          <a
            href="https://www.linkedin.com/company/product-manager-accelerator/"
            target="_blank"
            rel="noreferrer"
          >
            PM Accelerator LinkedIn
          </a>
        </footer>
      </div>
    </div>
  );
}

export default App;