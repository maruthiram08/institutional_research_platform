import { useState, useCallback, useEffect } from 'react'
import { apiClient, ApiResponse } from '@/lib/api'

interface UseApiOptions {
  immediate?: boolean
  onSuccess?: (data: any) => void
  onError?: (error: string) => void
}

interface UseApiReturn<T> {
  data: T | null
  loading: boolean
  error: string | null
  execute: (...args: any[]) => Promise<void>
  reset: () => void
}

export function useApi<T = any>(
  apiFunction: (...args: any[]) => Promise<ApiResponse<T>>,
  options: UseApiOptions = {}
): UseApiReturn<T> {
  const [data, setData] = useState<T | null>(null)
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState<string | null>(null)

  const { immediate = false, onSuccess, onError } = options

  const execute = useCallback(async (...args: any[]) => {
    setLoading(true)
    setError(null)
    
    try {
      const response = await apiFunction(...args)
      
      if (response.success && response.data) {
        setData(response.data)
        onSuccess?.(response.data)
      } else {
        const errorMessage = response.error || 'An error occurred'
        setError(errorMessage)
        onError?.(errorMessage)
      }
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'An unexpected error occurred'
      setError(errorMessage)
      onError?.(errorMessage)
    } finally {
      setLoading(false)
    }
  }, [apiFunction, onSuccess, onError])

  const reset = useCallback(() => {
    setData(null)
    setLoading(false)
    setError(null)
  }, [])

  useEffect(() => {
    if (immediate) {
      execute()
    }
  }, [immediate, execute])

  return { data, loading, error, execute, reset }
}

// Specific hooks for common API operations
export function useDocuments() {
  return useApi(apiClient.getDocuments, { immediate: true })
}

export function useDocument(documentId: string) {
  return useApi(() => apiClient.getDocument(documentId), { 
    immediate: !!documentId 
  })
}

export function useAnalysis(documentId: string) {
  return useApi(() => apiClient.getAnalysis(documentId), { 
    immediate: !!documentId 
  })
}

export function useDashboardMetrics() {
  return useApi(apiClient.getDashboardMetrics, { immediate: true })
}

export function useSentimentAnalysis() {
  return useApi(apiClient.getSentimentAnalysis, { immediate: true })
}

export function useRiskAssessment() {
  return useApi(apiClient.getRiskAssessment, { immediate: true })
}