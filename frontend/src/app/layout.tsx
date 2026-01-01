import './globals.css'
import type { Metadata } from 'next'
import { Inter, Roboto, JetBrains_Mono } from 'next/font/google'

const inter = Inter({ 
  subsets: ['latin'],
  weight: ['300', '400', '500', '600', '700'],
})

export const metadata: Metadata = {
  title: 'Institutional Research Platform',
  description: 'Advanced document intelligence and analysis for institutional investors',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en" className={inter.className}>
      <body style={{ 
        margin: 0, 
        fontFamily: 'Inter, system-ui, sans-serif',
        backgroundColor: '#f9fafb',
        color: '#111827'
      }}>
        <div style={{ minHeight: '100vh', display: 'flex', flexDirection: 'column' }}>
          <nav style={{
            backgroundColor: 'white',
            borderBottom: '1px solid #e5e7eb',
            padding: '1rem 0'
          }}>
            <div className="container">
              <div style={{ display: 'flex', alignItems: 'center', justifyContent: 'space-between' }}>
                <a href="/" style={{ 
                  display: 'flex', 
                  alignItems: 'center', 
                  textDecoration: 'none', 
                  color: '#1e40af',
                  fontSize: '1.25rem',
                  fontWeight: 'bold'
                }}>
                  📊 Research Platform
                </a>
                <div style={{ display: 'flex', gap: '2rem' }}>
                  <a href="/dashboard" style={{ color: '#6b7280', textDecoration: 'none' }}>Dashboard</a>
                  <a href="/documents" style={{ color: '#6b7280', textDecoration: 'none' }}>Documents</a>
                  <a href="/analysis" style={{ color: '#6b7280', textDecoration: 'none' }}>Analysis</a>
                  <a href="/settings" style={{ color: '#6b7280', textDecoration: 'none' }}>Settings</a>
                </div>
              </div>
            </div>
          </nav>
          
          <main style={{ flex: 1 }}>
            {children}
          </main>
          
          <footer style={{
            backgroundColor: '#f9fafb',
            borderTop: '1px solid #e5e7eb',
            padding: '2rem 0',
            marginTop: 'auto'
          }}>
            <div className="container">
              <div style={{ textAlign: 'center', color: '#6b7280' }}>
                <p>© 2024 Institutional Research Platform. All rights reserved.</p>
              </div>
            </div>
          </footer>
        </div>
      </body>
    </html>
  )
}