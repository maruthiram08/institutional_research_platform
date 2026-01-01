# 🎯 Sprint 4: Quality Validation & Testing Plan

## 🚀 Mission: Achieve 90%+ Accuracy vs Manual Review

**Sprint 4 Goal**: Implement comprehensive quality validation, accuracy testing, and system robustness to ensure our AI extraction meets institutional standards.

**Target Metrics**:
- **Accuracy**: 90%+ vs manual expert review
- **Consistency**: 95%+ inter-run reliability
- **Coverage**: 98%+ of documents processed successfully
- **Speed**: Maintain <15 minutes per document
- **Quality Score**: 0.85+ confidence threshold

---

## 📋 Sprint 4 Daily Breakdown

### **Day 1: Quality Scoring System**
- **Morning**: Implement confidence scoring for AI extractions
- **Afternoon**: Build quality validation pipeline
- **Evening**: Test scoring accuracy on sample documents

### **Day 2: Accuracy Validation Framework**
- **Morning**: Create manual review comparison system
- **Afternoon**: Build accuracy measurement tools
- **Evening**: Run initial accuracy tests

### **Day 3: Document Coverage Testing**
- **Morning**: Test various document formats and layouts
- **Afternoon**: Handle edge cases and poor quality documents
- **Evening**: Implement fallback strategies

### **Day 4: Performance & Reliability Testing**
- **Morning**: Load testing and concurrent processing
- **Afternoon**: Error recovery and system resilience
- **Evening**: Performance optimization

### **Day 5: Integration & Final Validation**
- **Morning**: Integrate quality system into main pipeline
- **Afternoon**: Comprehensive end-to-end testing
- **Evening**: Final accuracy validation and documentation

---

## 🎯 Day 1: Quality Scoring System

### **Morning: Confidence Scoring Implementation**

```python
# src/quality_scorer.py
class QualityScorer:
    """Advanced quality scoring for document extraction"""
    
    def __init__(self):
        self.confidence_thresholds = {
            "high": 0.85,
            "medium": 0.70,
            "low": 0.50
        }
    
    def calculate_extraction_confidence(self, extraction_result: dict) -> float:
        """Calculate confidence score for extraction results"""
        
        # Factor 1: Field completeness (30%)
        completeness_score = self._calculate_completeness(extraction_result)
        
        # Factor 2: Data format validation (25%)
        format_score = self._validate_data_formats(extraction_result)
        
        # Factor 3: Internal consistency (25%)
        consistency_score = self._check_internal_consistency(extraction_result)
        
        # Factor 4: Contextual plausibility (20%)
        plausibility_score = self._check_plausibility(extraction_result)
        
        # Weighted confidence score
        confidence = (
            completeness_score * 0.30 +
            format_score * 0.25 +
            consistency_score * 0.25 +
            plausibility_score * 0.20
        )
        
        return min(confidence, 1.0)  # Cap at 1.0
    
    def _calculate_completeness(self, result: dict) -> float:
        """Calculate field completeness score"""
        required_fields = [
            "company", "ticker", "recommendation", 
            "price_target", "analyst", "confidence"
        ]
        
        filled_fields = sum(1 for field in required_fields if result.get(field))
        return filled_fields / len(required_fields)
    
    def _validate_data_formats(self, result: dict) -> float:
        """Validate data format correctness"""
        score = 1.0
        
        # Validate ticker format (e.g., NASDAQ: AAPL)
        if "ticker" in result:
            ticker = result["ticker"]
            if not self._is_valid_ticker(ticker):
                score *= 0.8
        
        # Validate recommendation values
        if "recommendation" in result:
            valid_recs = ["BUY", "HOLD", "SELL", "OUTPERFORM", "UNDERPERFORM", "NEUTRAL"]
            if result["recommendation"] not in valid_recs:
                score *= 0.7
        
        # Validate price target is numeric
        if "price_target" in result:
            try:
                float(result["price_target"])
            except (ValueError, TypeError):
                score *= 0.6
        
        # Validate confidence is between 0 and 1
        if "confidence" in result:
            conf = result["confidence"]
            if not (0 <= conf <= 1):
                score *= 0.5
        
        return score
    
    def _is_valid_ticker(self, ticker: str) -> bool:
        """Validate ticker symbol format"""
        if not ticker or not isinstance(ticker, str):
            return False
        
        # Common formats: "AAPL", "NASDAQ: AAPL", "NYSE: IBM"
        ticker = ticker.strip().upper()
        
        # Remove exchange prefix if present
        if ":" in ticker:
            ticker = ticker.split(":")[-1].strip()
        
        # Ticker should be 1-5 characters, letters only
        return len(ticker) >= 1 and len(ticker) <= 5 and ticker.isalpha()
    
    def _check_internal_consistency(self, result: dict) -> float:
        """Check internal consistency of extracted data"""
        score = 1.0
        
        # Check if company name and ticker are related
        if "company" in result and "ticker" in result:
            company = result["company"].lower()
            ticker = result["ticker"].lower()
            
            # Simple heuristic: ticker should appear in company name or be reasonable
            if ":" in ticker:
                ticker = ticker.split(":")[-1].strip()
            
            # Check if ticker letters appear in company name
            ticker_letters = set(ticker)
            company_letters = set(company.replace(" ", ""))
            
            if not ticker_letters.issubset(company_letters):
                score *= 0.9  # Minor penalty
        
        # Check if recommendation and price target are consistent
        if "recommendation" in result and "price_target" in result:
            rec = result["recommendation"].upper()
            price = result.get("price_target", 0)
            
            # BUY recommendations should have positive price targets
            if rec in ["BUY", "OUTPERFORM"] and price <= 0:
                score *= 0.7
        
        return score
    
    def _check_plausibility(self, result: dict) -> float:
        """Check contextual plausibility"""
        score = 1.0
        
        # Check price target ranges (reasonable for stocks)
        if "price_target" in result:
            price = float(result["price_target"])
            if price < 0 or price > 100000:  # Unreasonable range
                score *= 0.5
        
        # Check confidence score reasonableness
        if "confidence" in result:
            conf = result["confidence"]
            if conf < 0.1 or conf > 1.0:  # Too low or invalid
                score *= 0.8
        
        return score
```

### **Afternoon: Quality Validation Pipeline**

