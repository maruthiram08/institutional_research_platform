import { ExecutiveDashboard } from '@/components/dashboard/ExecutiveDashboard'

export default function DashboardPage() {
  return (
    <div className="container mx-auto px-6 py-8 min-h-screen">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-institutional-900 mb-2">
          Executive Dashboard
        </h1>
        <p className="text-professional-600">
          Real-time portfolio insights and market intelligence
        </p>
      </div>
      
      <ExecutiveDashboard />
    </div>
  )
}