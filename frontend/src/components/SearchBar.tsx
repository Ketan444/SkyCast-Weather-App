import { Search, SunMoon } from "lucide-react";

interface SearchBarProps {
  query: string;
  onQueryChange: (value: string) => void;
  onSubmit: () => void;
  loading: boolean;
  theme: "light" | "dark";
  onToggleTheme: () => void;
}

function SearchBar({
  query,
  onQueryChange,
  onSubmit,
  loading,
  theme,
  onToggleTheme,
}: SearchBarProps) {
  return (
    <div className="search-shell">
      <div className="search-field">
        <Search size={18} />
        <input
          type="text"
          value={query}
          onChange={(event) => onQueryChange(event.target.value)}
          onKeyDown={(event) => event.key === "Enter" && onSubmit()}
          placeholder="Search city"
          aria-label="Search city"
        />
      </div>

      <button className="ghost-button" type="button" onClick={onToggleTheme}>
        <SunMoon size={18} />
        {theme === "light" ? "Dark" : "Light"}
      </button>

      <button className="primary-button" type="button" onClick={onSubmit} disabled={loading}>
        {loading ? "Loading..." : "Search"}
      </button>
    </div>
  );
}

export default SearchBar;