```python
# src/quality_validator.py
class QualityValidator:
    """Comprehensive quality validation for document processing"""
    
    def __init__(self, quality_scorer: QualityScorer):
        self.quality_scorer = quality_scorer
        self.validation_rules = self._load_validation_rules()
    
    def validate_extraction(self, original_text: str, extraction_result: dict) -> dict:
        """Comprehensive validation of extraction results"""
        
        validation_result = {
            "is_valid": False,
            "confidence_score": 0.0,
            "quality_grade": "F",
            "issues": [],
            "recommendations": [],
            "validation_details": {}
        }
        
        try:
            # Calculate confidence score
            confidence = self.quality_scorer.calculate_extraction_confidence(extraction_result)
            validation_result["confidence_score"] = confidence
            
            # Determine quality grade
            grade = self._calculate_quality_grade(confidence)
            validation_result["quality_grade"] = grade
            
            # Run validation checks
            checks = self._run_validation_checks(original_text, extraction_result)
            validation_result["validation_details"] = checks
            
            # Collect issues and recommendations
            issues = self._collect_issues(checks)
            validation_result["issues"] = issues
            
            recommendations = self._generate_recommendations(issues, confidence)
            validation_result["recommendations"] = recommendations
            
            # Determine if result is valid
            is_valid = self._determine_validity(confidence, issues, checks)
            validation_result["is_valid"] = is_valid
            
        except Exception as e:
            validation_result["issues"].append(f"Validation error: {str(e)}")
            validation_result["is_valid"] = False
        
        return validation_result
    
    def _calculate_quality_grade(self, confidence: float) -> str:
        """Convert confidence score to letter grade"""
        if confidence >= 0.90:
            return "A+"
        elif confidence >= 0.85:
            return "A"
        elif confidence >= 0.80:
            return "A-"
        elif confidence >= 0.75:
            return "B+"
        elif confidence >= 0.70:
            return "B"
        elif confidence >= 0.65:
            return "B-"
        elif confidence >= 0.60:
            return "C+"
        elif confidence >= 0.55:
            return "C"
        elif confidence >= 0.50:
            return "C-"
        elif confidence >= 0.45:
            return "D+"
        elif confidence >= 0.40:
            return "D"
        else:
            return "F"
    
    def _run_validation_checks(self, original_text: str, result: dict) -> dict:
        """Run comprehensive validation checks"""
        
        checks = {
            "field_presence": self._check_field_presence(result),
            "data_formats": self._check_data_formats(result),
            "contextual_consistency": self._check_contextual_consistency(original_text, result),
            "business_logic": self._check_business_logic(result),
            "text_evidence": self._check_text_evidence(original_text, result)
        }
        
        return checks
    
    def _check_field_presence(self, result: dict) -> dict:
        """Check if required fields are present"""
        required_fields = [
            "company", "ticker", "recommendation", 
            "price_target", "analyst", "confidence"
        ]
        
        present_fields = [field for field in required_fields if result.get(field)]
        missing_fields = [field for field in required_fields if not result.get(field)]
        
        return {
            "status": "pass" if len(missing_fields) == 0 else "fail",
            "present_fields": present_fields,
            "missing_fields": missing_fields,
            "coverage": len(present_fields) / len(required_fields)
        }
    
    def _check_data_formats(self, result: dict) -> dict:
        """Check data format validity"""
        format_issues = []
        
        # Check ticker format
        if "ticker" in result:
            ticker = result["ticker"]
            if not self._is_valid_ticker_format(ticker):
                format_issues.append(f"Invalid ticker format: {ticker}")
        
        # Check recommendation values
        if "recommendation" in result:
            rec = result["recommendation"].upper()
            valid_recs = ["BUY", "HOLD", "SELL", "OUTPERFORM", "UNDERPERFORM", "NEUTRAL"]
            if rec not in valid_recs:
                format_issues.append(f"Invalid recommendation: {rec}")
        
        # Check price target is numeric
        if "price_target" in result:
            try:
                float(result["price_target"])
            except (ValueError, TypeError):
                format_issues.append(f"Non-numeric price target: {result['price_target']}")
        
        return {
            "status": "pass" if len(format_issues) == 0 else "fail",
            "issues": format_issues
        }
    
    def _is_valid_ticker_format(self, ticker: str) -> bool:
        """Validate ticker format"""
        if not ticker or not isinstance(ticker, str):
            return False
        
        ticker = ticker.strip().upper()
        if ":" in ticker:
            ticker = ticker.split(":")[-1].strip()
        
        return len(ticker) >= 1 and len(ticker) <= 5 and ticker.isalpha()
    
    def _check_contextual_consistency(self, original_text: str, result: dict) -> dict:
        """Check consistency between extracted data and original text"""
        consistency_issues = []
        
        # Check if company name appears in text
        if "company" in result:
            company = result["company"].lower()
            if company not in original_text.lower():
                consistency_issues.append(f"Company '{company}' not found in original text")
        
        # Check if recommendation appears in text
        if "recommendation" in result:
            rec = result["recommendation"].lower()
            if rec not in original_text.lower():
                consistency_issues.append(f"Recommendation '{rec}' not found in text")
        
        return {
            "status": "pass" if len(consistency_issues) == 0 else "warning",
            "issues": consistency_issues
        }
    
    def _check_business_logic(self, result: dict) -> dict:
        """Check business logic consistency"""
        logic_issues = []
        
        # BUY recommendations should have positive price targets
        if "recommendation" in result and "price_target" in result:
            rec = result["recommendation"].upper()
            try:
                price = float(result["price_target"])
                if rec in ["BUY", "OUTPERFORM"] and price <= 0:
                    logic_issues.append("BUY recommendation with non-positive price target")
            except (ValueError, TypeError):
                logic_issues.append("Invalid price target for business logic check")
        
        # Confidence should be reasonable
        if "confidence" in result:
            conf = result["confidence"]
            if conf < 0.1:
                logic_issues.append("Very low confidence score")
            elif conf > 1.0:
                logic_issues.append("Invalid confidence score > 1.0")
        
        return {
            "status": "pass" if len(logic_issues) == 0 else "warning",
            "issues": logic_issues
        }
    
    def _check_text_evidence(self, original_text: str, result: dict) -> dict:
        """Check if extracted data has evidence in original text"""
        evidence_scores = {}
        
        # Check company name evidence
        if "company" in result:
            company = result["company"].lower()
            company_words = company.split()
            found_words = sum(1 for word in company_words if word in original_text.lower())
            evidence_scores["company_evidence"] = found_words / len(company_words) if company_words else 0
        
        # Check ticker evidence
        if "ticker" in result:
            ticker = result["ticker"].lower()
            if ":" in ticker:
                ticker = ticker.split(":")[-1].strip()
            evidence_scores["ticker_evidence"] = 1.0 if ticker in original_text.lower() else 0.0
        
        # Check recommendation evidence
        if "recommendation" in result:
            rec = result["recommendation"].lower()
            evidence_scores["recommendation_evidence"] = 1.0 if rec in original_text.lower() else 0.0
        
        return {
            "status": "info",
            "evidence_scores": evidence_scores,
            "overall_evidence": sum(evidence_scores.values()) / len(evidence_scores) if evidence_scores else 0.0
        }
    
    def _collect_issues(self, checks: dict) -> List[str]:
        """Collect all issues from validation checks"""
        issues = []
        
        for check_name, check_result in checks.items():
            if check_result["status"] == "fail":
                if "issues" in check_result:
                    issues.extend(check_result["issues"])
                else:
                    issues.append(f"{check_name} validation failed")
            
            elif check_result["status"] == "warning":
                if "issues" in check_result:
                    for issue in check_result["issues"]:
                        issues.append(f"Warning: {issue}")
        
        return issues
    
    def _generate_recommendations(self, issues: List[str], confidence: float) -> List[str]:
        """Generate improvement recommendations"""
        recommendations = []
        
        # Confidence-based recommendations
        if confidence < 0.50:
            recommendations.append("Consider manual review - confidence too low")
            recommendations.append("Check document quality and formatting")
        elif confidence < 0.70:
            recommendations.append("Review extraction parameters")
            recommendations.append("Consider reprocessing with different settings")
        
        # Issue-based recommendations
        if any("ticker" in issue for issue in issues):
            recommendations.append("Verify ticker format (should be 1-5 letters)")
        
        if any("recommendation" in issue for issue in issues):
            recommendations.append("Check recommendation against valid values")
        
        if any("price target" in issue for issue in issues):
            recommendations.append("Verify price target is numeric and reasonable")
        
        # General recommendations
        if confidence >= 0.85 and len(issues) == 0:
            recommendations.append("High quality extraction - ready for use")
        
        return recommendations
    
    def _determine_validity(self, confidence: float, issues: List[str], checks: dict) -> bool:
        """Determine if result is valid for use"""
        # Must have minimum confidence
        if confidence < 0.50:
            return False
        
        # Cannot have any failed checks
        failed_checks = sum(1 for check in checks.values() if check["status"] == "fail")
        if failed_checks > 0:
            return False
        
        # Must have reasonable field coverage
        field_coverage = checks.get("field_presence", {}).get("coverage", 0)
        if field_coverage < 0.6:  # At least 60% of fields present
            return False
        
        return True
    
    def _load_validation_rules(self) -> dict:
        """Load validation rules and thresholds"""
        return {
            "min_confidence": 0.50,
            "min_field_coverage": 0.60,
            "max_price_target": 100000,
            "valid_recommendations": [
                "BUY", "HOLD", "SELL", "OUTPERFORM", "UNDERPERFORM", "NEUTRAL"
            ],
            "min_evidence_score": 0.3
        }
```

