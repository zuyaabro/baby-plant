import "./Header.scss";

type HeaderProps = {
  theme: "light" | "dark";
  toggleTheme: () => void;
};

function Header({ theme, toggleTheme }: HeaderProps) {
  return (
    <header className="header">
      <button
        type="button"
        className="header__theme-toggle"
        onClick={toggleTheme}
        aria-label={
          theme === "light" ? "Switch to dark mode" : "Switch to light mode"
        }
      >
        {theme === "light" ? "dark" : "light"}
      </button>
      <h1>Baby Plant</h1>
      <p>Learn more about your plants</p>
    </header>
  );
}

export default Header;
