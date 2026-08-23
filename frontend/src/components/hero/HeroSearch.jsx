// src/components/hero/HeroSearch.jsx
import React from 'react';
import './HeroSearch.css';

function HeroSearch() {
  const popularTags = ['Dune', 'Supergirl', 'Obsession', 'The Batman', 'Interstellar'];

  return (
    <>
      <form
        className="hero-search"
        onSubmit={(e) => {
          e.preventDefault();
        }}
      >
        <input
          className="hero-search__input"
          type="text"
          placeholder="Search my reviews..."
        />
        <button className="hero-search__button" type="submit">
          Search
        </button>
      </form>

      <div className="hero-search__popular">
        <span className="hero-search__popular-label">Popular searches:</span>
        <div className="hero-search__tags">
          {popularTags.map((tag) => (
            <button key={tag} type="button" className="hero-search__tag">
              {tag}
            </button>
          ))}
        </div>
      </div>
    </>
  );
}

export default HeroSearch;