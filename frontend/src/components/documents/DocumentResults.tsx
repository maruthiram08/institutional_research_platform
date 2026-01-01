"use client"

import { useState } from 'react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Button } from "@/components/ui/button"
import { Badge } from "@/components/ui/badge"
import { TrendingUp, FileText, CheckCircle, Clock, AlertTriangle, BarChart3 } from 'lucide-react'

interface DocumentResult {
  id: string
  name: string
  uploadedAt: Date
  status: 'completed' | 'processing' | 'error'
  confidence?: number
  sentiment: {
    positive: number
    negative: number
    neutral: number
  }
  keyFindings: string[]
  riskLevel: 'low' | 'medium' | 'high'
  recommendation: 'buy' | 'hold' | 'sell'
}

export function DocumentResults() {
  const [documents] = useState<DocumentResult[]>([
    {
      id: '1',
      name: 'Tesla_Q3_2023_Report.pdf',
      uploadedAt: new Date('2023-10-15'),
      status: 'completed',
      confidence: 0.95,
      sentiment: { positive: 70, negative: 20, neutral: 10 },
      keyFindings: [
        "Strong revenue growth of 42% YoY",
        "Regulatory challenges in European markets",
        "Innovative product pipeline expansion"
      ],
      riskLevel: 'medium',
      recommendation: 'hold'
    },
    {
      id: '2',
      name: 'Apple_Services_Analysis.docx',
      uploadedAt: new Date('2023-10-14'),
      status: 'completed',
      confidence: 0.87,
      sentiment: { positive: 65, negative: 25, neutral: 10 },
      keyFindings: [
        "Services revenue growth of 12% YoY",
        "Increased competition in App Store",
        "Strong brand loyalty maintained"
      ],
      riskLevel: 'low',
      recommendation: 'buy'
    },
    {
      id: '3',
      name: 'Microsoft_Azure_Report.pdf',
      uploadedAt: new Date('2023-10-13'),
      status: 'processing',
      sentiment: { positive: 0, negative: 0, neutral: 0 },
      keyFindings: [],
      riskLevel: 'medium',
      recommendation: 'hold'
    },
  ])

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'completed':
        return <CheckCircle className="h-4 w-4 text-success-600" />
      case 'processing':
        return <Clock className="h-4 w-4 text-institutional-600" />
      case 'error':
        return <AlertTriangle className="h-4 w-4 text-alert-600" />
      default:
        return <FileText className="h-4 w-4 text-professional-600" />
    }
  }

  const getRiskColor = (level: string) => {
    switch (level) {
      case 'high':
        return 'text-alert-600'
      case 'medium':
        return 'text-institutional-600'
      default:
        return 'text-success-600'
    }
  }

  const getRecommendationColor = (rec: string) => {
    switch (rec) {
      case 'buy':
        return 'bg-success-100 text-success-800'
      case 'sell':
        return 'bg-alert-100 text-alert-800'
      default:
        return 'bg-professional-100 text-professional-800'
    }
  }

  return (
    <div className="space-y-6">
      {/* Document Results Header */}
      <div className="flex items-center justify-between">
        <div>
          <h2 className="text-2xl font-bold text-institutional-900">
            Document Results
          </h2>
          <p className="text-professional-600">
            AI-powered analysis results from your documents
          </p>
        </div>
        
        <div className="flex items-center space-x-2">
          <span className="text-sm text-professional-600">
            {documents.length} documents analyzed
          </span>
        </div>
      </div>

      {/* Document Results List */}
      <div className="space-y-4">
        {documents.map((doc) => (
          <Card key={doc.id} className="bg-white border-professional-200">
            <CardHeader className="flex flex-row items-center justify-between space-y-0 pb-2">
              <div className="flex items-center space-x-3">
                {getStatusIcon(doc.status)}
                <div>
                  <CardTitle className="text-lg font-semibold text-institutional-900">
                    {doc.name}
                  </CardTitle>
                  <CardDescription>
                    Uploaded {doc.uploadedAt.toLocaleDateString()}
                  </CardDescription>
                </div>
              </div>
              
              <div className="flex items-center space-x-2">
                {doc.confidence && (
                  <Badge variant="outline" className="bg-institutional-100 text-institutional-800">
                    {(doc.confidence * 100).toFixed(0)}% confidence
                  </Badge>
                )}
                
                <Badge className={getRecommendationColor(doc.recommendation)}>
                  {doc.recommendation.toUpperCase()}
                </Badge>
              </div>
            </CardHeader>
            
            <CardContent className="space-y-4">
              {/* Sentiment Analysis */}
              <div className="space-y-3">
                <h4 className="text-lg font-medium text-institutional-900">
                  Sentiment Analysis
                </h4>
                <div className="grid grid-cols-3 gap-4">
                  <div className="text-center">
                    <div className="text-2xl font-bold text-success-600">
                      {doc.sentiment.positive}%
                    </div>
                    <div className="text-sm text-success-600">Positive</div>
                  </div>
                  
                  <div className="text-center">
                    <div className="text-2xl font-bold text-alert-600">
                      {doc.sentiment.negative}%
                    </div>
                    <div className="text-sm text-alert-600">Negative</div>
                  </div>
                  
                  <div className="text-center">
                    <div className="text-2xl font-bold text-professional-600">
                      {doc.sentiment.neutral}%
                    </div>
                    <div className="text-sm text-professional-600">Neutral</div>
                  </div>
                </div>
              </div>

              {/* Key Findings */}
              <div className="space-y-3">
                <h4 className="text-lg font-medium text-institutional-900">
                  Key Findings
                </h4>
                <div className="space-y-2">
                  {doc.keyFindings.map((finding, index) => (
                    <div
                      key={index}
                      className="flex items-start space-x-3 p-3 bg-professional-50 rounded-lg border border-professional-200"
                    >
                      <TrendingUp className="h-4 w-4 text-institutional-600 mt-1" />
                      <p className="text-sm text-institutional-900">
                        {finding}
                      </p>
                    </div>
                  ))}
                </div>
              </div>

              {/* Risk Level */}
              <div className="flex items-center justify-between">
                <div className="flex items-center space-x-2">
                  <span className="text-sm text-professional-600">Risk Level:</span>
                  <span className={`text-sm font-medium ${getRiskColor(doc.riskLevel)}`}>
                    {doc.riskLevel.toUpperCase()}
                  </span>
                </div>
                
                <Button
                  variant="outline"
                  size="sm"
                  onClick={() => {
                    // Handle view detailed analysis
                    console.log('View detailed analysis for document:', doc.id)
                  }}
                  className="border-institutional-200 text-institutional-700 hover:bg-institutional-50"
                >
                  <BarChart3 className="h-4 w-4 mr-2" />
                  View Analysis
                </Button>
              </div>
            </CardContent>
          </Card>
        ))}
      </div>

      {/* Action Buttons */}
      <div className="flex justify-end space-x-4">
        <Button
          variant="outline"
          onClick={() => {
            // Handle export all results
            console.log('Export all results')
          }}
          className="border-institutional-200 text-institutional-700 hover:bg-institutional-50"
        >
          <TrendingUp className="h-4 w-4 mr-2" />
          Export All
        </Button>
        
        <Button
          onClick={() => {
            // Handle share results
            console.log('Share results')
          }}
          className="bg-institutional-600 text-white hover:bg-institutional-700"
        >
          <BarChart3 className="h-4 w-4 mr-2" />
          Share Results
        </Button>
      </div>
    </div>
  )
}