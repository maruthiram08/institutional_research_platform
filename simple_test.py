#!/usr/bin/env python3
"""
Simple test for Advanced AI Analysis
"""

from src.advanced_ai_analyzer import AdvancedAIAnalyzer

def test_simple():
    """Simple test for advanced analysis"""
    
    print('🤖 TESTING ADVANCED AI ANALYSIS')
    print('=' * 60)
    
    # Create analyzer
    analyzer = AdvancedAIAnalyzer()
    
    # Simple test content
    content = '''
Max Healthcare Institute
ADD
Target Price INR 1,200
11% upside
HDFC Securities
CONFIDENCE: 0.82
'''
    
    # Test the analysis
    print('📊 Performing Advanced AI Analysis...')
    
    try:
        result = analyzer.perform_advanced_analysis(content, {
            "company": "Max Healthcare Institute Limited",
            "recommendation": "ADD",
            "target_price": 1200,
            "upside": 11.0,
            "institution": "HDFC Securities",
            "confidence": 0.82
        })
        
        print('✅ Analysis Complete!')
        print()
        print('📊 RESULTS:')
        print(f"   Sentiment: {result.sentiment_analysis['overall_sentiment']}")
        print(f"   Risk Level: {result.risk_assessment['risk_level']}")
        print(f"   Quality Grade: {result.quality_assessment['overall_quality_grade']}")
        print(f"   Confidence: {result.confidence_score:.2f}")
        
    except Exception as e:
        print(f'❌ Error: {e}')
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    test_simple()
"