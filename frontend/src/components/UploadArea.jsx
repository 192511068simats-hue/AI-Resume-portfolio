import React, { useState, useRef } from 'react';
import './UploadArea.css';

const UploadArea = ({ setIsProcessing, setPortfolioData }) => {
  const [isDragOver, setIsDragOver] = useState(false);
  const [file, setFile] = useState(null);
  const fileInputRef = useRef(null);

  const handleDragOver = (e) => {
    e.preventDefault();
    setIsDragOver(true);
  };

  const handleDragLeave = (e) => {
    e.preventDefault();
    setIsDragOver(false);
  };

  const handleDrop = (e) => {
    e.preventDefault();
    setIsDragOver(false);
    const droppedFile = e.dataTransfer.files[0];
    validateAndSetFile(droppedFile);
  };

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0];
    validateAndSetFile(selectedFile);
  };

  const validateAndSetFile = (file) => {
    if (file && (file.type === 'application/pdf' || file.name.endsWith('.pdf') || file.name.endsWith('.docx'))) {
      setFile(file);
    } else {
      alert("Please upload a valid PDF or DOCX file.");
    }
  };

  const handleUpload = async () => {
    if (!file) return;
    
    setIsProcessing(true);
    
    const formData = new FormData();
    formData.append('file', file);

    try {
        const apiUrl = import.meta.env.VITE_API_URL 
            ? `${import.meta.env.VITE_API_URL}/api/upload-resume`
            : 'http://localhost:5000/api/upload-resume';

        const response = await fetch(apiUrl, {
            method: 'POST',
            body: formData,
        });
        
        const result = await response.json();
        
        if (response.ok && result.data) {
            setPortfolioData(result.data.parsed_data);
        } else {
            alert(result.error || "Failed to generate portfolio from this file.");
        }
    } catch (error) {
        console.error("Upload error:", error);
        alert("Network error: Could not reach the backend server. Please verify Flask is running.");
    } finally {
        setIsProcessing(false);
    }
  };

  return (
    <section className="upload-section">
      <div 
        className={`upload-box glass-card ${isDragOver ? 'drag-over' : ''}`}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
        onClick={() => fileInputRef.current?.click()}
      >
        <div className="upload-icon-container">
          <svg className="upload-icon" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
            <path d="M12 15V3M12 3L8 7M12 3L16 7M21 15V19C21 19.5304 20.7893 20.0391 20.4142 20.4142C20.0391 20.7893 19.5304 21 19 21H5C4.46957 21 3.96086 20.7893 3.58579 20.4142C3.21071 20.0391 3 19.5304 3 19V15" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round"/>
          </svg>
        </div>
        
        {file ? (
          <div className="file-info">
             <p className="file-name">{file.name}</p>
             <p className="file-size">{(file.size / 1024 / 1024).toFixed(2)} MB</p>
          </div>
        ) : (
          <div className="upload-text">
            <h3>Drag & Drop your resume</h3>
            <p>or click to browse (PDF, DOCX)</p>
          </div>
        )}
        
        <input 
          type="file" 
          ref={fileInputRef} 
          style={{ display: 'none' }} 
          accept=".pdf,.docx"
          onChange={handleFileChange}
        />
      </div>

      {file && (
        <button className="btn-primary upload-btn" onClick={handleUpload}>
          Generate Portfolio ✨
        </button>
      )}
    </section>
  );
};

export default UploadArea;
