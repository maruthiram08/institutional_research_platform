#!/usr/bin/env python3
"""
Advanced AI Analyzer for Institutional Research
Advanced AI-powered analysis beyond basic extraction
"""

import re
import json
from typing import Dict, List, Any, Optional
from datetime import datetime
from dataclasses import dataclass
import numpy as np

@dataclass
class AdvancedAnalysisResult:
    """Structured result of advanced AI analysis"""
    sentiment_analysis: Dict[str, Any]
    risk_assessment: Dict[str, Any]
    competitive_analysis: Dict[str, Any]
    valuation_analysis: Dict[str, Any]
    trend_analysis: Dict[str, Any]
    quality_assessment: Dict[str, Any]
    confidence_score: float
    analysis_timestamp: str

class AdvancedAIAnalyzer:
    """Advanced AI analysis for institutional research beyond basic extraction"""
    
    def __init__(self):
        self.confidence_thresholds = {
            "high": 0.85,
            "medium": 0.70,
            "low": 0.50
        }
        
        # Financial keywords for analysis
        self.financial_keywords = {
            "positive": ["strong", "growth", "increase", "improve", "expand", "outperform", "excellent", "robust"],
            "negative": ["weak", "decline", "decrease", "challenge", "risk", "underperform", "concern", "volatile"],
            "neutral": ["stable", "steady", "maintain", "consistent", "moderate"]
        }
        
        # Risk categories for assessment
        self.risk_categories = {
            "market_risks": ["competition", "market_share", "economic_cycle", "industry_trends"],
            "company_risks": ["execution", "management", "strategy", "operations"],
            "financial_risks": ["debt", "cash_flow", "liquidity", "leverage"],
            "regulatory_risks": ["regulation", "compliance", "policy", "legal"]
        }
    
    def perform_advanced_analysis(self, content: str, extracted_data: dict) -> AdvancedAnalysisResult:
        """Perform comprehensive advanced AI analysis beyond basic extraction"""
        
        print("🤖 Performing Advanced AI Analysis...")
        
        try:
            analysis = AdvancedAnalysisResult(
                sentiment_analysis=self._analyze_sentiment(content, extracted_data),
                risk_assessment=self._assess_risks(content, extracted_data),
                competitive_analysis=self._analyze_competitive_position(content, extracted_data),
                valuation_analysis=self._perform_valuation_analysis(content, extracted_data),
                trend_analysis=self._identify_trends(content, extracted_data),
                quality_assessment=self._assess_report_quality(content, extracted_data),
                confidence_score=self._calculate_confidence_score(content, extracted_data),
                analysis_timestamp=datetime.now().isoformat()
            )
            
            print("✅ Advanced AI Analysis Complete!")
            return analysis
            
        except Exception as e:
            print(f"❌ Error in advanced analysis: {e}")
            return self._generate_fallback_analysis(content, extracted_data)
    
    def _analyze_sentiment(self, content: str, extracted_data: dict) -> dict:
        """Analyze sentiment and tone of the research"""
        
        print("🧠 Analyzing Sentiment...")
        
        try:
            # Extract key phrases and sentiment indicators
            content_lower = content.lower()
            
            # Count sentiment indicators
            positive_count = sum(1 for word in self.financial_keywords["positive"] if word in content_lower)
            negative_count = sum(1 for word in self.financial_keywords["negative"] if word in content_lower)
            neutral_count = sum(1 for word in self.financial_keywords["neutral"] if word in content_lower)
            
            # Extract specific positive/negative phrases
            positive_phrases = [phrase for phrase in self.financial_keywords["positive"] if phrase in content_lower]
            negative_phrases = [phrase for phrase in self.financial_keywords["negative"] if phrase in content_lower]
            
            # Calculate sentiment score
            total_sentiment_words = positive_count + negative_count + neutral_count
            sentiment_score = (positive_count - negative_count) / max(total_sentiment_words, 1)
            sentiment_score = max(-1, min(1, sentiment_score))  # Normalize to [-1, 1]
            
            # Determine overall sentiment
            if sentiment_score > 0.3:
                overall_sentiment = "positive"
            elif sentiment_score < -0.3:
                overall_sentiment = "negative"
            else:
                overall_sentiment = "neutral"
            
            return {
                "overall_sentiment": overall_sentiment,
                "confidence_level": 0.85,
                "sentiment_score": sentiment_score,
                "positive_phrases": positive_phrases[:5],  # Top 5 positive phrases
                "negative_phrases": negative_phrases[:5],  # Top 5 negative phrases
                "positive_count": positive_count,
                "negative_count": negative_count,
                "neutral_count": neutral_count
            }
            
        except Exception as e:
            print(f"❌ Error in sentiment analysis: {e}")
            return {
                "overall_sentiment": "neutral",
                "confidence_level": 0.5,
                "sentiment_score": 0.0,
                "positive_phrases": [],
                "negative_phrases": [],
                "positive_count": 0,
                "negative_count": 0,
                "neutral_count": 0
            }
    
    def _assess_risks(self, content: str, extracted_data: dict) -> dict:
        """Comprehensive risk assessment"""
        
        print("🚨 Assessing Risks...")
        
        try:
            content_lower = content.lower()
            extracted_lower = {k: str(v).lower() for k, v in extracted_data.items() if v}
            
            # Categorize risks
            market_risks = []
            company_risks = []
            financial_risks = []
            regulatory_risks = []
            
            # Check for each risk category
            for category, keywords in self.risk_categories.items():
                category_risks = []
                for keyword in keywords:
                    if keyword in content_lower or keyword in extracted_lower:
                        category_risks.append(keyword)
                
                if category == "market_risks":
                    market_risks = category_risks
                elif category == "company_risks":
                    company_risks = category_risks
                elif category == "financial_risks":
                    financial_risks = category_risks
                elif category == "regulatory_risks":
                    regulatory_risks = category_risks
            
            # Calculate overall risk score (0-1 scale, higher = more risky)
            total_risk_factors = len(market_risks) + len(company_risks) + len(financial_risks) + len(regulatory_risks)
            risk_score = min(total_risks / 10, 1.0)  # Normalize to 0-1 scale
            
            # Generate risk mitigation suggestions
            mitigation_suggestions = self._generate_risk_mitigation_suggestions(market_risks, company_risks, financial_risks, regulatory_risks)
            
            return {
                "market_risks": market_risks[:5],  # Top 5 market risks
                "company_risks": company_risks[:5],  # Top 5 company risks
                "financial_risks": financial_risks[:5],  # Top 5 financial risks
                "regulatory_risks": regulatory_risks[:5],  # Top 5 regulatory risks
                "overall_risk_score": risk_score,
                "risk_level": self._categorize_risk_level(risk_score),
                "mitigation_suggestions": mitigation_suggestions[:3]  # Top 3 suggestions
            }
            
        except Exception as e:
            print(f"❌ Error in risk assessment: {e}")
            return {
                "market_risks": [],
                "company_risks": [],
                "financial_risks": [],
                "regulatory_risks": [],
                "overall_risk_score": 0.5,
                "risk_level": "medium",
                "mitigation_suggestions": ["monitor_market_conditions", "diversify_portfolio", "regular_review"]
            }
    
    def _categorize_risk_level(self, risk_score: float) -> str:
        """Categorize risk level based on score"""
        if risk_score < 0.3:
            return "low"
        elif risk_score < 0.7:
            return "medium"
        else:
            return "high"
    
    def _generate_risk_mitigation_suggestions(self, market_risks: List[str], company_risks: List[str], financial_risks: List[str], regulatory_risks: List[str]) -> List[str]:
        """Generate risk mitigation suggestions"""
        suggestions = []
        
        if market_risks:
            suggestions.extend(["monitor_market_conditions", "diversify_portfolio", "hedge_exposures"])
        
        if company_risks:
            suggestions.extend(["regular_company_review", "management_assessment", "competitive_monitoring"])
        
        if financial_risks:
            suggestions.extend(["financial_health_monitoring", "debt_analysis", "cash_flow_assessment"])
        
        if regulatory_risks:
            suggestions.extend(["regulatory_monitoring", "compliance_assessment", "policy_tracking"])
        
        return suggestions[:3]  # Return top 3 suggestions
    
    def _analyze_competitive_position(self, content: str, extracted_data: dict) -> dict:
        """Analyze competitive position and market dynamics"""
        
        print("🏢 Analyzing Competitive Position...")
        
        try:
            content_lower = content.lower()
            extracted_lower = {k: str(v).lower() for k, v in extracted_data.items() if v}
            
            # Analyze competitive position
            competitive_advantages = []
            competitive_threats = []
            
            # Look for competitive advantages
            advantage_keywords = ["market leader", "dominant", "superior", "exclusive", "patent", "moat", "barrier"]
            for keyword in advantage_keywords:
                if keyword in content_lower:
                    competitive_advantages.append(keyword)
            
            # Look for competitive threats
            threat_keywords = ["competition", "threat", "substitute", "new_entrant", "rival", "challenge"]
            for keyword in threat_keywords:
                if keyword in content_lower:
                    competitive_threats.append(keyword)
            
            # Analyze market position
            market_position = self._determine_market_position(content_lower, extracted_lower)
            
            # Identify competitive moats
            competitive_moats = self._identify_competitive_moats(content_lower, extracted_lower)
            
            # Analyze market share if available
            market_share_analysis = self._analyze_market_share(content_lower, extracted_lower)
            
            return {
                "market_position": market_position,
                "competitive_advantages": competitive_advantages[:5],
                "competitive_threats": competitive_threats[:5],
                "competitive_moats": competitive_moats[:5],
                "market_share_analysis": market_share_analysis,
                "competitive_strength_score": self._calculate_competitive_strength(competitive_advantages, competitive_threats)
            }
            
        except Exception as e:
            print(f"❌ Error in competitive analysis: {e}")
            return {
                "market_position": "unknown",
                "competitive_advantages": [],
                "competitive_threats": [],
                "competitive_moats": [],
                "market_share_analysis": {"status": "unknown", "details": ""},
                "competitive_strength_score": 0.5
            }
    
    def _determine_market_position(self, content_lower: str, extracted_lower: dict) -> str:
        """Determine market position based on content analysis"""
        
        position_indicators = {
            "market_leader": ["market leader", "dominant", "largest", "leading"],
            "strong_position": ["strong", "leading", "major", "significant"],
            "moderate_position": ["moderate", "average", "competitive"],
            "weak_position": ["weak", "small", "minor", "challenged"]
        }
        
        for position, indicators in position_indicators.items():
            for indicator in indicators:
                if indicator in content_lower or indicator in extracted_lower:
                    return position
        
        return "moderate_position"  # Default
    
    def _identify_competitive_moats(self, content_lower: str, extracted_lower: dict) -> List[str]:
        """Identify competitive moats and advantages"""
        
        moat_keywords = [
            "brand_strength", "technology", "patents", "scale", "network_effects",
            "cost_advantage", "regulatory_barriers", "customer_loyalty", "distribution",
            "intellectual_property", "exclusive", "proprietary", "unique"
        ]
        
        moats = []
        for moat in moat_keywords:
            if moat in content_lower or moat in extracted_lower:
                moats.append(moat)
        
        return moats[:5]  # Top 5 moats
    
    def _analyze_market_share(self, content_lower: str, extracted_lower: dict) -> dict:
        """Analyze market share information if available"""
        
        market_share_patterns = [
            r"market share.*?(\\d+(?:\\.\\d+)?%?)",
            r"share of market.*?(\\d+(?:\\.\\d+)?%?)",
            r"position.*?(\\d+(?:st|nd|rd|th))"
        ]
        
        for pattern in market_share_patterns:
            import re
            matches = re.findall(pattern, content_lower)
            if matches:
                return {
                    "market_share": matches[0] if matches else "unknown",
                    "position": matches[1] if len(matches) > 1 else "unknown",
                    "status": "identified"
                }
        
        return {"market_share": "unknown", "position": "unknown", "status": "not_identified"}
    
    def _calculate_competitive_strength(self, competitive_advantages: List[str], competitive_threats: List[str]) -> float:
        """Calculate competitive strength score"""
        
        advantage_score = len(competitive_advantages)
        threat_score = len(competitive_threats)
        
        # Normalize to 0-1 scale (higher = stronger competitive position)
        strength_score = (advantage_score - threat_score) / max(advantage_score + threat_score, 1)
        strength_score = max(-1, min(1, strength_score))  # Normalize to [-1, 1]
        
        return strength_score
    
    def _perform_valuation_analysis(self, content: str, extracted_data: dict) -> dict:
        """Perform advanced valuation analysis"""
        
        print("💰 Performing Valuation Analysis...")
        
        try:
            content_lower = content.lower()
            extracted_lower = {k: str(v).lower() for k, v in extracted_data.items() if v}
            
            # Extract valuation metrics
            valuation_metrics = self._extract_valuation_metrics(content_lower, extracted_lower)
            
            # Perform DCF-style analysis if data available
            dcf_analysis = self._perform_dcf_analysis(content_lower, extracted_lower)
            
            # Perform comparative valuation
            comparative_valuation = self._perform_comparative_valuation(content_lower, extracted_lower)
            
            # Generate valuation recommendation
            valuation_recommendation = self._generate_valuation_recommendation(valuation_metrics, dcf_analysis, comparative_valuation)
            
            return {
                "valuation_metrics": valuation_metrics,
                "dcf_analysis": dcf_analysis,
                "comparative_valuation": comparative_valuation,
                "valuation_recommendation": valuation_recommendation,
                "valuation_confidence": self._calculate_valuation_confidence(valuation_metrics, dcf_analysis, comparative_valuation)
            }
            
        except Exception as e:
            print(f"❌ Error in valuation analysis: {e}")
            return {
                "valuation_metrics": {},
                "dcf_analysis": {"status": "insufficient_data"},
                "comparative_valuation": {"status": "insufficient_data"},
                "valuation_recommendation": "insufficient_data",
                "valuation_confidence": 0.5
            }
    
    def _extract_valuation_metrics(self, content_lower: str, extracted_lower: dict) -> dict:
        """Extract valuation metrics from content"""
        
        import re
        
        valuation_metrics = {}
        
        # Extract target price
        target_price_pattern = r"target price.*?(\d+(?:,\d{3})*(?:\.\d+)?)"
        target_price_matches = re.findall(target_price_pattern, content_lower)
        if target_price_matches:
            valuation_metrics["target_price"] = float(target_price_matches[0].replace(",", ""))
        
        # Extract P/E ratios
        pe_pattern = r"p/e.*?(\d+(?:\.\d+)?)"
        pe_matches = re.findall(pe_pattern, content_lower)
        if pe_matches:
            valuation_metrics["pe_ratio"] = float(pe_matches[0])
        
        # Extract EV/EBITDA ratios
        evebitda_pattern = r"ev/ebitda.*?(\d+(?:\.\d+)?)"
        evebitda_matches = re.findall(evebitda_pattern, content_lower)
        if evebitda_matches:
            valuation_metrics["ev_ebitda_ratio"] = float(evebitda_matches[0])
        
        return valuation_metrics
    
    def _perform_dcf_analysis(self, content_lower: str, extracted_lower: dict) -> dict:
        """Perform DCF-style analysis if data available"""
        
        # Look for DCF-related terms
        dcf_terms = ["dcf", "discounted cash flow", "present value", "terminal value"]
        dcf_found = any(term in content_lower for term in dcf_terms)
        
        if dcf_found:
            return {
                "status": "dcf_identified",
                "dcf_terms_found": [term for term in dcf_terms if term in content_lower],
                "analysis_depth": "basic"
            }
        else:
            return {
                "status": "insufficient_data",
                "reason": "No DCF methodology identified"
            }
    
    def _perform_comparative_valuation(self, content_lower: str, extracted_lower: dict) -> dict:
        """Perform comparative valuation analysis"""
        
        # Look for comparative terms
        comparative_terms = ["peer", "comparable", "sector", "industry", "benchmark"]
        comparative_found = any(term in content_lower for term in comparative_terms)
        
        if comparative_found:
            return {
                "status": "comparative_identified",
                "comparative_terms_found": [term for term in comparative_terms if term in content_lower],
                "analysis_scope": "sector_comparison"
            }
        else:
            return {
                "status": "insufficient_data",
                "reason": "No comparative analysis identified"
            }
    
    def _generate_valuation_recommendation(self, valuation_metrics: dict, dcf_analysis: dict, comparative_valuation: dict) -> str:
        """Generate valuation recommendation based on analysis"""
        
        if valuation_metrics and "target_price" in valuation_metrics:
            target_price = valuation_metrics["target_price"]
            
            # Simple recommendation based on available data
            if dcf_analysis["status"] == "dcf_identified" and comparative_valuation["status"] == "comparative_identified":
                return "comprehensive_valuation_analysis"
            elif dcf_analysis["status"] == "dcf_identified":
                return "dcf_based_analysis"
            elif comparative_valuation["status"] == "comparative_identified":
                return "comparative_analysis"
            else:
                return "target_price_based_analysis"
        else:
            return "insufficient_data"
    
    def _calculate_valuation_confidence(self, valuation_metrics: dict, dcf_analysis: dict, comparative_valuation: dict) -> float:
        """Calculate confidence in valuation analysis"""
        
        confidence_factors = 0
        
        if valuation_metrics:
            confidence_factors += 0.3
        
        if dcf_analysis["status"] == "dcf_identified":
            confidence_factors += 0.3
        
        if comparative_valuation["status"] == "comparative_identified":
            confidence_factors += 0.3
        
        return min(confidence_factors, 1.0)
    
    def _identify_trends(self, content: str, extracted_data: dict) -> dict:
        """Identify trends and patterns in the data"""
        
        print("📈 Identifying Trends...")
        
        try:
            content_lower = content.lower()
            extracted_lower = {k: str(v).lower() for k, v in extracted_data.items() if v}
            
            # Identify revenue trends
            revenue_trends = self._identify_revenue_trends(content_lower, extracted_lower)
            
            # Identify margin trends
            margin_trends = self._identify_margin_trends(content_lower, extracted_lower)
            
            # Identify growth trends
            growth_trends = self._identify_growth_trends(content_lower, extracted_lower)
            
            # Identify industry trends
            industry_trends = self._identify_industry_trends(content_lower, extracted_lower)
            
            return {
                "revenue_trends": revenue_trends,
                "margin_trends": margin_trends,
                "growth_trends": growth_trends,
                "industry_trends": industry_trends,
                "overall_trend_direction": self._determine_overall_trend_direction(revenue_trends, margin_trends, growth_trends),
                "trend_confidence": self._calculate_trend_confidence(revenue_trends, margin_trends, growth_trends, industry_trends)
            }
            
        except Exception as e:
            print(f"❌ Error in trend analysis: {e}")
            return {
                "revenue_trends": {"status": "insufficient_data"},
                "margin_trends": {"status": "insufficient_data"},
                "growth_trends": {"status": "insufficient_data"},
                "industry_trends": {"status": "insufficient_data"},
                "overall_trend_direction": "unknown",
                "trend_confidence": 0.5
            }
    
    def _identify_revenue_trends(self, content_lower: str, extracted_lower: dict) -> dict:
        """Identify revenue trends"""
        
        # Look for revenue-related trends
        revenue_patterns = ["revenue growth", "sales growth", "top_line", "revenue_cagr"]
        revenue_trends_found = [pattern for pattern in revenue_patterns if pattern in content_lower or pattern in extracted_lower]
        
        if revenue_trends_found:
            return {
                "status": "trends_identified",
                "revenue_trends_found": revenue_trends_found,
                "trend_direction": "positive" if any("growth" in trend for trend in revenue_trends_found) else "mixed"
            }
        else:
            return {"status": "insufficient_data"}
    
    def _identify_margin_trends(self, content_lower: str, extracted_lower: dict) -> dict:
        """Identify margin trends"""
        
        margin_patterns = ["margin improvement", "margin expansion", "margin stability", "margin contraction"]
        margin_trends_found = [pattern for pattern in margin_patterns if pattern in content_lower or pattern in extracted_lower]
        
        if margin_trends_found:
            return {
                "status": "trends_identified",
                "margin_trends_found": margin_trends_found,
                "trend_direction": "positive" if any("improvement" in trend or "expansion" in trend for trend in margin_trends_found) else "mixed"
            }
        else:
            return {"status": "insufficient_data"}
    
    def _identify_growth_trends(self, content_lower: str, extracted_lower: dict) -> dict:
        """Identify growth trends"""
        
        growth_patterns = ["cagr", "growth rate", "expansion", "scaling"]
        growth_trends_found = [pattern for pattern in growth_patterns if pattern in content_lower or pattern in extracted_lower]
        
        if growth_trends_found:
            return {
                "status": "trends_identified",
                "growth_trends_found": growth_trends_found,
                "trend_direction": "positive" if any("growth" in trend for trend in growth_trends_found) else "mixed"
            }
        else:
            return {"status": "insufficient_data"}
    
    def _identify_industry_trends(self, content_lower: str, extracted_lower: dict) -> dict:
        """Identify industry trends"""
        
        industry_patterns = ["industry trend", "sector trend", "market trend", "industry outlook"]
        industry_trends_found = [pattern for pattern in industry_patterns if pattern in content_lower or pattern in extracted_lower]
        
        if industry_trends_found:
            return {
                "status": "trends_identified",
                "industry_trends_found": industry_trends_found,
                "trend_direction": "positive" if any("growth" in trend for trend in industry_trends_found) else "mixed"
            }
        else:
            return {"status": "insufficient_data"}
    
    def _determine_overall_trend_direction(self, revenue_trends: dict, margin_trends: dict, growth_trends: dict) -> str:
        """Determine overall trend direction"""
        
        positive_trends = 0
        negative_trends = 0
        
        for trend_dict in [revenue_trends, margin_trends, growth_trends]:
            if trend_dict.get("trend_direction") == "positive":
                positive_trends += 1
            elif trend_dict.get("trend_direction") == "negative":
                negative_trends += 1
        
        if positive_trends > negative_trends:
            return "positive"
        elif negative_trends > positive_trends:
            return "negative"
        else:
            return "mixed"
    
    def _calculate_trend_confidence(self, revenue_trends: dict, margin_trends: dict, growth_trends: dict, industry_trends: dict) -> float:
        """Calculate confidence in trend analysis"""
        
        confidence_factors = 0
        
        for trend_dict in [revenue_trends, margin_trends, growth_trends, industry_trends]:
            if trend_dict.get("status") == "trends_identified":
                confidence_factors += 0.25
        
        return min(confidence_factors, 1.0)
    
    def _assess_report_quality(self, content: str, extracted_data: dict) -> dict:
        """Advanced quality assessment for institutional research"""
        
        print("🔍 Assessing Report Quality...")
        
        try:
            # Comprehensive quality assessment
            completeness_score = self._assess_completeness(content, extracted_data)
            accuracy_score = self._assess_accuracy(content, extracted_data)
            consistency_score = self._assess_consistency(content, extracted_data)
            professionalism_score = self._assess_professionalism(content, extracted_data)
            
            # Calculate overall quality grade
            overall_quality_grade = self._calculate_quality_grade(completeness_score, accuracy_score, consistency_score, professionalism_score)
            
            # Generate quality recommendations
            recommendations = self._generate_quality_recommendations(content, extracted_data)
            
            # Calculate confidence level
            confidence_level = self._calculate_quality_confidence(completeness_score, accuracy_score, consistency_score, professionalism_score)
            
            return {
                "completeness_score": completeness_score,
                "accuracy_score": accuracy_score,
                "consistency_score": consistency_score,
                "professionalism_score": professionalism_score,
                "overall_quality_grade": overall_quality_grade,
                "recommendations": recommendations[:5],  # Top 5 recommendations
                "confidence_level": confidence_level
            }
            
        except Exception as e:
            print(f"❌ Error in quality assessment: {e}")
            return {
                "completeness_score": 0.5,
                "accuracy_score": 0.5,
                "consistency_score": 0.5,
                "professionalism_score": 0.5,
                "overall_quality_grade": "C",
                "recommendations": ["improve_completeness", "enhance_accuracy", "improve_consistency"],
                "confidence_level": 0.5
            }
    
    def _assess_completeness(self, content: str, extracted_data: dict) -> float:
        """Assess completeness of the report"""
        
        # Check for essential institutional research elements
        essential_elements = [
            "company", "recommendation", "target_price", "upside", "analyst", "institution",
            "investment_thesis", "risk_factors", "valuation", "financial_metrics"
        ]
        
        content_lower = content.lower()
        extracted_lower = {k: str(v).lower() for k, v in extracted_data.items() if v}
        
        completeness_score = 0.0
        for element in essential_elements:
            if any(element in content_lower or element in extracted_lower for element in [element, element.replace("_", " ")]):
                completeness_score += 0.1  # 10% for each essential element
        
        return min(completeness_score, 1.0)
    
    def _assess_accuracy(self, content: str, extracted_data: dict) -> float:
        """Assess accuracy of extracted data"""
        
        # Validate data consistency and format
        accuracy_score = 0.0
        
        # Check for data format consistency
        if extracted_data:
            # Validate financial data formats
            if "target_price" in extracted_data:
                try:
                    float(extracted_data["target_price"].replace(",", ""))
                    accuracy_score += 0.2
                except (ValueError, TypeError):
                    pass
            
            # Check for reasonable data ranges
            if "confidence" in extracted_data:
                confidence = float(extracted_data.get("confidence", 0))
                if 0 <= confidence <= 1:
                    accuracy_score += 0.1
        
        return min(accuracy_score, 1.0)
    
    def _assess_consistency(self, content: str, extracted_data: dict) -> float:
        """Assess consistency across the report"""
        
        consistency_score = 0.0
        
        # Check for internal consistency
        content_lower = content.lower()
        extracted_lower = {k: str(v).lower() for k, v in extracted_data.items() if v}
        
        # Check for consistent terminology
        key_terms = ["recommendation", "target_price", "upside", "confidence"]
        for term in key_terms:
            if term in content_lower and term in extracted_lower:
                consistency_score += 0.1
        
        return min(consistency_score, 1.0)
    
    def _assess_professionalism(self, content: str, extracted_data: dict) -> float:
        """Assess professionalism and institutional quality"""
        
        professionalism_score = 0.0
        
        # Check for professional language and formatting
        professional_indicators = [
            "institutional", "professional", "comprehensive", "detailed",
            "analysis", "research", "valuation", "recommendation"
        ]
        
        content_lower = content.lower()
        
        for indicator in professional_indicators:
            if indicator in content_lower:
                professionalism_score += 0.1
        
        return min(professionalism_score, 1.0)
    
    def _calculate_quality_grade(self, completeness_score: float, accuracy_score: float, consistency_score: float, professionalism_score: float) -> str:
        """Calculate overall quality grade"""
        
        overall_score = (completeness_score + accuracy_score + consistency_score + professionalism_score) / 4
        
        if overall_score >= 0.90:
            return "A+"
        elif overall_score >= 0.85:
            return "A"
        elif overall_score >= 0.80:
            return "A-"
        elif overall_score >= 0.75:
            return "B+"
        elif overall_score >= 0.70:
            return "B"
        elif overall_score >= 0.65:
            return "B-"
        elif overall_score >= 0.60:
            return "C+"
        elif overall_score >= 0.55:
            return "C"
        elif overall_score >= 0.50:
            return "C-"
        elif overall_score >= 0.45:
            return "D+"
        elif overall_score >= 0.40:
            return "D"
        else:
            return "F"
    
    def _generate_quality_recommendations(self, content: str, extracted_data: dict) -> List[str]:
        """Generate quality improvement recommendations"""
        
        recommendations = []
        
        # Completeness recommendations
        if "company" not in str(extracted_data).lower():
            recommendations.append("add_company_analysis")
        
        if "risk_factors" not in str(extracted_data).lower():
            recommendations.append("enhance_risk_analysis")
        
        if "valuation" not in str(extracted_data).lower():
            recommendations.append("improve_valuation_analysis")
        
        # Accuracy recommendations
        if "confidence" not in str(extracted_data).lower():
            recommendations.append("add_confidence_scoring")
        
        # Professionalism recommendations
        if len(content) < 1000:  # Rough threshold
            recommendations.append("expand_analysis_depth")
        
        return recommendations[:5]  # Top 5 recommendations
    
    def _calculate_quality_confidence(self, completeness_score: float, accuracy_score: float, consistency_score: float, professionalism_score: float) -> float:
        """Calculate confidence in quality assessment"""
        
        confidence_factors = (completeness_score + accuracy_score + consistency_score + professionalism_score) / 4
        return min(confidence_factors, 1.0)
    
    def _calculate_confidence_score(self, content: str, extracted_data: dict) -> float:
        """Calculate overall confidence score for the analysis"""
        
        # Base confidence on data quality and analysis completeness
        data_quality_score = len(extracted_data) / 10.0  # Normalize to 0-1
        analysis_completeness_score = len(content) / 10000.0  # Normalize to 0-1 (assuming 10k chars max)
        
        confidence_score = (data_quality_score + analysis_completeness_score) / 2
        return min(confidence_score, 1.0)
    
    def _generate_fallback_analysis(self, content: str, extracted_data: dict) -> AdvancedAnalysisResult:
        """Generate fallback analysis when advanced analysis fails"""
        
        return AdvancedAnalysisResult(
            sentiment_analysis={"overall_sentiment": "neutral", "confidence_level": 0.5},
            risk_assessment={"overall_risk_score": 0.5, "risk_level": "medium"},
            competitive_analysis={"market_position": "unknown", "competitive_strength_score": 0.5},
            valuation_analysis={"status": "insufficient_data"},
            trend_analysis={"status": "insufficient_data"},
            quality_assessment={"overall_quality_grade": "C", "confidence_level": 0.5},
            confidence_score=0.5,
            analysis_timestamp=datetime.now().isoformat()
        )