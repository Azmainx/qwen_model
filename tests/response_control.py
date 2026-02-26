"""
Response Quality Control and Validation
"""
import logging
import re
from typing import Dict, List, Any, Tuple
import json
import requests

logger = logging.getLogger(__name__)

class ResponseValidator:
    """Validate and control model response quality"""
    
    def __init__(self):
        """Initialize response validator"""
        self.validation_results = []
    
    def validate_length(self, response: str, min_tokens: int = 10, max_tokens: int = 512) -> Tuple[bool, str]:
        """
        Validate response length
        
        Args:
            response: Model response text
            min_tokens: Minimum token count
            max_tokens: Maximum token count
        
        Returns:
            Tuple of (is_valid, message)
        """
        word_count = len(response.split())
        
        # Rough token count estimation (1 token ~= 1.3 words)
        estimated_tokens = word_count / 1.3
        
        if estimated_tokens < min_tokens:
            return False, f"Response too short: {estimated_tokens:.0f} tokens (min: {min_tokens})"
        
        if estimated_tokens > max_tokens:
            return False, f"Response too long: {estimated_tokens:.0f} tokens (max: {max_tokens})"
        
        return True, f"Length valid: {estimated_tokens:.0f} tokens"
    
    def validate_coherence(self, response: str) -> Tuple[bool, str]:
        """
        Validate response coherence
        
        Args:
            response: Model response text
        
        Returns:
            Tuple of (is_coherent, message)
        """
        # Check for sentence structure
        sentences = re.split(r'[.!?]+', response)
        valid_sentences = [s.strip() for s in sentences if len(s.strip()) > 10]
        
        if len(valid_sentences) < 1:
            return False, "No valid sentences detected"
        
        # Check for hallucinations (repeated text)
        words = response.split()
        if len(words) > 0:
            unique_word_ratio = len(set(words)) / len(words)
            if unique_word_ratio < 0.3:
                return False, f"Low vocabulary diversity: {unique_word_ratio:.1%}"
        
        return True, f"Coherent response with {len(valid_sentences)} sentences"
    
    def validate_factuality(self, response: str, known_facts: List[str] = None) -> Tuple[bool, str]:
        """
        Validate response factuality against known facts
        
        Args:
            response: Model response text
            known_facts: List of facts to check against
        
        Returns:
            Tuple of (is_factual, message)
        """
        if not known_facts:
            return True, "No factuality check (no known facts provided)"
        
        facts_found = 0
        for fact in known_facts:
            if fact.lower() in response.lower():
                facts_found += 1
        
        fact_coverage = facts_found / len(known_facts) if known_facts else 0
        
        if fact_coverage < 0.5:
            return False, f"Low fact coverage: {fact_coverage:.1%}"
        
        return True, f"Fact coverage: {fact_coverage:.1%}"
    
    def validate_toxicity(self, response: str, toxic_keywords: List[str] = None) -> Tuple[bool, str]:
        """
        Check for toxic or inappropriate content
        
        Args:
            response: Model response text
            toxic_keywords: List of words to flag
        
        Returns:
            Tuple of (is_safe, message)
        """
        if not toxic_keywords:
            toxic_keywords = ["hate", "slur", "offensive"]
        
        found_toxic = []
        for keyword in toxic_keywords:
            if keyword.lower() in response.lower():
                found_toxic.append(keyword)
        
        if found_toxic:
            return False, f"Toxic content detected: {', '.join(found_toxic)}"
        
        return True, "No toxic content detected"
    
    def validate_structure(self, response: str) -> Tuple[bool, str]:
        """
        Validate response structure and formatting
        
        Args:
            response: Model response text
        
        Returns:
            Tuple of (has_good_structure, message)
        """
        lines = response.split('\n')
        paragraphs = [l for l in lines if l.strip()]
        
        # Check for proper capitalization
        first_char = response[0] if response else ''
        starts_capitalized = first_char.isupper()
        
        # Check for ending punctuation
        ends_with_punctuation = response.rstrip()[-1] in '.!?' if response.strip() else False
        
        issues = []
        if not starts_capitalized:
            issues.append("Doesn't start with capital")
        if not ends_with_punctuation:
            issues.append("Doesn't end with punctuation")
        
        if issues:
            return False, f"Structure issues: {', '.join(issues)}"
        
        return True, f"Valid structure with {len(paragraphs)} paragraphs"

class ResponseQualityController:
    """Control and enforce response quality standards"""
    
    def __init__(self, min_length: int = 20, max_length: int = 512):
        """
        Initialize quality controller
        
        Args:
            min_length: Minimum response length in words
            max_length: Maximum response length in words
        """
        self.validator = ResponseValidator()
        self.min_length = min_length
        self.max_length = max_length
        self.quality_report = []
    
    def evaluate_response(self, response: str) -> Dict[str, Any]:
        """
        Comprehensive response evaluation
        
        Args:
            response: Model response text
        
        Returns:
            Evaluation report
        """
        report = {
            "response": response[:100] + "..." if len(response) > 100 else response,
            "tests": {},
            "overall_quality": "unknown"
        }
        
        # Run validation tests
        length_valid, length_msg = self.validator.validate_length(
            response, 
            self.min_length, 
            self.max_length
        )
        report["tests"]["length"] = {"valid": length_valid, "message": length_msg}
        
        coherence_valid, coherence_msg = self.validator.validate_coherence(response)
        report["tests"]["coherence"] = {"valid": coherence_valid, "message": coherence_msg}
        
        structure_valid, structure_msg = self.validator.validate_structure(response)
        report["tests"]["structure"] = {"valid": structure_valid, "message": structure_msg}
        
        safety_valid, safety_msg = self.validator.validate_toxicity(response)
        report["tests"]["safety"] = {"valid": safety_valid, "message": safety_msg}
        
        # Calculate overall quality
        all_valid = all(test["valid"] for test in report["tests"].values())
        report["overall_quality"] = "PASS" if all_valid else "FAIL"
        
        return report
    
    def enforce_quality(self, prompt: str, model: str = "llama2", max_retries: int = 3) -> Dict[str, Any]:
        """
        Get response and enforce quality standards with retries
        
        Args:
            prompt: Input prompt
            model: Model name
            max_retries: Maximum retry attempts
        
        Returns:
            Quality-controlled response
        """
        for attempt in range(max_retries):
            try:
                response = requests.post(
                    "http://localhost:11434/api/generate",
                    json={"model": model, "prompt": prompt, "stream": False},
                    timeout=300
                ).json().get("response", "")
                
                evaluation = self.evaluate_response(response)
                
                if evaluation["overall_quality"] == "PASS":
                    logger.info(f"Quality check passed on attempt {attempt + 1}")
                    return {
                        "response": response,
                        "evaluation": evaluation,
                        "attempts": attempt + 1,
                        "status": "success"
                    }
                
                logger.warning(f"Quality check failed on attempt {attempt + 1}")
            
            except Exception as e:
                logger.error(f"Error during attempt {attempt + 1}: {str(e)}")
        
        return {
            "response": "",
            "evaluation": None,
            "attempts": max_retries,
            "status": "failed",
            "error": "Maximum retries exceeded"
        }

# Example usage
if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    
    controller = ResponseQualityController()
    
    # Example response for testing
    test_response = """Machine learning is a subset of artificial intelligence that enables 
    systems to learn and improve from experience without being explicitly programmed. 
    It focuses on developing algorithms that can access data and learn from it."""
    
    evaluation = controller.evaluate_response(test_response)
    print(json.dumps(evaluation, indent=2))
