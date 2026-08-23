// src/components/layout/Header.jsx
import React from 'react';
import './Header.css';

function Header() {
  return (
    <header className="header">
      <div className="header__inner">
        {/* Left: Logo / brand */}
        <div className="header__brand">
          <span className="header__logo">Rohan Reviews</span>
        </div>

        {/* Center: Navigation */}
        <nav className="header__nav">
          <a href="#" className="header__nav-item">
            Home
          </a>
          <a href="#" className="header__nav-item header__nav-item--active">
            Reviews
          </a>
          <a href="#" className="header__nav-item">
            Settings
          </a>
        </nav>

        <div className="header__right" />
      </div>
    </header>
  );
}

export default Header;