"use client"

import { useState, useCallback } from 'react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Progress } from "@/components/ui/progress"
import { Upload, FileText, X, CheckCircle, Clock, AlertTriangle } from 'lucide-react'

interface UploadingFile {
  id: string
  name: string
  size: number
  progress: number
  status: 'uploading' | 'processing' | 'completed' | 'error'
  uploadedAt: Date
}

interface RecentDocument {
  id: string
  name: string
  status: 'completed' | 'processing' | 'error'
  uploadedAt: Date
  confidence?: number
}

export function DocumentHub() {
  const [uploadingFiles, setUploadingFiles] = useState<UploadingFile[]>([])
  const [recentDocuments, setRecentDocuments] = useState<RecentDocument[]>([
    {
      id: '1',
      name: 'Tesla_Q3_2023_Report.pdf',
      status: 'completed',
      uploadedAt: new Date('2023-10-15'),
      confidence: 0.95,
    },
    {
      id: '2',
      name: 'Apple_Services_Analysis.docx',
      status: 'completed',
      uploadedAt: new Date('2023-10-14'),
      confidence: 0.87,
    },
    {
      id: '3',
      name: 'Microsoft_Azure_Report.pdf',
      status: 'processing',
      uploadedAt: new Date('2023-10-13'),
    },
  ])
  const [isDragging, setIsDragging] = useState(false)

  const handleFileDrop = useCallback((e: React.DragEvent<HTMLDivElement>) => {
    e.preventDefault()
    setIsDragging(false)
    
    const files = Array.from(e.dataTransfer.files)
    files.forEach(file => {
      if (file.type === 'application/pdf' || 
          file.type === 'application/vnd.openxmlformats-officedocument.wordprocessingml.document' ||
          file.type === 'application/msword') {
        addFile(file)
      }
    })
  }, [])

  const handleDragOver = useCallback((e: React.DragEvent<HTMLDivElement>) => {
    e.preventDefault()
    setIsDragging(true)
  }, [])

  const handleDragLeave = useCallback(() => {
    setIsDragging(false)
  }, [])

  const addFile = (file: File) => {
    const newFile: UploadingFile = {
      id: Math.random().toString(36).substr(2, 9),
      name: file.name,
      size: file.size,
      progress: 0,
      status: 'uploading',
      uploadedAt: new Date(),
    }

    setUploadingFiles(prev => [...prev, newFile])

    // Simulate upload and processing
    simulateUploadProcess(newFile)
  }

  const simulateUploadProcess = (file: UploadingFile) => {
    // Simulate upload progress
    const uploadInterval = setInterval(() => {
      setUploadingFiles(prev => 
        prev.map(f => 
          f.id === file.id 
            ? { ...f, progress: Math.min(f.progress + 10, 100) }
            : f
        )
      )
    }, 200)

    // Complete upload after 2 seconds
    setTimeout(() => {
      clearInterval(uploadInterval)
      
      // Move to processing
      setUploadingFiles(prev => 
        prev.map(f => 
          f.id === file.id 
            ? { ...f, status: 'processing', progress: 0 }
            : f
        )
      )

      // Complete processing after 3 seconds
      setTimeout(() => {
        setUploadingFiles(prev => 
          prev.map(f => 
            f.id === file.id 
              ? { ...f, status: 'completed', progress: 100 }
              : f
          )
        )
        
        // Add to recent documents
        const newDocument: RecentDocument = {
          id: file.id,
          name: file.name,
          status: 'completed',
          uploadedAt: new Date(),
          confidence: 0.9, // Simulated confidence score
        }
        
        setRecentDocuments(prev => [newDocument, ...prev])
      }, 3000)
    }, 2000)
  }

  const removeFile = (id: string) => {
    setUploadingFiles(prev => prev.filter(f => f.id !== id))
  }

  return (
    <Card className="bg-white border-professional-200">
      <CardHeader>
        <CardTitle className="text-xl font-semibold text-institutional-900">
          Document Upload
        </CardTitle>
        <CardDescription>
          Upload research documents for AI-powered analysis
        </CardDescription>
      </CardHeader>
      
      <CardContent className="space-y-6">
        {/* Drop Zone */}
        <div
          className={`
            border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition-colors
            ${isDragging ? 'border-institutional-400 bg-institutional-50' : 'border-professional-300 hover:border-institutional-400'}
          `}
          onDrop={handleFileDrop}
          onDragOver={handleDragOver}
          onDragLeave={handleDragLeave}
        >
          <div className="flex flex-col items-center space-y-4">
            <Upload className="h-12 w-12 text-institutional-600" />
            <div>
              <p className="text-lg font-medium text-institutional-900">
                {isDragging ? 'Drop files here' : 'Drag files here'}
              </p>
              <p className="text-sm text-professional-600 mt-1">
                or click to browse files
              </p>
            </div>
            <p className="text-xs text-professional-500">
              Supported formats: PDF, DOCX, DOC (max 50MB)
            </p>
          </div>
        </div>

        {/* Uploading Files */}
        {uploadingFiles.length > 0 && (
          <div className="space-y-4">
            <h4 className="text-lg font-medium text-institutional-900">
              Uploading Documents
            </h4>
            
            <div className="space-y-3 max-h-64 overflow-y-auto">
              {uploadingFiles.map((file) => (
                <div
                  key={file.id}
                  className="flex items-center justify-between p-3 bg-professional-50 rounded-lg border border-professional-200"
                >
                  <div className="flex items-center space-x-3">
                    <FileText className="h-5 w-5 text-institutional-600" />
                    <div className="flex-1 min-w-0">
                      <p className="text-sm font-medium text-institutional-900 truncate">
                        {file.name}
                      </p>
                      <p className="text-xs text-professional-600">
                        {(file.size / 1024 / 1024).toFixed(2)} MB
                      </p>
                    </div>
                  </div>
                  
                  <div className="flex items-center space-x-3">
                    {file.status === 'completed' ? (
                      <CheckCircle className="h-5 w-5 text-success-600" />
                    ) : file.status === 'error' ? (
                      <AlertTriangle className="h-5 w-5 text-alert-600" />
                    ) : (
                      <div className="flex items-center space-x-2">
                        <Progress value={file.progress} className="w-20" />
                        <span className="text-xs text-professional-600">
                          {file.progress}%
                        </span>
                      </div>
                    )}
                    
                    {file.status !== 'completed' && (
                      <Button
                        variant="ghost"
                        size="sm"
                        onClick={() => removeFile(file.id)}
                        className="h-8 w-8 p-0"
                      >
                        <X className="h-4 w-4" />
                      </Button>
                    )}
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Recent Uploads */}
        {recentDocuments.length > 0 && (
          <div className="space-y-4">
            <h4 className="text-lg font-medium text-institutional-900">
              Recent Uploads
            </h4>
            
            <div className="space-y-2">
              {recentDocuments.map((doc) => (
                <div
                  key={doc.id}
                  className="flex items-center justify-between p-3 bg-success-50 rounded-lg border border-success-200"
                >
                  <div className="flex items-center space-x-3">
                    <FileText className="h-5 w-5 text-success-600" />
                    <div className="flex-1">
                      <p className="text-sm font-medium text-success-900">
                        {doc.name}
                      </p>
                      <p className="text-xs text-success-700">
                        {doc.status === 'completed' ? 'Processing complete' : 'Processing'}
                      </p>
                    </div>
                  </div>
                  
                  <div className="flex items-center space-x-2">
                    {doc.confidence && (
                      <div className="flex items-center space-x-1">
                        <div className="w-2 h-2 rounded-full bg-success-600"></div>
                        <span className="text-xs text-success-700">
                          {(doc.confidence * 100).toFixed(0)}%
                        </span>
                      </div>
                    )}
                    
                    <Button
                      variant="ghost"
                      size="sm"
                      onClick={() => {
                        // Handle view document
                        console.log('View document:', doc.id)
                      }}
                      className="h-8"
                    >
                      View
                    </Button>
                  </div>
                </div>
              ))}
            </div>
          </div>
        )}
      </CardContent>
    </Card>
  )
}