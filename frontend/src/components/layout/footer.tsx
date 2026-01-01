export function Footer() {
  return (
    <footer className="bg-professional-50 border-t border-professional-200">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-8">
          {/* Company Info */}
          <div className="col-span-1 md:col-span-2">
            <h3 className="text-lg font-semibold text-institutional-900 mb-4">
              Institutional Research Platform
            </h3>
            <p className="text-professional-600 mb-4">
              Advanced document intelligence and analysis for institutional investors. 
              Powered by cutting-edge AI and machine learning technologies.
            </p>
            <div className="text-sm text-professional-500">
              <p>© 2024 Institutional Research Platform. All rights reserved.</p>
            </div>
          </div>

          {/* Quick Links */}
          <div>
            <h4 className="text-sm font-semibold text-institutional-900 mb-4">
              Platform
            </h4>
            <ul className="space-y-2 text-sm text-professional-600">
              <li>
                <a href="/dashboard" className="hover:text-institutional-900 transition-colors">
                  Dashboard
                </a>
              </li>
              <li>
                <a href="/documents" className="hover:text-institutional-900 transition-colors">
                  Documents
                </a>
              </li>
              <li>
                <a href="/analysis" className="hover:text-institutional-900 transition-colors">
                  Analysis
                </a>
              </li>
            </ul>
          </div>

          {/* Support */}
          <div>
            <h4 className="text-sm font-semibold text-institutional-900 mb-4">
              Support
            </h4>
            <ul className="space-y-2 text-sm text-professional-600">
              <li>
                <a href="/docs" className="hover:text-institutional-900 transition-colors">
                  Documentation
                </a>
              </li>
              <li>
                <a href="/help" className="hover:text-institutional-900 transition-colors">
                  Help Center
                </a>
              </li>
              <li>
                <a href="/contact" className="hover:text-institutional-900 transition-colors">
                  Contact Support
                </a>
              </li>
            </ul>
          </div>
        </div>

        {/* Bottom Bar */}
        <div className="mt-8 pt-8 border-t border-professional-200">
          <div className="flex flex-col sm:flex-row justify-between items-center space-y-4 sm:space-y-0">
            <div className="text-sm text-professional-500">
              Built for institutional investors and research professionals
            </div>
            <div className="flex items-center space-x-6 text-sm text-professional-500">
              <span>Version 1.0.0</span>
              <span>•</span>
              <span>Enterprise Ready</span>
            </div>
          </div>
        </div>
      </div>
    </footer>
  )
}