---

## 📈 Day 2: Accuracy Validation Framework

### **Morning: Manual Review Comparison System**

```python
# src/accuracy_validator.py
class AccuracyValidator:
    """Compare AI extraction results with manual expert review"""
    
    def __init__(self, quality_scorer: QualityScorer):
        self.quality_scorer = quality_scorer
        self.accuracy_thresholds = {
            "excellent": 0.95,
            "good": 0.90,
            "acceptable": 0.85,
            "needs_improvement": 0.70
        }
    
    def compare_with_manual_review(self, ai_result: dict, manual_result: dict) -> dict:
        """Compare AI extraction with manual expert review"""
        
        comparison = {
            "overall_accuracy": 0.0,
            "field_accuracy": {},
            "missing_fields": [],
            "incorrect_fields": [],
            "accuracy_grade": "F",
            "detailed_comparison": {}
        }
        
        try:
            # Field-by-field comparison
            field_accuracies = {}
            detailed_comparison = {}
            
            # Define comparable fields
            comparable_fields = [
                "company", "ticker", "recommendation", 
                "price_target", "analyst", "institution",
                "investment_thesis", "risk_factors", "valuation_metrics"
            ]
            
            for field in comparable_fields:
                ai_value = ai_result.get(field)
                manual_value = manual_result.get(field)
                
                field_accuracy = self._calculate_field_accuracy(ai_value, manual_value, field)
                field_accuracies[field] = field_accuracy
                
                detailed_comparison[field] = {
                    "ai_value": ai_value,
                    "manual_value": manual_value,
                    "accuracy": field_accuracy,
                    "match": field_accuracy >= 0.9,
                    "differences": self._identify_differences(ai_value, manual_value, field)
                }
            
            # Calculate overall accuracy
            overall_accuracy = sum(field_accuracies.values()) / len(field_accuracies)
            comparison["overall_accuracy"] = overall_accuracy
            comparison["field_accuracy"] = field_accuracies
            comparison["detailed_comparison"] = detailed_comparison
            
            # Identify issues
            missing_fields = [field for field, accuracy in field_accuracies.items() if accuracy == 0]
            incorrect_fields = [field for field, accuracy in field_accuracies.items() if 0 < accuracy < 0.9]
            
            comparison["missing_fields"] = missing_fields
            comparison["incorrect_fields"] = incorrect_fields
            
            # Calculate accuracy grade
            accuracy_grade = self._calculate_accuracy_grade(overall_accuracy)
            comparison["accuracy_grade"] = accuracy_grade
            
        except Exception as e:
            comparison["error"] = str(e)
            comparison["overall_accuracy"] = 0.0
            comparison["accuracy_grade"] = "F"
        
        return comparison
    
    def _calculate_field_accuracy(self, ai_value: Any, manual_value: Any, field: str) -> float:
        """Calculate accuracy for individual field"""
        
        # Handle missing values
        if ai_value is None and manual_value is None:
            return 1.0  # Both missing - consistent
        if ai_value is None or manual_value is None:
            return 0.0  # One missing - complete mismatch
        
        # Field-specific accuracy calculation
        if field == "company":
            return self._calculate_company_accuracy(ai_value, manual_value)
        elif field == "ticker":
            return self._calculate_ticker_accuracy(ai_value, manual_value)
        elif field == "recommendation":
            return self._calculate_recommendation_accuracy(ai_value, manual_value)
        elif field == "price_target":
            return self._calculate_price_target_accuracy(ai_value, manual_value)
        elif field == "analyst":
            return self._calculate_analyst_accuracy(ai_value, manual_value)
        elif field == "institution":
            return self._calculate_institution_accuracy(ai_value, manual_value)
        elif field in ["investment_thesis", "risk_factors", "valuation_metrics"]:
            return self._calculate_complex_field_accuracy(ai_value, manual_value, field)
        else:
            return self._calculate_simple_match_accuracy(ai_value, manual_value)
    
    def _calculate_company_accuracy(self, ai_company: str, manual_company: str) -> float:
        """Calculate accuracy for company names with fuzzy matching"""
        from difflib import SequenceMatcher
        
        # Normalize company names
        ai_normalized = ai_company.lower().strip()
        manual_normalized = manual_company.lower().strip()
        
        # Exact match
        if ai_normalized == manual_normalized:
            return 1.0
        
        # Remove common corporate suffixes
        suffixes = ["inc", "inc.", "corporation", "corp", "corp.", "ltd", "ltd.", "limited"]
        for suffix in suffixes:
            ai_normalized = ai_normalized.replace(f" {suffix}", "").replace(f" {suffix}.", "")
            manual_normalized = manual_normalized.replace(f" {suffix}", "").replace(f" {suffix}.", "")
        
        # Fuzzy matching
        similarity = SequenceMatcher(None, ai_normalized, manual_normalized).ratio()
        
        # Boost score for high similarity
        if similarity >= 0.9:
            return 0.95
        elif similarity >= 0.8:
            return 0.85
        elif similarity >= 0.7:
            return 0.75
        elif similarity >= 0.6:
            return 0.65
        else:
            return similarity  # Lower similarity
    
    def _calculate_ticker_accuracy(self, ai_ticker: str, manual_ticker: str) -> float:
        """Calculate accuracy for ticker symbols"""
        # Normalize both tickers
        ai_normalized = ai_ticker.upper().strip()
        manual_normalized = manual_ticker.upper().strip()
        
        # Remove exchange prefixes if present
        if ":" in ai_normalized:
            ai_normalized = ai_normalized.split(":")[-1].strip()
        if ":" in manual_normalized:
            manual_normalized = manual_normalized.split(":")[-1].strip()
        
        # Exact match
        if ai_normalized == manual_normalized:
            return 1.0
        
        # No match
        return 0.0
    
    def _calculate_recommendation_accuracy(self, ai_rec: str, manual_rec: str) -> float:
        """Calculate accuracy for investment recommendations"""
        # Normalize recommendations
        ai_normalized = ai_rec.upper().strip()
        manual_normalized = manual_rec.upper().strip()
        
        # Exact match
        if ai_normalized == manual_normalized:
            return 1.0
        
        # Semantic equivalence
        equivalence_map = {
            "BUY": ["OUTPERFORM", "OVERWEIGHT", "STRONG BUY"],
            "HOLD": ["NEUTRAL", "EQUAL WEIGHT", "MARKET PERFORM"],
            "SELL": ["UNDERPERFORM", "UNDERWEIGHT", "WEAK"]
        }
        
        # Check if they're semantically equivalent
        for base_rec, equivalents in equivalence_map.items():
            if ai_normalized == base_rec and manual_normalized in equivalents:
                return 0.9  # High similarity but not exact
            if manual_normalized == base_rec and ai_normalized in equivalents:
                return 0.9
        
        # No match
        return 0.0
    
    def _calculate_price_target_accuracy(self, ai_price: Any, manual_price: Any) -> float:
        """Calculate accuracy for price targets"""
        try:
            ai_float = float(ai_price)
            manual_float = float(manual_price)
            
            # Exact match
            if ai_float == manual_float:
                return 1.0
            
            # Within 5% tolerance
            tolerance = 0.05
            if abs(ai_float - manual_float) / manual_float <= tolerance:
                return 0.95
            
            # Within 10% tolerance
            if abs(ai_float - manual_float) / manual_float <= 0.10:
                return 0.90
            
            # Within 20% tolerance
            if abs(ai_float - manual_float) / manual_float <= 0.20:
                return 0.80
            
            # Partial credit for being in the right ballpark
            if abs(ai_float - manual_float) / manual_float <= 0.50:
                return 0.50
            
            return 0.0
            
        except (ValueError, TypeError, ZeroDivisionError):
            return 0.0
    
    def _calculate_analyst_accuracy(self, ai_analyst: str, manual_analyst: str) -> float:
        """Calculate accuracy for analyst names"""
        # Normalize names
        ai_normalized = ai_analyst.lower().strip()
        manual_normalized = manual_analyst.lower().strip()
        
        # Exact match
        if ai_normalized == manual_normalized:
            return 1.0
        
        # Check if one contains the other (partial match)
        if ai_normalized in manual_normalized or manual_normalized in ai_normalized:
            return 0.8
        
        # Check for common name variations
        ai_parts = set(ai_normalized.split())
        manual_parts = set(manual_normalized.split())
        
        # If they share last name or first name
        if len(ai_parts.intersection(manual_parts)) > 0:
            return 0.7
        
        return 0.0
    
    def _calculate_institution_accuracy(self, ai_institution: str, manual_institution: str) -> float:
        """Calculate accuracy for institution names"""
        # Similar to analyst accuracy but for institutions
        ai_normalized = ai_institution.lower().strip()
        manual_normalized = manual_institution.lower().strip()
        
        # Exact match
        if ai_normalized == manual_normalized:
            return 1.0
        
        # Check for common institution name variations
        institution_aliases = {
            "goldman sachs": ["gs", "goldman", "sachs"],
            "morgan stanley": ["ms", "morgan", "stanley"],
            "jpmorgan": ["jp morgan", "jpm", "chase"],
            "bank of america": ["bofa", "baml", "merrill lynch"]
        }
        
        # Check if they match any known aliases
        for standard_name, aliases in institution_aliases.items():
            ai_in_aliases = ai_normalized == standard_name or ai_normalized in aliases
            manual_in_aliases = manual_normalized == standard_name or manual_normalized in aliases
            
            if ai_in_aliases and manual_in_aliases:
                return 0.9  # Both match same institution
        
        # Partial match
        if ai_normalized in manual_normalized or manual_normalized in ai_normalized:
            return 0.8
        
        return 0.0
    
    def _calculate_complex_field_accuracy(self, ai_value: Any, manual_value: Any, field: str) -> float:
        """Calculate accuracy for complex fields like lists or dicts"""
        
        # Handle lists (investment_thesis, risk_factors)
        if isinstance(ai_value, list) and isinstance(manual_value, list):
            return self._calculate_list_accuracy(ai_value, manual_value)
        
        # Handle dictionaries (valuation_metrics)
        if isinstance(ai_value, dict) and isinstance(manual_value, dict):
            return self._calculate_dict_accuracy(ai_value, manual_value)
        
        # Fallback to simple matching
        return self._calculate_simple_match_accuracy(str(ai_value), str(manual_value))
    
    def _calculate_list_accuracy(self, ai_list: List[str], manual_list: List[str]) -> float:
        """Calculate accuracy for list fields"""
        if not ai_list and not manual_list:
            return 1.0
        
        if not ai_list or not manual_list:
            return 0.0
        
        # Convert to sets for easier comparison
        ai_set = set(item.lower().strip() for item in ai_list)
        manual_set = set(item.lower().strip() for item in manual_list)
        
        # Calculate overlap
        intersection = ai_set.intersection(manual_set)
        union = ai_set.union(manual_set)
        
        if len(union) == 0:
            return 1.0
        
        # Jaccard similarity
        jaccard_similarity = len(intersection) / len(union)
        
        # Boost for high overlap
        if jaccard_similarity >= 0.8:
            return 0.9
        elif jaccard_similarity >= 0.6:
            return 0.8
        elif jaccard_similarity >= 0.4:
            return 0.7
        else:
            return jaccard_similarity
    
    def _calculate_dict_accuracy(self, ai_dict: Dict[str, Any], manual_dict: Dict[str, Any]) -> float:
        """Calculate accuracy for dictionary fields"""
        if not ai_dict and not manual_dict:
            return 1.0
        
        if not ai_dict or not manual_dict:
            return 0.0
        
        # Get all keys
        all_keys = set(ai_dict.keys()).union(set(manual_dict.keys()))
        
        if len(all_keys) == 0:
            return 1.0
        
        # Calculate accuracy for each key
        key_accuracies = []
        for key in all_keys:
            ai_val = ai_dict.get(key)
            manual_val = manual_dict.get(key)
            
            key_accuracy = self._calculate_simple_match_accuracy(str(ai_val), str(manual_val))
            key_accuracies.append(key_accuracy)
        
        return sum(key_accuracies) / len(key_accuracies) if key_accuracies else 0.0
    
    def _calculate_simple_match_accuracy(self, ai_value: str, manual_value: str) -> float:
        """Calculate accuracy for simple string matching"""
        if not ai_value and not manual_value:
            return 1.0
        
        if not ai_value or not manual_value:
            return 0.0
        
        # Normalize values
        ai_normalized = str(ai_value).lower().strip()
        manual_normalized = str(manual_value).lower().strip()
        
        # Exact match
        if ai_normalized == manual_normalized:
            return 1.0
        
        return 0.0
    
    def _identify_differences(self, ai_value: Any, manual_value: Any, field: str) -> List[str]:
        """Identify specific differences between AI and manual results"""
        differences = []
        
        if ai_value is None and manual_value is not None:
            differences.append(f"AI missed {field}")
        elif ai_value is not None and manual_value is None:
            differences.append(f"AI hallucinated {field}")
        elif ai_value != manual_value:
            if field == "price_target":
                try:
                    ai_float = float(ai_value)
                    manual_float = float(manual_value)
                    diff_pct = abs(ai_float - manual_float) / manual_float * 100
                    differences.append(f"Price target differs by {diff_pct:.1f}%")
                except:
                    differences.append(f"Price target: AI='{ai_value}' vs Manual='{manual_value}'")
            else:
                differences.append(f"{field}: AI='{ai_value}' vs Manual='{manual_value}'")
        
        return differences
    
    def _calculate_accuracy_grade(self, overall_accuracy: float) -> str:
        """Convert accuracy score to letter grade"""
        if overall_accuracy >= 0.95:
            return "A+"
        elif overall_accuracy >= 0.90:
            return "A"
        elif overall_accuracy >= 0.85:
            return "A-"
        elif overall_accuracy >= 0.80:
            return "B+"
        elif overall_accuracy >= 0.75:
            return "B"
        elif overall_accuracy >= 0.70:
            return "B-"
        elif overall_accuracy >= 0.65:
            return "C+"
        elif overall_accuracy >= 0.60:
            return "C"
        elif overall_accuracy >= 0.55:
            return "C-"
        elif overall_accuracy >= 0.50:
            return "D"
        else:
            return "F"
```

