import React, { useEffect, useState } from 'react';
import './Hero.css';

const Hero = () => {
  const [text, setText] = useState('');
  const fullText = "Transform Your Resume into a Stunning Portfolio";
  const [index, setIndex] = useState(0);

  useEffect(() => {
    if (index < fullText.length) {
      const timeout = setTimeout(() => {
        setText((prev) => prev + fullText.charAt(index));
        setIndex((prev) => prev + 1);
      }, 50); // Typing speed
      return () => clearTimeout(timeout);
    }
  }, [index, fullText]);

  return (
    <section className="hero-section">
      <div className="hero-content">
        <h1 className="hero-title">
          <span className="text-gradient">AI Portfolio Architect</span>
        </h1>
        <h2 className="hero-subtitle">
          {text}
          <span className="cursor">|</span>
        </h2>
        <p className="hero-description">
          Upload your resume, and let our AI engine design a personalized, vibrant web portfolio for you in seconds. Experience magic.
        </p>
      </div>
    </section>
  );
};

export default Hero;
