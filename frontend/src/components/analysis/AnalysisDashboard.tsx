'use client'

import { Card } from '@/components/ui/card'
import { Badge } from '@/components/ui/badge'
import { TrendingUp, TrendingDown, AlertTriangle, Target, BarChart3, PieChart } from 'lucide-react'

interface AnalysisMetric {
  id: string
  title: string
  value: string | number
  change?: string | number
  changeType?: 'positive' | 'negative' | 'neutral'
  icon: React.ReactNode
  description?: string
}

const analysisMetrics: AnalysisMetric[] = [
  {
    id: 'sentiment',
    title: 'Overall Sentiment',
    value: 'Bullish',
    change: '+0.8',
    changeType: 'positive',
    icon: <TrendingUp className="h-5 w-5" />,
    description: 'Based on 247 processed documents'
  },
  {
    id: 'confidence',
    title: 'Analysis Confidence',
    value: '87%',
    change: '+3.2%',
    changeType: 'positive',
    icon: <Target className="h-5 w-5" />,
    description: 'Model accuracy on latest data'
  },
  {
    id: 'risk',
    title: 'Risk Level',
    value: 'Moderate',
    change: '-0.5',
    changeType: 'positive',
    icon: <AlertTriangle className="h-5 w-5" />,
    description: 'Portfolio risk assessment'
  },
  {
    id: 'coverage',
    title: 'Sector Coverage',
    value: '12/15',
    change: '+2',
    changeType: 'positive',
    icon: <PieChart className="h-5 w-5" />,
    description: 'Sectors analyzed this quarter'
  }
]