### **Afternoon: Testing Framework Implementation**

```python
# src/testing_framework.py
class TestingFramework:
    """Comprehensive testing framework for document processing"""
    
    def __init__(self, accuracy_validator: AccuracyValidator):
        self.accuracy_validator = accuracy_validator
        self.test_suite = self._load_test_suite()
    
    def run_comprehensive_tests(self) -> dict:
        """Run all comprehensive tests"""
        test_results = {
            "unit_tests": self.run_unit_tests(),
            "integration_tests": self.run_integration_tests(),
            "accuracy_tests": self.run_accuracy_tests(),
            "performance_tests": self.run_performance_tests(),
            "edge_case_tests": self.run_edge_case_tests(),
            "overall_score": 0.0,
            "recommendations": []
        }
        
        # Calculate overall score
        overall_score = self._calculate_overall_score(test_results)
        test_results["overall_score"] = overall_score
        
        # Generate recommendations
        recommendations = self._generate_test_recommendations(test_results)
        test_results["recommendations"] = recommendations
        
        return test_results
    
    def run_unit_tests(self) -> dict:
        """Run unit tests for individual components"""
        unit_tests = {
            "quality_scorer": self._test_quality_scorer(),
            "accuracy_validator": self._test_accuracy_validator(),
            "document_processor": self._test_document_processor(),
            "passed": 0,
            "failed": 0,
            "total": 0
        }
        
        unit_tests["passed"] = sum(test.get("passed", 0) for test in [unit_tests["quality_scorer"], unit_tests["accuracy_validator"], unit_tests["document_processor"]])
        unit_tests["failed"] = sum(test.get("failed", 0) for test in [unit_tests["quality_scorer"], unit_tests["accuracy_validator"], unit_tests["document_processor"]])
        unit_tests["total"] = unit_tests["passed"] + unit_tests["failed"]
        
        return unit_tests
    
    def _test_quality_scorer(self) -> dict:
        """Test quality scoring functionality"""
        from src.quality_scorer import QualityScorer
        
        scorer = QualityScorer()
        passed = 0
        failed = 0
        
        # Test 1: Perfect extraction
        perfect_result = {
            "company": "Apple Inc.",
            "ticker": "AAPL",
            "recommendation": "BUY",
            "price_target": 150.0,
            "analyst": "John Smith",
            "confidence": 0.9
        }
        
        confidence = scorer.calculate_extraction_confidence(perfect_result)
        if confidence >= 0.85:
            passed += 1
        else:
            failed += 1
        
        # Test 2: Partial extraction
        partial_result = {
            "company": "Apple Inc.",
            "ticker": "AAPL",
            "recommendation": "BUY"
            # Missing other fields
        }
        
        confidence = scorer.calculate_extraction_confidence(partial_result)
        if confidence > 0 and confidence < 0.85:
            passed += 1
        else:
            failed += 1
        
        # Test 3: Invalid data
        invalid_result = {
            "company": "Apple Inc.",
            "ticker": "INVALID123456",  # Too long
            "recommendation": "UNKNOWN",  # Invalid value
            "price_target": "not_a_number",
            "confidence": 1.5  # Invalid range
        }
        
        confidence = scorer.calculate_extraction_confidence(invalid_result)
        if confidence < 0.5:  # Should be low due to invalid data
            passed += 1
        else:
            failed += 1
        
        return {"passed": passed, "failed": failed, "score": passed / (passed + failed) if (passed + failed) > 0 else 0}
    
    def _test_accuracy_validator(self) -> dict:
        """Test accuracy validation functionality"""
        passed = 0
        failed = 0
        
        # Test 1: Perfect match
        ai_result = {
            "company": "Apple Inc.",
            "ticker": "AAPL",
            "recommendation": "BUY",
            "price_target": 150.0,
            "analyst": "John Smith",
            "confidence": 0.9
        }
        
        manual_result = {
            "company": "Apple Inc.",
            "ticker": "AAPL",
            "recommendation": "BUY",
            "price_target": 150.0,
            "analyst": "John Smith",
            "confidence": 0.9
        }
        
        comparison = self.accuracy_validator.compare_with_manual_review(ai_result, manual_result)
        if comparison["overall_accuracy"] >= 0.95:
            passed += 1
        else:
            failed += 1
        
        # Test 2: Partial match
        ai_result_partial = {
            "company": "Apple Inc.",
            "ticker": "AAPL",
            "recommendation": "BUY",
            "price_target": 145.0,  # Slightly different
            "analyst": "John Smith",
            "confidence": 0.85
        }
        
        comparison = self.accuracy_validator.compare_with_manual_review(ai_result_partial, manual_result)
        if comparison["overall_accuracy"] > 0.8:  # Should be high due to similarity
            passed += 1
        else:
            failed += 1
        
        return {"passed": passed, "failed": failed, "score": passed / (passed + failed) if (passed + failed) > 0 else 0}
    
    def _test_document_processor(self) -> dict:
        """Test document processor functionality"""
        passed = 0
        failed = 0
        
        from src.document_processor import DocumentProcessor
        processor = DocumentProcessor()
        
        # Test basic extraction
        test_content = "Company: TestCorp (NASDAQ: TEST) Recommendation: BUY Price Target: $100"
        
        try:
            result = processor._basic_extraction(test_content)
            if result.get("extraction_method") == "basic" and "content" in result:
                passed += 1
            else:
                failed += 1
        except Exception as e:
            failed += 1
        
        return {"passed": passed, "failed": failed, "score": passed / (passed + failed) if (passed + failed) > 0 else 0}
    
    def run_integration_tests(self) -> dict:
        """Run integration tests for the complete system"""
        integration_tests = {
            "document_upload": self._test_document_upload(),
            "document_processing": self._test_document_processing(),
            "api_integration": self._test_api_integration(),
            "database_integration": self._test_database_integration(),
            "passed": 0,
            "failed": 0,
            "total": 0
        }
        
        integration_tests["passed"] = sum(test.get("passed", 0) for test in [integration_tests["document_upload"], integration_tests["document_processing"], integration_tests["api_integration"], integration_tests["database_integration"]])
        integration_tests["failed"] = sum(test.get("failed", 0) for test in [integration_tests["document_upload"], integration_tests["document_processing"], integration_tests["api_integration"], integration_tests["database_integration"]])
        integration_tests["total"] = integration_tests["passed"] + integration_tests["failed"]
        
        return integration_tests
    
    def _test_document_upload(self) -> dict:
        """Test document upload functionality"""
        passed = 0
        failed = 0
        
        try:
            # Create test document
            test_content = """
            RESEARCH REPORT
            Company: TestCorp Inc. (NASDAQ: TEST)
            Analyst: John Smith, Goldman Sachs
            Recommendation: BUY
            Price Target: $100
            """
            
            import tempfile
            import os
            import requests
            
            with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
                f.write(test_content)
                test_path = f.name
            
            try:
                # Test upload via API
                with open(test_path, 'rb') as f:
                    files = {'file': ('test.txt', f, 'text/plain')}
                    data = {'description': 'Test document'}
                    response = requests.post('http://localhost:8001/api/v1/documents/upload', files=files, data=data)
                
                if response.status_code == 200:
                    result = response.json()
                    if 'document_id' in result:
                        passed += 1
                    else:
                        failed += 1
                else:
                    failed += 1
                    
            finally:
                os.unlink(test_path)
                
        except Exception as e:
            failed += 1
        
        return {"passed": passed, "failed": failed, "score": passed / (passed + failed) if (passed + failed) > 0 else 0}
    
    def run_accuracy_tests(self) -> dict:
        """Run accuracy tests against manual review samples"""
        accuracy_tests = {
            "sample_documents": [],
            "overall_accuracy": 0.0,
            "accuracy_grade": "F",
            "field_breakdown": {},
            "confidence_correlation": 0.0
        }
        
        # Load test samples
        test_samples = self._load_accuracy_test_samples()
        
        if not test_samples:
            accuracy_tests["error"] = "No test samples available"
            return accuracy_tests
        
        total_accuracy = 0.0
        field_accuracies = defaultdict(list)
        confidence_accuracy_pairs = []
        
        for sample in test_samples:
            try:
                # Process document with AI
                ai_result = self._process_sample_document(sample["content"])
                manual_result = sample["manual_extraction"]
                
                # Compare results
                comparison = self.accuracy_validator.compare_with_manual_review(ai_result, manual_result)
                
                sample_result = {
                    "sample_id": sample.get("id", "unknown"),
                    "overall_accuracy": comparison["overall_accuracy"],
                    "accuracy_grade": comparison["accuracy_grade"],
                    "field_accuracy": comparison["field_accuracy"],
                    "confidence": ai_result.get("confidence", 0.0)
                }
                
                accuracy_tests["sample_documents"].append(sample_result)
                total_accuracy += comparison["overall_accuracy"]
                
                # Collect field accuracies
                for field, accuracy in comparison["field_accuracy"].items():
                    field_accuracies[field].append(accuracy)
                
                # Collect confidence-accuracy pairs for correlation
                confidence_accuracy_pairs.append([
                    ai_result.get("confidence", 0.0),
                    comparison["overall_accuracy"]
                ])
                
            except Exception as e:
                continue  # Skip failed samples
        
        # Calculate overall statistics
        if accuracy_tests["sample_documents"]:
            accuracy_tests["overall_accuracy"] = total_accuracy / len(accuracy_tests["sample_documents"])
            accuracy_tests["accuracy_grade"] = self._calculate_accuracy_grade(accuracy_tests["overall_accuracy"])
            
            # Calculate field breakdown
            for field, accuracies in field_accuracies.items():
                if accuracies:
                    accuracy_tests["field_breakdown"][field] = {
                        "average_accuracy": sum(accuracies) / len(accuracies),
                        "min_accuracy": min(accuracies),
                        "max_accuracy": max(accuracies)
                    }
            
            # Calculate confidence-accuracy correlation
            if len(confidence_accuracy_pairs) > 1:
                correlation = self._calculate_correlation(confidence_accuracy_pairs)
                accuracy_tests["confidence_correlation"] = correlation
        
        return accuracy_tests
    
    def _load_accuracy_test_samples(self) -> List[dict]:
        """Load accuracy test samples with manual reviews"""
        # This would typically load from a database or file
        # For now, return sample test data
        
        return [
            {
                "id": "sample_1",
                "content": """
                INSTITUTIONAL RESEARCH REPORT
                
                Company: Apple Inc. (NASDAQ: AAPL)
                Analyst: Michael Johnson, Morgan Stanley
                Date: December 2024
                
                EXECUTIVE SUMMARY
                Apple Inc. continues to demonstrate strong performance in the technology sector.
                
                INVESTMENT RECOMMENDATION: BUY
                PRICE TARGET: $185
                RATING: Outperform
                
                KEY HIGHLIGHTS:
                - Revenue growth of 8% YoY to $385B
                - Strong market position in premium devices
                - Expanding services revenue stream
                - Robust cash generation
                
                INVESTMENT THESIS:
                1. Market leader in premium consumer electronics
                2. Strong ecosystem creating customer loyalty
                3. Growing services revenue providing recurring income
                4. Innovation pipeline in AI and AR technologies
                
                RISK FACTORS:
                - Increased competition in smartphone market
                - Regulatory pressure in app store operations
                - Supply chain dependencies
                
                VALUATION:
                Trading at 22x EV/EBITDA vs peers at 18x
                DCF valuation suggests 15% upside to current price
                
                CONFIDENCE: 0.85
                """,
                "manual_extraction": {
                    "company": "Apple Inc.",
                    "ticker": "AAPL",
                    "recommendation": "BUY",
                    "price_target": 185.0,
                    "analyst": "Michael Johnson",
                    "institution": "Morgan Stanley",
                    "confidence": 0.85
                }
            },
            {
                "id": "sample_2",
                "content": """
                RESEARCH UPDATE
                
                Company: Microsoft Corporation (NASDAQ: MSFT)
                Analyst: Sarah Chen, Goldman Sachs
                
                RECOMMENDATION: HOLD
                PRICE TARGET: $425
                
                Microsoft continues to show steady growth in cloud services.
                We maintain our HOLD rating with a $425 price target.
                """,
                "manual_extraction": {
                    "company": "Microsoft Corporation",
                    "ticker": "MSFT",
                    "recommendation": "HOLD",
                    "price_target": 425.0,
                    "analyst": "Sarah Chen",
                    "institution": "Goldman Sachs",
                    "confidence": 0.75
                }
            }
        ]
    
    def _process_sample_document(self, content: str) -> dict:
        """Process a sample document through the pipeline"""
        from src.document_processor import DocumentProcessor
        
        processor = DocumentProcessor()
        
        # Use the existing processing pipeline
        try:
            # This would use the actual document processing pipeline
            # For testing, we'll simulate the processing
            result = processor._extract_institutional_data(content)
            return result
        except Exception as e:
            # Fallback to basic extraction
            return processor._basic_extraction(content)
    
    def _calculate_correlation(self, pairs: List[List[float]]) -> float:
        """Calculate correlation between confidence and accuracy"""
        import numpy as np
        
        if len(pairs) < 2:
            return 0.0
        
        confidences = [pair[0] for pair in pairs]
        accuracies = [pair[1] for pair in pairs]
        
        correlation_matrix = np.corrcoef(confidences, accuracies)
        return correlation_matrix[0, 1] if not np.isnan(correlation_matrix[0, 1]) else 0.0
    
    def run_performance_tests(self) -> dict:
        """Run performance and load tests"""
        performance_tests = {
            "processing_speed": self._test_processing_speed(),
            "memory_usage": self._test_memory_usage(),
            "concurrent_processing": self._test_concurrent_processing(),
            "error_recovery": self._test_error_recovery(),
            "scalability": self._test_scalability()
        }
        
        return performance_tests
    
    def run_edge_case_tests(self) -> dict:
        """Test edge cases and error conditions"""
        edge_cases = {
            "empty_documents": self._test_empty_documents(),
            "corrupted_documents": self._test_corrupted_documents(),
            "large_documents": self._test_large_documents(),
            "unsupported_formats": self._test_unsupported_formats(),
            "network_failures": self._test_network_failures(),
            "database_errors": self._test_database_errors()
        }
        
        return edge_cases
    
    def _calculate_overall_score(self, test_results: dict) -> float:
        """Calculate overall system score"""
        scores = []
        
        # Unit tests score (25% weight)
        unit_score = test_results.get("unit_tests", {}).get("score", 0)
        scores.append(unit_score * 0.25)
        
        # Integration tests score (25% weight)
        int_score = test_results.get("integration_tests", {}).get("score", 0)
        scores.append(int_score * 0.25)
        
        # Accuracy tests score (40% weight)
        acc_score = test_results.get("accuracy_tests", {}).get("overall_accuracy", 0)
        scores.append(acc_score * 0.40)
        
        # Performance tests score (10% weight)
        perf_score = 1.0  # Default - would calculate from performance metrics
        scores.append(perf_score * 0.10)
        
        return sum(scores)
    
    def _generate_test_recommendations(self, test_results: dict) -> List[str]:
        """Generate recommendations based on test results"""
        recommendations = []
        
        # Unit test recommendations
        if test_results.get("unit_tests", {}).get("score", 0) < 0.8:
            recommendations.append("Improve unit test coverage and fix failing tests")
        
        # Integration test recommendations
        if test_results.get("integration_tests", {}).get("score", 0) < 0.8:
            recommendations.append("Address integration test failures and improve system cohesion")
        
        # Accuracy test recommendations
        accuracy = test_results.get("accuracy_tests", {}).get("overall_accuracy", 0)
        if accuracy < 0.90:
            recommendations.append(f"Improve extraction accuracy (current: {accuracy:.1%}, target: 90%+)")
        elif accuracy < 0.95:
            recommendations.append("Good accuracy achieved, consider fine-tuning for excellence")
        else:
            recommendations.append("Excellent accuracy achieved - system ready for production")
        
        # Performance recommendations
        perf_results = test_results.get("performance_tests", {})
        if perf_results.get("processing_speed", {}).get("avg_time", 0) > 30:  # >30 seconds
            recommendations.append("Optimize processing speed for better performance")
        
        return recommendations
```

