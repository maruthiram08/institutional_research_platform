import { Card } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { 
  Settings, 
  User, 
  Bell, 
  Shield, 
  Database,
  FileText,
  BarChart3
} from 'lucide-react'

export default function SettingsPage() {
  return (
    <div className="container mx-auto px-6 py-8 min-h-screen">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-institutional-900 mb-2">
          Settings
        </h1>
        <p className="text-professional-600">
          Configure your research platform preferences
        </p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Profile Settings */}
        <Card className="p-6">
          <div className="flex items-center space-x-3 mb-4">
            <User className="h-6 w-6 text-institutional-600" />
            <h3 className="text-lg font-semibold text-institutional-900">
              Profile Settings
            </h3>
          </div>
          <div className="space-y-4">
            <div>
              <label className="block text-sm font-medium text-professional-700 mb-1">
                Institution Name
              </label>
              <p className="text-sm text-professional-600">
                Investment Management Firm
              </p>
            </div>
            <div>
              <label className="block text-sm font-medium text-professional-700 mb-1">
                User Role
              </label>
              <Badge variant="secondary">Portfolio Manager</Badge>
            </div>
            <div>
              <label className="block text-sm font-medium text-professional-700 mb-1">
                Account Status
              </label>
              <Badge variant="success">Active</Badge>
            </div>
          </div>
        </Card>

        {/* Notification Settings */}
        <Card className="p-6">
          <div className="flex items-center space-x-3 mb-4">
            <Bell className="h-6 w-6 text-institutional-600" />
            <h3 className="text-lg font-semibold text-institutional-900">
              Notifications
            </h3>
          </div>
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-professional-700">
                Document Processing Alerts
              </span>
              <Badge variant="success">Enabled</Badge>
            </div>
            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-professional-700">
                Risk Assessment Updates
              </span>
              <Badge variant="success">Enabled</Badge>
            </div>
            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-professional-700">
                Market Sentiment Alerts
              </span>
              <Badge variant="warning">Disabled</Badge>
            </div>
          </div>
        </Card>

        {/* Security Settings */}
        <Card className="p-6">
          <div className="flex items-center space-x-3 mb-4">
            <Shield className="h-6 w-6 text-institutional-600" />
            <h3 className="text-lg font-semibold text-institutional-900">
              Security
            </h3>
          </div>
          <div className="space-y-4">
            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-professional-700">
                Two-Factor Authentication
              </span>
              <Badge variant="success">Active</Badge>
            </div>
            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-professional-700">
                Session Timeout
              </span>
              <Badge variant="secondary">30 minutes</Badge>
            </div>
            <div className="flex items-center justify-between">
              <span className="text-sm font-medium text-professional-700">
                IP Whitelisting
              </span>
              <Badge variant="success">Enabled</Badge>
            </div>
          </div>
        </Card>

        {/* Processing Settings */}
        <Card className="p-6 lg:col-span-3">
          <div className="flex items-center space-x-3 mb-4">
            <BarChart3 className="h-6 w-6 text-institutional-600" />
            <h3 className="text-lg font-semibold text-institutional-900">
              Processing Preferences
            </h3>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div>
              <h4 className="text-sm font-semibold text-professional-900 mb-3">
                Document Analysis
              </h4>
              <div className="space-y-3">
                <div className="flex items-center justify-between">
                  <span className="text-sm text-professional-700">
                    Sentiment Analysis
                  </span>
                  <Badge variant="success">Enabled</Badge>
                </div>
                <div className="flex items-center justify-between">
                  <span className="text-sm text-professional-700">
                    Risk Assessment
                  </span>
                  <Badge variant="success">Enabled</Badge>
                </div>
                <div className="flex items-center justify-between">
                  <span className="text-sm text-professional-700">
                    Topic Extraction
                  </span>
                  <Badge variant="success">Enabled</Badge>
                </div>
              </div>
            </div>
            <div>
              <h4 className="text-sm font-semibold text-professional-900 mb-3">
                Output Settings
              </h4>
              <div className="space-y-3">
                <div className="flex items-center justify-between">
                  <span className="text-sm text-professional-700">
                    Detailed Reports
                  </span>
                  <Badge variant="success">Enabled</Badge>
                </div>
                <div className="flex items-center justify-between">
                  <span className="text-sm text-professional-700">
                    Executive Summaries
                  </span>
                  <Badge variant="success">Enabled</Badge>
                </div>
                <div className="flex items-center justify-between">
                  <span className="text-sm text-professional-700">
                    Data Export
                  </span>
                  <Badge variant="warning">Limited</Badge>
                </div>
              </div>
            </div>
          </div>
        </Card>

        {/* Storage & Data */}
        <Card className="p-6 lg:col-span-3">
          <div className="flex items-center space-x-3 mb-4">
            <Database className="h-6 w-6 text-institutional-600" />
            <h3 className="text-lg font-semibold text-institutional-900">
              Storage & Data Management
            </h3>
          </div>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
            <div>
              <h4 className="text-sm font-semibold text-professional-900 mb-3">
                Storage Usage
              </h4>
              <div className="space-y-2">
                <div className="flex justify-between text-sm">
                  <span className="text-professional-600">Used</span>
                  <span className="text-professional-900">2.4 GB / 10 GB</span>
                </div>
                <div className="w-full bg-professional-200 rounded-full h-2">
                  <div className="bg-institutional-600 h-2 rounded-full" style={{ width: '24%' }} />
                </div>
              </div>
            </div>
            <div>
              <h4 className="text-sm font-semibold text-professional-900 mb-3">
                Documents Processed
              </h4>
              <div className="text-2xl font-bold text-institutional-900">
                247
              </div>
              <p className="text-sm text-professional-600">
                This month
              </p>
            </div>
            <div>
              <h4 className="text-sm font-semibold text-professional-900 mb-3">
                Data Retention
              </h4>
              <div className="space-y-2">
                <div className="flex justify-between text-sm">
                  <span className="text-professional-600">Policy</span>
                  <span className="text-professional-900">7 years</span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-professional-600">Auto-delete</span>
                  <Badge variant="secondary">Disabled</Badge>
                </div>
              </div>
            </div>
          </div>
        </Card>
      </div>
    </div>
  )
}