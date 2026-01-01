'use client'

import { useState, useCallback } from 'react'
import { useDropzone } from 'react-dropzone'
import { Card } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { Button } from '@/components/ui/button'
import { 
  Upload, 
  FileText, 
  Clock, 
  CheckCircle, 
  AlertCircle,
  Download,
  Eye,
  Trash2,
  Filter,
  Search
} from 'lucide-react'

interface Document {
  id: string
  name: string
  type: string
  size: string
  uploadDate: string
  status: 'processing' | 'completed' | 'error' | 'pending'
  progress?: number
  extractedData?: {
    sentiment?: string
    riskLevel?: string
    keyTopics?: string[]
  }
}

const mockDocuments: Document[] = [
  {
    id: '1',
    name: 'Q4_2024_Technology_Sector_Analysis.pdf',
    type: 'PDF',
    size: '2.4 MB',
    uploadDate: '2024-12-30',
    status: 'completed',
    extractedData: {
      sentiment: 'Bullish',
      riskLevel: 'Low',
      keyTopics: ['AI', 'Cloud Computing', 'Semiconductors']
    }
  },
  {
    id: '2',
    name: 'Healthcare_Innovation_Report_2024.docx',
    type: 'DOCX',
    size: '1.8 MB',
    uploadDate: '2024-12-29',
    status: 'processing',
    progress: 65
  },
  {
    id: '3',
    name: 'ESG_Investment_Strategy.pdf',
    type: 'PDF',
    size: '3.1 MB',
    uploadDate: '2024-12-28',
    status: 'completed',
    extractedData: {
      sentiment: 'Positive',
      riskLevel: 'Medium',
      keyTopics: ['Sustainability', 'Governance', 'Renewable Energy']
    }
  },
  {
    id: '4',
    name: 'Market_Volatility_Analysis_Q4.docx',
    type: 'DOCX',
    size: '1.2 MB',
    uploadDate: '2024-12-27',
    status: 'error'
  }
]