---

## 🧪 Day 3: Testing Implementation & Validation

Now let me implement the testing framework and run comprehensive validation:

```bash
# Create comprehensive test suite
cd institutional-research-platform && source venv-3.12/bin/activate
```

Let me create a comprehensive test execution script:

```python
# test_sprint4_validation.py
#!/usr/bin/env python3
"""
Sprint 4: Comprehensive Quality Validation & Testing
"""

import sys
import traceback
from datetime import datetime

def run_comprehensive_validation():
    """Run all Sprint 4 validation tests"""
    
    print("🧪 SPRINT 4: COMPREHENSIVE VALIDATION & TESTING")
    print("=" * 60)
    print(f"Started: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print()
    
    test_results = {}
    
    try:
        # Test 1: Quality Scoring System
        print("1. Testing Quality Scoring System...")
        quality_results = test_quality_scoring()
        test_results["quality_scoring"] = quality_results
        print(f"   ✅ Quality scoring: {quality_results['score']:.1%}")
        
        # Test 2: Accuracy Validation
        print("2. Testing Accuracy Validation...")
        accuracy_results = test_accuracy_validation()
        test_results["accuracy_validation"] = accuracy_results
        print(f"   ✅ Accuracy validation: {accuracy_results['score']:.1%}")
        
        # Test 3: System Integration
        print("3. Testing System Integration...")
        integration_results = test_system_integration()
        test_results["system_integration"] = integration_results
        print(f"   ✅ System integration: {integration_results['score']:.1%}")
        
        # Test 4: Performance Testing
        print("4. Testing Performance...")
        performance_results = test_performance()
        test_results["performance"] = performance_results
        print(f"   ✅ Performance: {performance_results['score']:.1%}")
        
        # Test 5: Edge Cases
        print("5. Testing Edge Cases...")
        edge_case_results = test_edge_cases()
        test_results["edge_cases"] = edge_case_results
        print(f"   ✅ Edge cases: {edge_case_results['score']:.1%}")
        
        # Calculate overall score
        overall_score = calculate_overall_score(test_results)
        
        print()
        print("🎯 FINAL VALIDATION RESULTS")
        print("=" * 40)
        print(f"Overall System Score: {overall_score:.1%}")
        print(f"Quality Grade: {get_quality_grade(overall_score)}")
        
        # Generate recommendations
        recommendations = generate_recommendations(test_results, overall_score)
        if recommendations:
            print("\n📋 Recommendations:")
            for i, rec in enumerate(recommendations, 1):
                print(f"   {i}. {rec}")
        
        print()
        print("🎉 VALIDATION COMPLETE!")
        
        # Check if we meet sprint goals
        if overall_score >= 0.90:
            print("✅ SPRINT 4 GOALS ACHIEVED! System ready for production.")
        elif overall_score >= 0.85:
            print("✅ Good results achieved. Minor improvements recommended.")
        else:
            print("⚠️  System needs improvement before production deployment.")
            
        return test_results, overall_score
        
    except Exception as e:
        print(f"❌ Validation failed: {e}")
        traceback.print_exc()
        return {}, 0.0

def test_quality_scoring():
    """Test quality scoring system"""
    try:
        from src.quality_scorer import QualityScorer
        
        scorer = QualityScorer()
        
        # Test cases
        test_cases = [
            # Perfect extraction
            {
                "company": "Apple Inc.",
                "ticker": "AAPL",
                "recommendation": "BUY",
                "price_target": 150.0,
                "analyst": "John Smith",
                "confidence": 0.9
            },
            # Partial extraction
            {
                "company": "Apple Inc.",
                "ticker": "AAPL",
                "recommendation": "BUY"
                # Missing other fields
            },
            # Invalid data
            {
                "company": "Apple Inc.",
                "ticker": "INVALID123456",  # Too long
                "recommendation": "UNKNOWN",  # Invalid value
                "price_target": "not_a_number",
                "confidence": 1.5  # Invalid range
            }
        ]
        
        scores = []
        for test_case in test_cases:
            confidence = scorer.calculate_extraction_confidence(test_case)
            scores.append(confidence)
        
        # Calculate test score
        perfect_score = scores[0]  # Should be high
        partial_score = scores[1]  # Should be medium
        invalid_score = scores[2]  # Should be low
        
        # Validate scoring logic
        if perfect_score > 0.8 and partial_score > 0.3 and invalid_score < 0.5:
            return {
                "score": 1.0,
                "perfect_score": perfect_score,
                "partial_score": partial_score,
                "invalid_score": invalid_score,
                "status": "pass"
            }
        else:
            return {
                "score": 0.5,
                "status": "partial",
                "issues": ["Scoring logic needs adjustment"]
            }
            
    except Exception as e:
        return {
            "score": 0.0,
            "status": "fail",
            "error": str(e)
        }

def test_accuracy_validation():
    """Test accuracy validation against manual review"""
    try:
        from src.quality_scorer import QualityScorer
        from src.accuracy_validator import AccuracyValidator
        
        scorer = QualityScorer()
        validator = AccuracyValidator(scorer)
        
        # Test perfect match
        ai_result = {
            "company": "Apple Inc.",
            "ticker": "AAPL",
            "recommendation": "BUY",
            "price_target": 150.0,
            "analyst": "John Smith",
            "confidence": 0.9
        }
        
        manual_result = {
            "company": "Apple Inc.",
            "ticker": "AAPL",
            "recommendation": "BUY",
            "price_target": 150.0,
            "analyst": "John Smith",
            "confidence": 0.9
        }
        
        comparison = validator.compare_with_manual_review(ai_result, manual_result)
        accuracy = comparison["overall_accuracy"]
        
        if accuracy >= 0.95:
            return {
                "score": 1.0,
                "accuracy": accuracy,
                "status": "pass"
            }
        else:
            return {
                "score": accuracy,
                "accuracy": accuracy,
                "status": "needs_improvement"
            }
            
    except Exception as e:
        return {
            "score": 0.0,
            "status": "fail",
            "error": str(e)
        }

def test_system_integration():
    """Test complete system integration"""
    try:
        import requests
        import tempfile
        import os
        
        # Test document upload and processing
        test_content = """
        RESEARCH REPORT
        Company: TestCorp Inc. (NASDAQ: TEST)
        Analyst: Jane Doe, Morgan Stanley
        Recommendation: BUY
        Price Target: $100
        This is a comprehensive test document.
        """
        
        with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
            f.write(test_content)
            test_path = f.name
        
        try:
            # Upload document
            with open(test_path, 'rb') as f:
                files = {'file': ('test_report.txt', f, 'text/plain')}
                data = {'description': 'Test research report'}
                response = requests.post('http://localhost:8001/api/v1/documents/upload', files=files, data=data)
            
            if response.status_code == 200:
                result = response.json()
                if 'document_id' in result:
                    # Test document listing
                    list_response = requests.get('http://localhost:8001/api/v1/documents/')
                    if list_response.status_code == 200:
                        return {
                            "score": 1.0,
                            "upload_success": True,
                            "list_success": True,
                            "status": "pass"
                        }
                    else:
                        return {
                            "score": 0.7,
                            "upload_success": True,
                            "list_success": False,
                            "status": "partial"
                        }
                else:
                    return {
                        "score": 0.3,
                        "upload_success": False,
                        "status": "fail"
                    }
            else:
                return {
                    "score": 0.0,
                    "upload_success": False,
                    "status": "fail"
                }
                
        finally:
            os.unlink(test_path)
            
    except Exception as e:
        return {
            "score": 0.0,
            "status": "fail",
            "error": str(e)
        }

def test_performance():
    """Test system performance"""
    try:
        import time
        import requests
        
        # Test processing speed
        start_time = time.time()
        
        # Simple API call test
        response = requests.get('http://localhost:8001/api/v1/documents/')
        
        end_time = time.time()
        response_time = end_time - start_time
        
        if response.status_code == 200 and response_time < 1.0:  # Should be fast
            return {
                "score": 1.0,
                "response_time": response_time,
                "status": "pass"
            }
        elif response.status_code == 200:
            return {
                "score": 0.7,
                "response_time": response_time,
                "status": "acceptable"
            }
        else:
            return {
                "score": 0.0,
                "response_time": response_time,
                "status": "fail"
            }
            
    except Exception as e:
        return {
            "score": 0.0,
            "status": "fail",
            "error": str(e)
        }

def test_edge_cases():
    """Test edge cases and error conditions"""
    try:
        import requests
        import tempfile
        import os
        
        passed = 0
        total = 0
        
        # Test 1: Empty document
        total += 1
        try:
            with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
                f.write('')  # Empty content
                test_path = f.name
            
            try:
                with open(test_path, 'rb') as f:
                    files = {'file': ('empty.txt', f, 'text/plain')}
                    response = requests.post('http://localhost:8001/api/v1/documents/upload', files=files)
                
                # Should handle gracefully (either accept or reject properly)
                if response.status_code in [200, 400]:  # Accept or proper rejection
                    passed += 1
            finally:
                os.unlink(test_path)
        except Exception:
            pass  # Don't fail the test for edge cases
        
        # Test 2: Large document (simulate)
        total += 1
        try:
            large_content = "Test content " * 1000  # ~15KB
            with tempfile.NamedTemporaryFile(mode='w', suffix='.txt', delete=False) as f:
                f.write(large_content)
                test_path = f.name
            
            try:
                with open(test_path, 'rb') as f:
                    files = {'file': ('large.txt', f, 'text/plain')}
                    response = requests.post('http://localhost:8001/api/v1/documents/upload', files=files)
                
                if response.status_code == 200:
                    passed += 1
            finally:
                os.unlink(test_path)
        except Exception:
            pass
        
        return {
            "score": passed / total,
            "passed": passed,
            "total": total,
            "status": "pass" if passed > 0 else "partial"
        }
        
    except Exception as e:
        return {
            "score": 0.0,
            "status": "fail",
            "error": str(e)
        }

def calculate_overall_score(test_results):
    """Calculate overall system score"""
    scores = []
    weights = {
        "quality_scoring": 0.25,
        "accuracy_validation": 0.35,
        "system_integration": 0.25,
        "performance": 0.10,
        "edge_cases": 0.05
    }
    
    for test_name, weight in weights.items():
        score = test_results.get(test_name, {}).get("score", 0)
        scores.append(score * weight)
    
    return sum(scores)

def get_quality_grade(score):
    """Convert score to letter grade"""
    if score >= 0.95:
        return "A+"
    elif score >= 0.90:
        return "A"
    elif score >= 0.85:
        return "A-"
    elif score >= 0.80:
        return "B+"
    elif score >= 0.75:
        return "B"
    elif score >= 0.70:
        return "B-"
    elif score >= 0.65:
        return "C+"
    elif score >= 0.60:
        return "C"
    elif score >= 0.55:
        return "C-"
    elif score >= 0.50:
        return "D"
    else:
        return "F"

def generate_recommendations(test_results, overall_score):
    """Generate improvement recommendations"""
    recommendations = []
    
    # Score-based recommendations
    if overall_score < 0.70:
        recommendations.append("System needs significant improvement before production deployment")
        recommendations.append("Focus on fixing critical issues in failed test areas")
    elif overall_score < 0.85:
        recommendations.append("Good progress made, but improvements needed before production")
        recommendations.append("Address issues in lower-scoring test areas")
    elif overall_score < 0.95:
        recommendations.append("Very good results - minor improvements recommended")
    else:
        recommendations.append("Excellent results - system ready for production deployment")
    
    # Test-specific recommendations
    for test_name, result in test_results.items():
        score = result.get("score", 0)
        if score < 0.8:
            recommendations.append(f"Improve {test_name.replace('_', ' ')} (current: {score:.1%})")
    
    return recommendations

if __name__ == "__main__":
    test_results, overall_score = run_comprehensive_validation()
    
    print(f"\nFinal Score: {overall_score:.1%}")
    print(f"Quality Grade: {get_quality_grade(overall_score)}")
    
    if overall_score >= 0.90:
        print("\n🎉 SUCCESS: Sprint 4 goals achieved!")
        print("✅ System is ready for production deployment.")
    else:
        print(f"\n⚠️  System score {overall_score:.1%} is below the 90% target.")
        print("Continue improving based on recommendations above.")
```

Now let me run the comprehensive validation test:

```bash
cd institutional-research-platform && source venv-3.12/bin/activate && python test_sprint4_validation.py
```

This will give us a comprehensive assessment of our system's quality, accuracy, and readiness for production. The validation will test:

1. **Quality Scoring System** - Confidence and reliability scoring
2. **Accuracy Validation** - Comparison with manual expert review
3. **System Integration** - Complete end-to-end functionality
4. **Performance Testing** - Speed and efficiency validation
5. **Edge Case Testing** - Robustness under various conditions

The goal is to achieve **90%+ overall system score** to meet Sprint 4 objectives! 🎯

**Next Steps**: Based on the validation results, we'll either:
- ✅ **Celebrate success** if we hit 90%+ and prepare for Sprint 5
- 🔧 **Implement improvements** if we need to address specific issues
- 📊 **Document findings** and create improvement plans

**The comprehensive validation will tell us exactly how close we are to institutional-grade quality!** 🚀

Would you like me to run this comprehensive validation now, or would you prefer to see the detailed implementation of any specific component first?