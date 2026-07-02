import { useState } from "react";
import "./App.css";

function App() {
  const [city, setCity] = useState("");

  return (
    <div className="app">
      <div className="container">
        <h1>🌤 SkyCast Weather</h1>

        <p className="subtitle">
          Live Weather Dashboard
        </p>

        <div className="search-box">
          <input
            type="text"
            placeholder="Enter city..."
            value={city}
            onChange={(e) => setCity(e.target.value)}
          />

          <button>Search</button>
        </div>

        <div className="card">
          <h2>Current Weather</h2>

          <p>🌡 Temperature : -- °C</p>
          <p>💧 Humidity : -- %</p>
          <p>💨 Wind Speed : -- km/h</p>
          <p>☁ Description : --</p>
        </div>

        <div className="card">
          <h2>5-Day Forecast</h2>

          <p>No forecast available.</p>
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