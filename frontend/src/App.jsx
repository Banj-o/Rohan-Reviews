// src/App.jsx
import './App.css';

import Header from './components/layout/Header';
import ReviewsPage from './pages/ReviewsPage';

function App() {
  return (
    <div className="app">
      <Header />
      <main className="app__main">
        <ReviewsPage />
      </main>
    </div>
  );
}

export default App;