export function AnalysisDashboard() {
  return (
    <div className="space-y-6">
      {/* Key Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6">
        {analysisMetrics.map((metric) => (
          <MetricCard key={metric.id} metric={metric} />
        ))}
      </div>

      {/* Analysis Sections */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        <SentimentAnalysis />
        <RiskAssessment />
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <SectorAnalysis />
        <TrendAnalysis />
        <KeyInsights />
      </div>
    </div>
  )
}

function MetricCard({ metric }: { metric: AnalysisMetric }) {
  return (
    <Card className="p-6 hover:shadow-lg transition-shadow">
      <div className="flex items-start justify-between">
        <div className="space-y-2">
          <div className="flex items-center gap-2 text-sm text-professional-600">
            {metric.icon}
            <span>{metric.title}</span>
          </div>
          <div className="text-2xl font-bold text-institutional-900">
            {metric.value}
          </div>
          {metric.change && (
            <div className="flex items-center gap-1">
              {metric.changeType === 'positive' ? (
                <TrendingUp className="h-4 w-4 text-green-600" />
              ) : metric.changeType === 'negative' ? (
                <TrendingDown className="h-4 w-4 text-red-600" />
              ) : (
                <BarChart3 className="h-4 w-4 text-gray-600" />
              )}
              <span className={`text-sm ${
                metric.changeType === 'positive' ? 'text-green-600' :
                metric.changeType === 'negative' ? 'text-red-600' :
                'text-gray-600'
              }`}>
                {metric.change}
              </span>
            </div>
          )}
          {metric.description && (
            <p className="text-xs text-professional-500">
              {metric.description}
            </p>
          )}
        </div>
      </div>
    </Card>
  )
}

function SentimentAnalysis() {
  const sentimentData = [
    { sector: 'Technology', sentiment: 0.8, confidence: 92 },
    { sector: 'Healthcare', sentiment: 0.6, confidence: 88 },
    { sector: 'Finance', sentiment: 0.4, confidence: 85 },
    { sector: 'Energy', sentiment: 0.7, confidence: 90 },
    { sector: 'Consumer', sentiment: 0.5, confidence: 87 }
  ]

  return (
    <Card className="p-6">
      <h3 className="text-lg font-semibold text-institutional-900 mb-4">
        Sentiment Analysis by Sector
      </h3>
      <div className="space-y-4">
        {sentimentData.map((item) => (
          <div key={item.sector} className="space-y-2">
            <div className="flex justify-between items-center">
              <span className="text-sm font-medium text-professional-700">
                {item.sector}
              </span>
              <div className="flex items-center gap-2">
                <Badge 
                  variant={item.sentiment > 0.6 ? 'success' : item.sentiment > 0.4 ? 'warning' : 'destructive'}
                  className="text-xs"
                >
                  {item.sentiment > 0.6 ? 'Bullish' : item.sentiment > 0.4 ? 'Neutral' : 'Bearish'}
                </Badge>
                <span className="text-xs text-professional-500">
                  {item.confidence}% confidence
                </span>
              </div>
            </div>
            <div className="w-full bg-professional-200 rounded-full h-2">
              <div 
                className={`h-2 rounded-full ${
                  item.sentiment > 0.6 ? 'bg-green-600' : 
                  item.sentiment > 0.4 ? 'bg-yellow-600' : 'bg-red-600'
                }`}
                style={{ width: `${item.sentiment * 100}%` }}
              />
            </div>
          </div>
        ))}
      </div>
    </Card>
  )
}

function RiskAssessment() {
  const riskFactors = [
    { factor: 'Market Volatility', level: 'High', probability: 75 },
    { factor: 'Regulatory Changes', level: 'Medium', probability: 45 },
    { factor: 'Interest Rates', level: 'High', probability: 80 },
    { factor: 'Geopolitical', level: 'Medium', probability: 35 }
  ]

  return (
    <Card className="p-6">
      <h3 className="text-lg font-semibold text-institutional-900 mb-4">
        Risk Assessment
      </h3>
      <div className="space-y-4">
        {riskFactors.map((risk) => (
          <div key={risk.factor} className="flex items-center justify-between p-3 bg-professional-50 rounded-lg">
            <div>
              <div className="font-medium text-professional-900">
                {risk.factor}
              </div>
              <div className="text-sm text-professional-600">
                Probability: {risk.probability}%
              </div>
            </div>
            <Badge 
              variant={risk.level === 'High' ? 'destructive' : risk.level === 'Medium' ? 'warning' : 'success'}
            >
              {risk.level}
            </Badge>
          </div>
        ))}
      </div>
    </Card>
  )
}

function SectorAnalysis() {
  const sectors = [
    { name: 'Technology', allocation: 35, performance: '+12.5%', trend: 'up' },
    { name: 'Healthcare', allocation: 25, performance: '+8.3%', trend: 'up' },
    { name: 'Finance', allocation: 20, performance: '-2.1%', trend: 'down' },
    { name: 'Energy', allocation: 12, performance: '+15.7%', trend: 'up' },
    { name: 'Consumer', allocation: 8, performance: '+3.2%', trend: 'up' }
  ]

  return (
    <Card className="p-6">
      <h3 className="text-lg font-semibold text-institutional-900 mb-4">
        Sector Allocation
      </h3>
      <div className="space-y-3">
        {sectors.map((sector) => (
          <div key={sector.name} className="flex items-center justify-between">
            <div className="flex-1">
              <div className="flex justify-between items-center mb-1">
                <span className="text-sm font-medium text-professional-700">
                  {sector.name}
                </span>
                <span className={`text-sm font-medium ${
                  sector.performance.startsWith('+') ? 'text-green-600' : 'text-red-600'
                }`}>
                  {sector.performance}
                </span>
              </div>
              <div className="w-full bg-professional-200 rounded-full h-2">
                <div 
                  className="bg-institutional-600 h-2 rounded-full"
                  style={{ width: `${sector.allocation}%` }}
                />
              </div>
              <div className="text-xs text-professional-500 mt-1">
                {sector.allocation}% allocation
              </div>
            </div>
          </div>
        ))}
      </div>
    </Card>
  )
}

function TrendAnalysis() {
  return (
    <Card className="p-6">
      <h3 className="text-lg font-semibold text-institutional-900 mb-4">
        Trend Analysis
      </h3>
      <div className="space-y-4">
        <div className="p-4 bg-green-50 rounded-lg border border-green-200">
          <div className="flex items-center gap-2 mb-2">
            <TrendingUp className="h-5 w-5 text-green-600" />
            <span className="font-medium text-green-900">Positive Trend</span>
          </div>
          <p className="text-sm text-green-800">
            ESG-focused investments showing strong momentum across multiple sectors.
          </p>
        </div>
        
        <div className="p-4 bg-yellow-50 rounded-lg border border-yellow-200">
          <div className="flex items-center gap-2 mb-2">
            <AlertTriangle className="h-5 w-5 text-yellow-600" />
            <span className="font-medium text-yellow-900">Watch List</span>
          </div>
          <p className="text-sm text-yellow-800">
            Traditional energy sector showing mixed signals. Monitor closely.
          </p>
        </div>
      </div>
    </Card>
  )
}

function KeyInsights() {
  return (
    <Card className="p-6">
      <h3 className="text-lg font-semibold text-institutional-900 mb-4">
        Key Insights
      </h3>
      <div className="space-y-3">
        <div className="p-3 bg-professional-50 rounded-lg">
          <div className="font-medium text-professional-900 mb-1">
            Market Sentiment
          </div>
          <p className="text-sm text-professional-700">
            68% of analyzed documents show bullish sentiment toward tech sector.
          </p>
        </div>
        
        <div className="p-3 bg-professional-50 rounded-lg">
          <div className="font-medium text-professional-900 mb-1">
            Risk Factors
          </div>
          <p className="text-sm text-professional-700">
            Regulatory changes identified as primary concern in 34% of reports.
          </p>
        </div>
        
        <div className="p-3 bg-professional-50 rounded-lg">
          <div className="font-medium text-professional-900 mb-1">
            Opportunities
          </div>
          <p className="text-sm text-professional-700">
            Renewable energy sector showing consistent growth potential.
          </p>
        </div>
      </div>
    </Card>
  )
}