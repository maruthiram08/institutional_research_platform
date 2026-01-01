export default function TestPage() {
  return (
    <div style={{ padding: '2rem', fontFamily: 'Arial, sans-serif' }}>
      <h1>✅ Frontend is Working!</h1>
      <p>Next.js server is running successfully.</p>
      <p>Visit the main pages:</p>
      <ul>
        <li><a href="/">Homepage</a></li>
        <li><a href="/dashboard">Dashboard</a></li>
        <li><a href="/documents">Documents</a></li>
        <li><a href="/analysis">Analysis</a></li>
        <li><a href="/settings">Settings</a></li>
      </ul>
    </div>
  )
}