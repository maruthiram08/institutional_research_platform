export default function Home() {
  return (
    <div style={{ minHeight: '100vh', backgroundColor: '#f9fafb' }}>
      <div className="container" style={{ paddingTop: '2rem', paddingBottom: '2rem' }}>
        <div style={{ textAlign: 'center', marginBottom: '3rem' }}>
          <h1 style={{ 
            fontSize: '2.25rem', 
            fontWeight: 'bold', 
            color: '#1e3a8a', 
            marginBottom: '0.5rem' 
          }}>
            Institutional Research Dashboard
          </h1>
          <p style={{ color: '#6b7280', fontSize: '1.125rem' }}>
            Advanced document intelligence and analysis for institutional decision making
          </p>
        </div>
        
        <div style={{ 
          display: 'grid', 
          gridTemplateColumns: 'repeat(12, 1fr)', 
          gap: '1.5rem',
          maxWidth: '1200px',
          margin: '0 auto'
        }}>
          <div style={{ gridColumn: 'span 12' }}>
            <div className="card">
              <h2 style={{ fontSize: '1.5rem', fontWeight: 'bold', marginBottom: '1rem', color: '#1e3a8a' }}>
                Executive Dashboard
              </h2>
              <div style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fit, minmax(250px, 1fr))', gap: '1rem' }}>
                <div className="card" style={{ backgroundColor: '#eff6ff' }}>
                  <h3 style={{ color: '#1e40af', marginBottom: '0.5rem' }}>Portfolio Performance</h3>
                  <div style={{ fontSize: '1.5rem', fontWeight: 'bold', color: '#16a34a' }}>+12.3%</div>
                  <div style={{ color: '#6b7280', fontSize: '0.875rem' }}>+2.1% vs last month</div>
                </div>
                <div className="card" style={{ backgroundColor: '#fff7ed' }}>
                  <h3 style={{ color: '#1e40af', marginBottom: '0.5rem' }}>Risk Score</h3>
                  <div style={{ fontSize: '1.5rem', fontWeight: 'bold', color: '#ea580c' }}>7.2/10</div>
                  <div style={{ color: '#6b7280', fontSize: '0.875rem' }}>Moderate risk level</div>
                </div>
                <div className="card" style={{ backgroundColor: '#f0fdf4' }}>
                  <h3 style={{ color: '#1e40af', marginBottom: '0.5rem' }}>Documents Processed</h3>
                  <div style={{ fontSize: '1.5rem', fontWeight: 'bold', color: '#16a34a' }}>1,247</div>
                  <div style={{ color: '#6b7280', fontSize: '0.875rem' }}>+156 this month</div>
                </div>
              </div>
            </div>
          </div>
          
          <div style={{ gridColumn: 'span 12' }}>
            <div className="card">
              <h2 style={{ fontSize: '1.5rem', fontWeight: 'bold', marginBottom: '1rem', color: '#1e3a8a' }}>
                Document Intelligence
              </h2>
              <div style={{ 
                border: '2px dashed #d1d5db', 
                borderRadius: '0.5rem', 
                padding: '2rem', 
                textAlign: 'center',
                backgroundColor: '#f9fafb'
              }}>
                <div style={{ fontSize: '3rem', marginBottom: '1rem' }}>📄</div>
                <h3 style={{ fontSize: '1.125rem', fontWeight: '600', marginBottom: '0.5rem' }}>
                  Upload Research Documents
                </h3>
                <p style={{ color: '#6b7280', marginBottom: '1rem' }}>
                  Drag & drop files here or click to select
                </p>
                <p style={{ color: '#9ca3af', fontSize: '0.875rem' }}>
                  Supports PDF, DOCX, DOC (up to 50MB)
                </p>
                <button className="btn btn-primary" style={{ marginTop: '1rem' }}>
                  Select Files
                </button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}