export function DocumentManager() {
  const [documents, setDocuments] = useState<Document[]>(mockDocuments)
  const [searchTerm, setSearchTerm] = useState('')
  const [statusFilter, setStatusFilter] = useState<string>('all')

  const onDrop = useCallback((acceptedFiles: File[]) => {
    const newDocuments: Document[] = acceptedFiles.map((file, index) => ({
      id: `new-${Date.now()}-${index}`,
      name: file.name,
      type: file.name.split('.').pop()?.toUpperCase() || 'UNKNOWN',
      size: formatFileSize(file.size),
      uploadDate: new Date().toISOString().split('T')[0],
      status: 'pending',
      progress: 0
    }))

    setDocuments(prev => [...newDocuments, ...prev])

    // Simulate processing
    newDocuments.forEach((doc) => {
      setTimeout(() => {
        setDocuments(prev => prev.map(d => 
          d.id === doc.id ? { ...d, status: 'processing', progress: 25 } : d
        ))
      }, 1000)

      setTimeout(() => {
        setDocuments(prev => prev.map(d => 
          d.id === doc.id ? { ...d, progress: 75 } : d
        ))
      }, 3000)

      setTimeout(() => {
        setDocuments(prev => prev.map(d => 
          d.id === doc.id ? { 
            ...d, 
            status: 'completed', 
            progress: 100,
            extractedData: {
              sentiment: ['Bullish', 'Neutral', 'Bearish'][Math.floor(Math.random() * 3)],
              riskLevel: ['Low', 'Medium', 'High'][Math.floor(Math.random() * 3)],
              keyTopics: ['Technology', 'Market Trends', 'Investment Strategy'].slice(0, Math.floor(Math.random() * 3) + 1)
            }
          } : d
        ))
      }, 5000)
    })
  }, [])

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'application/pdf': ['.pdf'],
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
      'application/msword': ['.doc']
    },
    maxSize: 50 * 1024 * 1024 // 50MB
  })

  const filteredDocuments = documents.filter(doc => {
    const matchesSearch = doc.name.toLowerCase().includes(searchTerm.toLowerCase())
    const matchesStatus = statusFilter === 'all' || doc.status === statusFilter
    return matchesSearch && matchesStatus
  })

  const handleDelete = (docId: string) => {
    setDocuments(prev => prev.filter(doc => doc.id !== docId))
  }

  const handleView = (docId: string) => {
    // Navigate to document details or open modal
    console.log('View document:', docId)
  }

  const handleDownload = (docId: string) => {
    // Download processed results
    console.log('Download results for:', docId)
  }

  return (
    <div className="space-y-6">
      {/* Upload Area */}
      <Card className="p-6">
        <div 
          {...getRootProps()} 
          className={`border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition-colors ${
            isDragActive 
              ? 'border-institutional-500 bg-institutional-50' 
              : 'border-professional-300 hover:border-institutional-400'
          }`}
        >
          <input {...getInputProps()} />
          <Upload className="mx-auto h-12 w-12 text-professional-400 mb-4" />
          <p className="text-lg font-medium text-professional-900 mb-2">
            {isDragActive ? 'Drop files here' : 'Upload Research Documents'}
          </p>
          <p className="text-professional-600 mb-1">
            Drag & drop files here, or click to select
          </p>
          <p className="text-sm text-professional-500">
            Supports PDF, DOCX, DOC (up to 50MB per file)
          </p>
        </div>
      </Card>

      {/* Filters */}
      <div className="flex flex-col sm:flex-row gap-4 items-start sm:items-center justify-between">
        <div className="flex flex-col sm:flex-row gap-4 flex-1">
          <div className="relative flex-1 max-w-md">
            <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 h-4 w-4 text-professional-400" />
            <input
              type="text"
              placeholder="Search documents..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="w-full pl-10 pr-4 py-2 border border-professional-300 rounded-lg focus:ring-2 focus:ring-institutional-500 focus:border-institutional-500"
            />
          </div>
          
          <div className="relative">
            <Filter className="absolute left-3 top-1/2 transform -translate-y-1/2 h-4 w-4 text-professional-400" />
            <select
              value={statusFilter}
              onChange={(e) => setStatusFilter(e.target.value)}
              className="pl-10 pr-8 py-2 border border-professional-300 rounded-lg focus:ring-2 focus:ring-institutional-500 focus:border-institutional-500 bg-white"
            >
              <option value="all">All Status</option>
              <option value="pending">Pending</option>
              <option value="processing">Processing</option>
              <option value="completed">Completed</option>
              <option value="error">Error</option>
            </select>
          </div>
        </div>
        
        <div className="text-sm text-professional-600">
          {filteredDocuments.length} document{filteredDocuments.length !== 1 ? 's' : ''}
        </div>
      </div>

      {/* Documents List */}
      <div className="space-y-4">
        {filteredDocuments.map((doc) => (
          <DocumentCard 
            key={doc.id} 
            document={doc}
            onView={handleView}
            onDownload={handleDownload}
            onDelete={handleDelete}
          />
        ))}
        
        {filteredDocuments.length === 0 && (
          <Card className="p-12 text-center">
            <FileText className="mx-auto h-12 w-12 text-professional-400 mb-4" />
            <p className="text-professional-600">
              {searchTerm || statusFilter !== 'all' 
                ? 'No documents match your filters' 
                : 'No documents uploaded yet'}
            </p>
            <p className="text-sm text-professional-500 mt-1">
              Upload your first research document to get started
            </p>
          </Card>
        )}
      </div>
    </div>
  )
}

