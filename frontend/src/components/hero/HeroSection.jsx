// src/components/hero/HeroSection.jsx
import React from 'react';
import './HeroSection.css';
import HeroSearch from './HeroSearch';

function HeroSection() {
  return (
    <section className="hero">
      <div className="hero__content">
        <h1 className="hero__title">
          Search my
          <br />
          movie archive.
        </h1>
        <p className="hero__subtitle">
          Nearly 100 reviews. Just one click away.
        </p>

        <HeroSearch />
      </div>
    </section>
  );
}

export default HeroSection;