#!/usr/bin/env python3
"""Complete test with Gemini - analyze all sample findings."""

import sys
import json
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent / 'src'))

def run_complete_analysis():
    """Run complete analysis on all sample findings."""
    from validator.verifier import VulnerabilityVerifier
    from validator.severity_scorer import SeverityScorer
    from reporter.json_reporter import JSONReporter
    from utils.file_utils import load_json_file
    
    print("Running complete vulnerability analysis with Gemini...\n")
    
    # Load all findings
    findings_file = Path(__file__).parent / 'sample' / 'findings.json'
    findings = load_json_file(findings_file)
    
    print(f"Loaded {len(findings)} findings to analyze")
    
    # Initialize components
    verifier = VulnerabilityVerifier(ai_provider="gemini")
    scorer = SeverityScorer()
    source_path = Path(__file__).parent / 'sample'
    
    results = []
    
    # Analyze each finding
    for i, finding in enumerate(findings, 1):
        print(f"\n[{i}/{len(findings)}] Analyzing {finding['id']}: {finding['type']}")
        print(f"   File: {finding['file']} line {finding['line']}")
        
        try:
            # Verify with AI
            result = verifier.verify_finding(finding, source_path)
            
            if result.get('verification_status') == 'completed':
                # Calculate severity
                severity = scorer.calculate_severity(result)
                result['severity'] = severity
                
                print(f"   Result: {'VULNERABLE' if result['is_vulnerable'] else 'SAFE'}")
                print(f"   Confidence: {result['confidence']:.2f}")
                print(f"   Severity: {severity['severity_level'].upper()}")
                
            else:
                print(f"   ERROR: {result.get('error', 'Unknown error')}")
            
            results.append(result)
            
        except Exception as e:
            print(f"   ERROR: {e}")
            results.append({
                'finding_id': finding.get('id', 'unknown'),
                'verification_status': 'error',
                'error': str(e)
            })
    
    # Generate report
    output_file = Path(__file__).parent / 'gemini_analysis_report.json'
    reporter = JSONReporter()
    reporter.generate_report(results, output_file)
    
    print(f"\n[SUCCESS] Analysis complete! Report saved to: {output_file}")
    
    # Summary
    completed = [r for r in results if r.get('verification_status') == 'completed']
    vulnerable = [r for r in completed if r.get('is_vulnerable')]
    
    print(f"\nSUMMARY:")
    print(f"  Total findings: {len(findings)}")
    print(f"  Successfully analyzed: {len(completed)}")
    print(f"  Identified as vulnerable: {len(vulnerable)}")
    print(f"  False positives: {len(completed) - len(vulnerable)}")
    
    if len(completed) > 0:
        accuracy = len(vulnerable) / len(completed) * 100
        print(f"  Detection rate: {accuracy:.1f}%")

def main():
    """Run complete test."""
    print("AI AppSec Triage - Complete Analysis with Gemini\n")
    
    try:
        run_complete_analysis()
    except Exception as e:
        print(f"\n[ERROR] Complete analysis failed: {e}")
        print("\nTroubleshooting:")
        print("1. Ensure GEMINI_API_KEY is set in .env file")
        print("2. Check internet connection")
        print("3. Verify google-generativeai is installed")

if __name__ == '__main__':
    main()