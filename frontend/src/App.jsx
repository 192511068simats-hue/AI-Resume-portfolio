import React, { useState } from 'react';
import './index.css';
import Hero from './components/Hero';
import UploadArea from './components/UploadArea';
import PortfolioPreview from './components/PortfolioPreview';

function App() {
  const [portfolioData, setPortfolioData] = useState(null);
  const [isProcessing, setIsProcessing] = useState(false);

  return (
    <div className="app-container">
      {/* Dynamic Background Elements */}
      <div className="shape shape-1"></div>
      <div className="shape shape-2"></div>
      <div className="shape shape-3"></div>

      <main className="container">
        <Hero />
        
        {!portfolioData && !isProcessing && (
          <UploadArea setIsProcessing={setIsProcessing} setPortfolioData={setPortfolioData} />
        )}
        
        {isProcessing && (
          <div className="processing-container" style={{textAlign: 'center', marginTop: '4rem', animation: 'fadeIn 0.5s ease'}}>
             <div className="loader" style={{marginBottom: '1rem'}}></div>
             <h2 className="text-gradient">Generating your portfolio...</h2>
             <p style={{color: 'var(--text-muted)', marginTop: '0.5rem'}}>Analyzing AI logic and styling templates.</p>
          </div>
        )}

        {portfolioData && !isProcessing && (
          <PortfolioPreview data={portfolioData} onReset={() => setPortfolioData(null)} />
        )}

      </main>
    </div>
  );
}

export default App;