function DocumentCard({ 
  document, 
  onView, 
  onDownload, 
  onDelete 
}: { 
  document: Document
  onView: (id: string) => void
  onDownload: (id: string) => void
  onDelete: (id: string) => void
}) {
  const getStatusBadge = (status: string) => {
    switch (status) {
      case 'completed':
        return <Badge variant="success" className="flex items-center gap-1"><CheckCircle className="h-3 w-3" /> Completed</Badge>
      case 'processing':
        return <Badge variant="warning" className="flex items-center gap-1"><Clock className="h-3 w-3" /> Processing</Badge>
      case 'error':
        return <Badge variant="destructive" className="flex items-center gap-1"><AlertCircle className="h-3 w-3" /> Error</Badge>
      case 'pending':
        return <Badge variant="secondary" className="flex items-center gap-1"><Clock className="h-3 w-3" /> Pending</Badge>
      default:
        return <Badge variant="secondary">{status}</Badge>
    }
  }

  return (
    <Card className="p-4 hover:shadow-md transition-shadow">
      <div className="flex items-start justify-between">
        <div className="flex-1 min-w-0">
          <div className="flex items-center gap-3 mb-2">
            <FileText className="h-5 w-5 text-institutional-600 flex-shrink-0" />
            <h4 className="text-sm font-medium text-institutional-900 truncate">
              {document.name}
            </h4>
          </div>
          
          <div className="flex items-center gap-4 text-sm text-professional-600 mb-3">
            <span>{document.type}</span>
            <span>{document.size}</span>
            <span>{document.uploadDate}</span>
          </div>
          
          {document.status === 'processing' && document.progress !== undefined && (
            <div className="mb-3">
              <div className="flex justify-between text-sm text-professional-600 mb-1">
                <span>Processing...</span>
                <span>{document.progress}%</span>
              </div>
              <div className="w-full bg-professional-200 rounded-full h-2">
                <div 
                  className="bg-institutional-600 h-2 rounded-full transition-all duration-300"
                  style={{ width: `${document.progress}%` }}
                />
              </div>
            </div>
          )}
          
          {document.extractedData && (
            <div className="space-y-2">
              <div className="flex items-center gap-4 text-sm">
                <span className="text-professional-600">Sentiment:</span>
                <Badge 
                  variant={
                    document.extractedData.sentiment === 'Bullish' || document.extractedData.sentiment === 'Positive'
                      ? 'success'
                      : document.extractedData.sentiment === 'Neutral'
                      ? 'warning'
                      : 'destructive'
                  }
                  className="text-xs"
                >
                  {document.extractedData.sentiment}
                </Badge>
              </div>
              
              <div className="flex items-center gap-4 text-sm">
                <span className="text-professional-600">Risk:</span>
                <Badge 
                  variant={
                    document.extractedData.riskLevel === 'Low'
                      ? 'success'
                      : document.extractedData.riskLevel === 'Medium'
                      ? 'warning'
                      : 'destructive'
                  }
                  className="text-xs"
                >
                  {document.extractedData.riskLevel}
                </Badge>
              </div>
              
              {document.extractedData.keyTopics && document.extractedData.keyTopics.length > 0 && (
                <div className="flex items-center gap-2 text-sm">
                  <span className="text-professional-600">Topics:</span>
                  <div className="flex gap-1 flex-wrap">
                    {document.extractedData.keyTopics.map((topic) => (
                      <Badge key={topic} variant="secondary" className="text-xs">
                        {topic}
                      </Badge>
                    ))}
                  </div>
                </div>
              )}
            </div>
          )}
        </div>
        
        <div className="flex flex-col items-end gap-2 ml-4">
          {getStatusBadge(document.status)}
          
          <div className="flex gap-1 mt-2">
            {document.status === 'completed' && (
              <>
                <Button
                  variant="ghost"
                  size="sm"
                  onClick={() => onView(document.id)}
                  className="h-8 w-8 p-0"
                  title="View Analysis"
                >
                  <Eye className="h-4 w-4" />
                </Button>
                
                <Button
                  variant="ghost"
                  size="sm"
                  onClick={() => onDownload(document.id)}
                  className="h-8 w-8 p-0"
                  title="Download Results"
                >
                  <Download className="h-4 w-4" />
                </Button>
              </>
            )}
            
            <Button
              variant="ghost"
              size="sm"
              onClick={() => onDelete(document.id)}
              className="h-8 w-8 p-0 text-red-600 hover:text-red-700"
              title="Delete Document"
            >
              <Trash2 className="h-4 w-4" />
            </Button>
          </div>
        </div>
      </div>
    </Card>
  )
}

function formatFileSize(bytes: number): string {
  if (bytes === 0) return '0 Bytes'
  const k = 1024
  const sizes = ['Bytes', 'KB', 'MB', 'GB']
  const i = Math.floor(Math.log(bytes) / Math.log(k))
  return parseFloat((bytes / Math.pow(k, i)).toFixed(1)) + ' ' + sizes[i]
}