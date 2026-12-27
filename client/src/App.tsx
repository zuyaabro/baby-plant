import Footer from "./components/Footer/Footer";
import Header from "./components/Header/Header";
import ImageUpload from "./components/ImageUpload/ImageUpload";
import { useState, useEffect } from "react";

function App() {
  const [theme, setTheme] = useState<"light" | "dark">(() => {
    const savedTheme = localStorage.getItem("theme"); //lazy initialization

    return savedTheme === "dark" ? "dark" : "light";
  });

  function toggleTheme() {
    setTheme(theme === "light" ? "dark" : "light");
  }

  useEffect(() => {
    document.documentElement.dataset.theme = theme;
    localStorage.setItem("theme", theme); //save selected theme in browser
  }, [theme]);

  return (
    <>
      <Header theme={theme} toggleTheme={toggleTheme} />
      <main>
        <ImageUpload />
      </main>
      <Footer />
    </>
  );
}

export default App;
