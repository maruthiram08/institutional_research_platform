"use client"

import { useState, useEffect } from 'react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Alert, AlertDescription, AlertTitle } from "@/components/ui/alert"
import { Progress } from "@/components/ui/progress"
import { TrendingUp, TrendingDown, AlertTriangle, CheckCircle } from 'lucide-react'

interface DashboardData {
  portfolio: {
    performance: number
    change: number
    totalValue: number
  }
  alerts: {
    severity: 'high' | 'medium' | 'low'
    title: string
    description: string
    company: string
  }[]
  sentiment: {
    positive: number
    negative: number
    neutral: number
  }
  documents: {
    total: number
    processed: number
    pending: number
  }
}

export function ExecutiveDashboard() {
  const [data, setData] = useState<DashboardData>({
    portfolio: {
      performance: 12.3,
      change: 2.1,
      totalValue: 1250000000, // $1.25B
    },
    alerts: [
      {
        severity: 'high',
        title: 'Regulatory Risk Detected',
        description: 'New SEC regulations may impact Tesla operations',
        company: 'Tesla Inc.',
      },
      {
        severity: 'medium',
        title: 'Competition Intensifying',
        description: 'Apple faces increased competition in services segment',
        company: 'Apple Inc.',
      },
    ],
    sentiment: {
      positive: 65,
      negative: 25,
      neutral: 10,
    },
    documents: {
      total: 156,
      processed: 142,
      pending: 14,
    },
  })

  const getAlertIcon = (severity: string) => {
    switch (severity) {
      case 'high':
        return <AlertTriangle className="h-4 w-4" />
      case 'medium':
        return <TrendingUp className="h-4 w-4" />
      default:
        return <CheckCircle className="h-4 w-4" />
    }
  }

  const getAlertColor = (severity: string) => {
    switch (severity) {
      case 'high':
        return 'destructive'
      case 'medium':
        return 'institutional'
      default:
        return 'default'
    }
  }

  return (
    <div className="space-y-6">
      {/* Portfolio Performance */}
      <Card className="bg-white border-professional-200">
        <CardHeader>
          <CardTitle className="text-xl font-semibold text-institutional-900">
            Portfolio Performance
          </CardTitle>
          <CardDescription>
            Real-time portfolio metrics and performance indicators
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="flex items-center justify-between">
            <div>
              <p className="text-3xl font-bold text-institutional-900">
                {data.portfolio.performance.toFixed(1)}%
              </p>
              <p className="text-sm text-professional-600">
                {data.portfolio.change > 0 ? '+' : ''}{data.portfolio.change.toFixed(1)}% change
              </p>
            </div>
            <div className="flex items-center space-x-2">
              {data.portfolio.change > 0 ? (
                <TrendingUp className="h-5 w-5 text-success-600" />
              ) : (
                <TrendingDown className="h-5 w-5 text-alert-600" />
              )}
              <span className={`text-sm font-medium ${
                data.portfolio.change > 0 ? 'text-success-600' : 'text-alert-600'
              }`}>
                {data.portfolio.change > 0 ? 'Positive' : 'Negative'}
              </span>
            </div>
          </div>
          
          <div className="space-y-2">
            <div className="flex justify-between text-sm">
              <span className="text-professional-600">Total Value</span>
              <span className="font-medium text-institutional-900">
                ${(data.portfolio.totalValue / 1000000000).toFixed(2)}B
              </span>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Critical Alerts */}
      <div className="space-y-4">
        <h3 className="text-lg font-semibold text-institutional-900">
          Critical Alerts
        </h3>
        {data.alerts.map((alert, index) => (
          <Alert key={index} variant={getAlertColor(alert.severity)}>
            <div className="flex items-center space-x-2">
              {getAlertIcon(alert.severity)}
              <div>
                <AlertTitle className="font-medium">
                  {alert.title}
                </AlertTitle>
                <AlertDescription>
                  {alert.description}
                </AlertDescription>
                <p className="text-xs text-professional-500 mt-1">
                  {alert.company}
                </p>
              </div>
            </div>
          </Alert>
        ))}
      </div>

      {/* Sentiment Analysis */}
      <Card className="bg-white border-professional-200">
        <CardHeader>
          <CardTitle className="text-xl font-semibold text-institutional-900">
            Market Sentiment
          </CardTitle>
          <CardDescription>
            Overall sentiment across analyzed documents
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="space-y-3">
            <div className="flex items-center justify-between">
              <span className="text-professional-600">Positive</span>
              <div className="flex items-center space-x-2">
                <Progress value={data.sentiment.positive} className="w-32" />
                <span className="text-sm font-medium text-success-600">
                  {data.sentiment.positive}%
                </span>
              </div>
            </div>
            
            <div className="flex items-center justify-between">
              <span className="text-professional-600">Negative</span>
              <div className="flex items-center space-x-2">
                <Progress value={data.sentiment.negative} className="w-32" />
                <span className="text-sm font-medium text-alert-600">
                  {data.sentiment.negative}%
                </span>
              </div>
            </div>
            
            <div className="flex items-center justify-between">
              <span className="text-professional-600">Neutral</span>
              <div className="flex items-center space-x-2">
                <Progress value={data.sentiment.neutral} className="w-32" />
                <span className="text-sm font-medium text-professional-600">
                  {data.sentiment.neutral}%
                </span>
              </div>
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Document Pipeline */}
      <Card className="bg-white border-professional-200">
        <CardHeader>
          <CardTitle className="text-xl font-semibold text-institutional-900">
            Document Pipeline
          </CardTitle>
          <CardDescription>
            Processing status of uploaded documents
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-4">
          <div className="grid grid-cols-3 gap-4">
            <div className="text-center">
              <p className="text-2xl font-bold text-institutional-900">
                {data.documents.total}
              </p>
              <p className="text-sm text-professional-600">Total</p>
            </div>
            
            <div className="text-center">
              <p className="text-2xl font-bold text-success-600">
                {data.documents.processed}
              </p>
              <p className="text-sm text-professional-600">Processed</p>
            </div>
            
            <div className="text-center">
              <p className="text-2xl font-bold text-professional-600">
                {data.documents.pending}
              </p>
              <p className="text-sm text-professional-600">Pending</p>
            </div>
          </div>
          
          <div className="space-y-2">
            <Progress 
              value={(data.documents.processed / data.documents.total) * 100} 
              className="w-full"
            />
            <div className="flex justify-between text-xs text-professional-600">
              <span>Processing</span>
              <span>{Math.round((data.documents.processed / data.documents.total) * 100)}%</span>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  )
}