import { AnalysisDashboard } from '@/components/analysis/AnalysisDashboard'

export default function AnalysisPage() {
  return (
    <div className="container mx-auto px-6 py-8 min-h-screen">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-institutional-900 mb-2">
          Analysis Workbench
        </h1>
        <p className="text-professional-600">
          Deep analytical insights from your research documents
        </p>
      </div>
      
      <AnalysisDashboard />
    </div>
  )
}