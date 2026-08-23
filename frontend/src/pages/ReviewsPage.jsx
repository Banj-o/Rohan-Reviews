// src/pages/ReviewsPage.jsx

import React from 'react';

import HeroSection from '../components/hero/HeroSection';
import AboutArchiveCard from '../components/about/AboutArchiveCard';
import EditorsPicksSection from '../components/sections/EditorsPicks';
import BrowseReviewsSection from '../components/sections/BrowseReviews';
import RecentlyReviewedSection from '../components/sections/RecentlyReviewed';

import './ReviewsPage.css';

function ReviewsPage() {
  return (
    <div className="reviews-page">
      {/* Top row: hero (left) + about card (right) */}
      <section className="reviews-page__intro">
        <div className="reviews-page__intro-main">
          <HeroSection />
        </div>
        <aside className="reviews-page__intro-aside">
          <AboutArchiveCard />
        </aside>
      </section>

      {/* Editor's Picks carousel */}
      <section className="reviews-page__section">
        <EditorsPicksSection />
      </section>

      {/* Browse filters */}
      <section className="reviews-page__section">
        <BrowseReviewsSection />
      </section>

      {/* Recently reviewed grid  */}
      <section className="reviews-page__section">
        <RecentlyReviewedSection />
      </section>
    </div>
  );
}

export default ReviewsPage;