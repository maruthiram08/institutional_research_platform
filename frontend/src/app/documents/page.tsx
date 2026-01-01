import { DocumentManager } from '@/components/documents/DocumentManager'

export default function DocumentsPage() {
  return (
    <div className="container mx-auto px-6 py-8 min-h-screen">
      <div className="mb-8">
        <h1 className="text-3xl font-bold text-institutional-900 mb-2">
          Document Intelligence
        </h1>
        <p className="text-professional-600">
          Process, analyze, and extract insights from research documents
        </p>
      </div>
      
      <DocumentManager />
    </div>
  )
}