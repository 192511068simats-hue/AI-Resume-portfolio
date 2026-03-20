import React, { useEffect } from 'react';
import './PortfolioPreview.css';

const PortfolioPreview = ({ data, onReset }) => {
  useEffect(() => {
    window.scrollTo({ top: document.body.scrollHeight, behavior: 'smooth' });
  }, []);

  const mockedProjects = data.projects?.length > 0 ? data.projects : [
    { name: "E-Commerce Platform", desc: "Built a full-stack e-commerce solution using React and Node.js." },
    { name: "AI Data Dashboard", desc: "Data visualization dashboard for AI metrics using Vite and Recharts." }
  ];

  const mockedExp = data.experience?.length > 0 ? data.experience : [
    { role: "Senior Software Engineer", company: "TechNova", year: "2021 - Present" },
    { role: "Frontend Developer", company: "Creative Web Solutions", year: "2018 - 2021" }
  ];

  return (
    <div className="portfolio-preview glass-card">
      <div className="portfolio-header">
        <h2 className="text-gradient">Portfolio Generated Successfully!</h2>
        <button className="btn-outline" onClick={onReset}>Start Over</button>
      </div>

      <div className="portfolio-content">
        <div className="profile-section">
           <div className="avatar-glow">
             <div className="avatar">{data.name?.charAt(0) || 'U'}</div>
           </div>
           <h3>{data.name || 'User Name'}</h3>
           <p className="title">{data.title || 'Professional Title'}</p>
        </div>

        <div className="section-divider"></div>

        <div className="skills-section fade-in-up">
          <h4>Top Skills & Expertise</h4>
          <div className="skills-grid">
            {data.skills?.map((skill, idx) => (
              <div key={idx} className="skill-tag" style={{animationDelay: `${idx * 0.15}s`}}>
                <span className="skill-name">{skill}</span>
                <div className="skill-bar">
                  <div className="skill-progress" style={{width: `${Math.random() * 40 + 60}%`}}></div>
                </div>
              </div>
            ))}
          </div>
        </div>

        <div className="projects-section fade-in-up" style={{animationDelay: '0.4s'}}>
          <h4>Featured Projects</h4>
          <div className="projects-grid">
             {mockedProjects.map((proj, idx) => (
               <div key={idx} className="project-card">
                 <div className="project-icon">🚀</div>
                 <h5>{proj.name}</h5>
                 <p>{proj.desc}</p>
               </div>
             ))}
          </div>
        </div>

        <div className="experience-section fade-in-up" style={{animationDelay: '0.8s'}}>
          <h4>Experience Timeline</h4>
          <div className="timeline">
             {mockedExp.map((exp, idx) => (
               <div key={idx} className="timeline-item">
                 <div className="timeline-dot"></div>
                 <div className="timeline-content">
                    <h5>{exp.role}</h5>
                    <h6>{exp.company} <span className="year">• {exp.year}</span></h6>
                 </div>
               </div>
             ))}
          </div>
        </div>
      </div>
    </div>
  );
};

export default PortfolioPreview;
