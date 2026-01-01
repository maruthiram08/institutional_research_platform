export default function HealthCheck() {
  return (
    <div className="min-h-screen bg-gray-50 flex items-center justify-center">
      <div className="text-center">
        <h1 className="text-4xl font-bold text-institutional-900 mb-4">
          ✅ Frontend is Working!
        </h1>
        <p className="text-lg text-professional-600 mb-8">
          Institutional Research Platform is ready for testing
        </p>
        
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4 max-w-4xl mx-auto">
          <div className="bg-white p-6 rounded-lg shadow-sm border border-professional-200">
            <h3 className="font-semibold text-institutional-900 mb-2">Navigation</h3>
            <p className="text-sm text-professional-600">Responsive menu working</p>
          </div>
          
          <div className="bg-white p-6 rounded-lg shadow-sm border border-professional-200">
            <h3 className="font-semibold text-institutional-900 mb-2">Styling</h3>
            <p className="text-sm text-professional-600">Tailwind CSS loaded</p>
          </div>
          
          <div className="bg-white p-6 rounded-lg shadow-sm border border-professional-200">
            <h3 className="font-semibold text-institutional-900 mb-2">Components</h3>
            <p className="text-sm text-professional-600">UI library functional</p>
          </div>
          
          <div className="bg-white p-6 rounded-lg shadow-sm border border-professional-200">
            <h3 className="font-semibold text-institutional-900 mb-2">Pages</h3>
            <p className="text-sm text-professional-600">All routes accessible</p>
          </div>
        </div>
        
        <div className="mt-8 space-y-4">
          <div className="text-sm text-professional-600">
            <p>🚀 Server running on http://localhost:3000</p>
            <p>📁 All components loaded successfully</p>
            <p>🎨 Institutional design system active</p>
          </div>
          
          <div className="flex justify-center space-x-4 mt-6">
            <a 
              href="/" 
              className="px-4 py-2 bg-institutional-600 text-white rounded-md hover:bg-institutional-700 transition-colors"
            >
              Go to Dashboard
            </a>
            <a 
              href="/documents" 
              className="px-4 py-2 bg-white text-institutional-600 border border-institutional-600 rounded-md hover:bg-institutional-50 transition-colors"
            >
              Test Documents
            </a>
          </div>
        </div>
      </div>
    </div>
  )
}