"use client"

import { useState } from 'react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"
import { Progress } from "@/components/ui/progress"
import { BarChart3, TrendingUp, AlertTriangle, CheckCircle, BarChart, PieChart, Activity } from 'lucide-react'

interface AnalysisData {
  sentiment: {
    positive: number
    negative: number
    neutral: number
    keyPhrases: { text: string; sentiment: number; confidence: number }[]
  }
  risk: {
    level: 'low' | 'medium' | 'high'
    factors: { name: string; probability: number; impact: number }[]
    recommendations: string[]
  }
  competitive: {
    position: 'leading' | 'competitive' | 'lagging'
    strengths: string[]
    weaknesses: string[]
  }
}

export function AnalysisWorkbench() {
  const [analysisData] = useState<AnalysisData>({
    sentiment: {
      positive: 65,
      negative: 25,
      neutral: 10,
      keyPhrases: [
        { text: "strong growth momentum", sentiment: 0.8, confidence: 0.9 },
        { text: "regulatory challenges", sentiment: -0.6, confidence: 0.7 },
        { text: "market leadership", sentiment: 0.7, confidence: 0.8 },
      ],
    },
    risk: {
      level: 'medium',
      factors: [
        { name: "Regulatory Changes", probability: 0.7, impact: 0.8 },
        { name: "Competition Intensity", probability: 0.6, impact: 0.7 },
        { name: "Economic Conditions", probability: 0.5, impact: 0.6 },
      ],
      recommendations: [
        "Monitor regulatory developments closely",
        "Strengthen competitive positioning",
        "Diversify revenue streams",
      ],
    },
    competitive: {
      position: 'competitive',
      strengths: [
        "Market leadership in core segments",
        "Strong brand recognition",
        "Innovative product pipeline",
      ],
      weaknesses: [
        "Limited international presence",
        "High dependency on key markets",
        "Regulatory exposure",
      ],
    },
  })

  const getRiskColor = (level: string) => {
    switch (level) {
      case 'high':
        return 'text-alert-600 bg-alert-50 border-alert-200'
      case 'medium':
        return 'text-institutional-600 bg-institutional-50 border-institutional-200'
      default:
        return 'text-success-600 bg-success-50 border-success-200'
    }
  }

  return (
    <div className="space-y-6">
      {/* Sentiment Analysis */}
      <Card className="bg-white border-professional-200">
        <CardHeader>
          <CardTitle className="text-xl font-semibold text-institutional-900">
            Sentiment Analysis
          </CardTitle>
          <CardDescription>
            Overall sentiment across analyzed documents
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-6">
          <div className="grid grid-cols-3 gap-4">
            <div className="text-center">
              <div className="text-2xl font-bold text-success-600">
                {analysisData.sentiment.positive}%
              </div>
              <div className="text-sm text-success-600">Positive</div>
            </div>
            
            <div className="text-center">
              <div className="text-2xl font-bold text-alert-600">
                {analysisData.sentiment.negative}%
              </div>
              <div className="text-sm text-alert-600">Negative</div>
            </div>
            
            <div className="text-center">
              <div className="text-2xl font-bold text-professional-600">
                {analysisData.sentiment.neutral}%
              </div>
              <div className="text-sm text-professional-600">Neutral</div>
            </div>
          </div>
          
          <div className="space-y-3">
            <div className="flex items-center justify-between">
              <span className="text-professional-600">Positive Sentiment</span>
              <Progress value={analysisData.sentiment.positive} className="w-32" />
            </div>
            
            <div className="flex items-center justify-between">
              <span className="text-professional-600">Negative Sentiment</span>
              <Progress value={analysisData.sentiment.negative} className="w-32" />
            </div>
            
            <div className="flex items-center justify-between">
              <span className="text-professional-600">Neutral Sentiment</span>
              <Progress value={analysisData.sentiment.neutral} className="w-32" />
            </div>
          </div>
          
          <div className="space-y-2">
            <h4 className="text-lg font-medium text-institutional-900">
              Key Phrases
            </h4>
            <div className="space-y-2">
              {analysisData.sentiment.keyPhrases.map((phrase, index) => (
                <div
                  key={index}
                  className="flex items-center justify-between p-3 bg-professional-50 rounded-lg border border-professional-200"
                >
                  <div className="flex-1">
                    <p className="text-sm font-medium text-institutional-900">
                      {phrase.text}
                    </p>
                    <p className="text-xs text-professional-600">
                      Confidence: {(phrase.confidence * 100).toFixed(0)}%
                    </p>
                  </div>
                  <div className="flex items-center space-x-2">
                    <span className={`text-sm font-medium ${
                      phrase.sentiment > 0 ? 'text-success-600' : 'text-alert-600'
                    }`}>
                      {phrase.sentiment > 0 ? 'Positive' : 'Negative'}
                    </span>
                    <div className="flex items-center space-x-1">
                      <div className="w-2 h-2 rounded-full bg-institutional-600"></div>
                      <span className="text-xs text-professional-600">
                        {(phrase.confidence * 100).toFixed(0)}%
                      </span>
                    </div>
                  </div>
                </div>
              ))}
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Risk Assessment */}
      <Card className="bg-white border-professional-200">
        <CardHeader>
          <CardTitle className="text-xl font-semibold text-institutional-900">
            Risk Assessment
          </CardTitle>
          <CardDescription>
            Comprehensive risk analysis with recommendations
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-6">
          <div className={`p-4 rounded-lg border ${
            analysisData.risk.level === 'high' 
              ? 'bg-alert-50 border-alert-200 text-alert-900' 
              : analysisData.risk.level === 'medium'
              ? 'bg-institutional-50 border-institutional-200 text-institutional-900'
              : 'bg-success-50 border-success-200 text-success-900'
          }`}>
            <div className="flex items-center justify-between">
              <div>
                <h4 className="text-lg font-bold">
                  {analysisData.risk.level.toUpperCase()} Risk Level
                </h4>
                <p className="text-sm">
                  {analysisData.risk.level === 'high' 
                    ? 'Immediate attention required'
                    : analysisData.risk.level === 'medium'
                    ? 'Monitor closely'
                    : 'Continue normal operations'
                  }
                </p>
              </div>
              <div className="flex items-center space-x-2">
                <div className="flex items-center space-x-1">
                  {Array.from({ length: 3 }).map((_, i) => (
                    <div
                      key={i}
                      className={`w-2 h-2 rounded-full ${
                        i < (analysisData.risk.level === 'high' ? 3 : analysisData.risk.level === 'medium' ? 2 : 1)
                          ? 'bg-institutional-600'
                          : 'bg-professional-300'
                      }`}
                    />
                  ))}
                </div>
              </div>
            </div>
          </div>
          
          <div className="space-y-4">
            <h4 className="text-lg font-medium text-institutional-900">
              Risk Factors
            </h4>
            <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
              {analysisData.risk.factors.map((factor, index) => (
                <div
                  key={index}
                  className="p-4 bg-professional-50 rounded-lg border border-professional-200"
                >
                  <h5 className="text-sm font-medium text-institutional-900 mb-2">
                    {factor.name}
                  </h5>
                  <div className="space-y-2">
                    <div className="flex justify-between text-xs">
                      <span className="text-professional-600">Probability</span>
                      <span className="font-medium">
                        {(factor.probability * 100).toFixed(0)}%
                      </span>
                    </div>
                    <Progress value={factor.probability * 100} className="w-full" />
                    <div className="flex justify-between text-xs">
                      <span className="text-professional-600">Impact</span>
                      <span className="font-medium">
                        {(factor.impact * 100).toFixed(0)}%
                      </span>
                    </div>
                    <Progress value={factor.impact * 100} className="w-full" />
                  </div>
                </div>
              ))}
            </div>
          </div>
          
          <div className="space-y-3">
            <h4 className="text-lg font-medium text-institutional-900">
              Recommendations
            </h4>
            <div className="space-y-2">
              {analysisData.risk.recommendations.map((recommendation, index) => (
                <div
                  key={index}
                  className="flex items-start space-x-3 p-3 bg-institutional-50 rounded-lg border border-institutional-200"
                >
                  <CheckCircle className="h-5 w-5 text-institutional-600 mt-0.5" />
                  <p className="text-sm text-institutional-900">
                    {recommendation}
                  </p>
                </div>
              ))}
            </div>
          </div>
        </CardContent>
      </Card>

      {/* Competitive Analysis */}
      <Card className="bg-white border-professional-200">
        <CardHeader>
          <CardTitle className="text-xl font-semibold text-institutional-900">
            Competitive Analysis
          </CardTitle>
          <CardDescription>
            Market positioning and competitive landscape
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-6">
          <div className={`p-4 rounded-lg border ${
            analysisData.competitive.position === 'leading'
              ? 'bg-success-50 border-success-200 text-success-900'
              : analysisData.competitive.position === 'competitive'
              ? 'bg-institutional-50 border-institutional-200 text-institutional-900'
              : 'bg-alert-50 border-alert-200 text-alert-900'
          }`}>
            <div className="flex items-center justify-between">
              <div>
                <h4 className="text-lg font-bold">
                  {analysisData.competitive.position.toUpperCase()} Position
                </h4>
                <p className="text-sm">
                  {analysisData.competitive.position === 'leading'
                    ? 'Market leadership maintained'
                    : analysisData.competitive.position === 'competitive'
                    ? 'Strong competitive position'
                    : 'Areas for improvement identified'
                  }
                </p>
              </div>
              <div className="flex items-center space-x-2">
                <div className="flex items-center space-x-1">
                  {Array.from({ length: 3 }).map((_, i) => (
                    <div
                      key={i}
                      className={`w-2 h-2 rounded-full ${
                        i < (analysisData.competitive.position === 'leading' ? 3 : analysisData.competitive.position === 'competitive' ? 2 : 1)
                          ? 'bg-institutional-600'
                          : 'bg-professional-300'
                      }`}
                    />
                  ))}
                </div>
              </div>
            </div>
          </div>
          
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="space-y-4">
              <h4 className="text-lg font-medium text-institutional-900">
                Strengths
              </h4>
              <div className="space-y-2">
                {analysisData.competitive.strengths.map((strength, index) => (
                  <div
                    key={index}
                    className="flex items-start space-x-3 p-3 bg-success-50 rounded-lg border border-success-200"
                  >
                    <CheckCircle className="h-5 w-5 text-success-600 mt-0.5" />
                    <p className="text-sm text-success-900">
                      {strength}
                    </p>
                  </div>
                ))}
              </div>
            </div>
            
            <div className="space-y-4">
              <h4 className="text-lg font-medium text-institutional-900">
                Weaknesses
              </h4>
              <div className="space-y-2">
                {analysisData.competitive.weaknesses.map((weakness, index) => (
                  <div
                    key={index}
                    className="flex items-start space-x-3 p-3 bg-alert-50 rounded-lg border border-alert-200"
                  >
                    <AlertTriangle className="h-5 w-5 text-alert-600 mt-0.5" />
                    <p className="text-sm text-alert-900">
                      {weakness}
                    </p>
                  </div>
                ))}
              </div>
            </div>
          </div>
        </CardContent>
      </Card>
    </div>
  )
}