"""
AI-Powered Cyber Insurance Premium Calculator
Uses Claude AI to analyze Tenable scan PDFs and calculate insurance premiums
"""

import anthropic
import base64
import json
import os
import sys
import argparse
from datetime import datetime

class CyberInsuranceAnalyzer:
    """Analyze vulnerability scans and calculate cyber insurance premiums using AI"""
    
    # Premium pricing model
    PRICING_MODEL = {
        'base_premium': 1000,
        'critical_vuln_cost': 500,  # Per critical vulnerability
        'high_vuln_cost': 200,      # Per high vulnerability
        'medium_vuln_cost': 50,     # Per medium vulnerability
        'low_vuln_cost': 10,        # Per low vulnerability
        'risk_multipliers': {
            'internet_facing': 2.0,
            'unpatched_critical': 1.5,
            'no_mfa': 1.3,
            'outdated_systems': 1.2
        }
    }
    
    def __init__(self, api_key=None):
        """
        Initialize Claude AI client
        
        Args:
            api_key: Anthropic API key (or from env CLAUDE_API_KEY)
        """
        self.api_key = api_key or os.environ.get('CLAUDE_API_KEY')
        
        if not self.api_key:
            raise ValueError("Claude API key not found. Set CLAUDE_API_KEY environment variable.")
        
        self.client = anthropic.Anthropic(api_key=self.api_key)
    
    def analyze_scan_pdf(self, pdf_path):
        """
        Analyze Tenable PDF scan and calculate insurance premium
        
        Args:
            pdf_path: Path to the Tenable PDF scan report
            
        Returns:
            Dictionary containing premium assessment
        """
        print(f"\n[*] Reading PDF: {pdf_path}")
        
        # Verify file exists
        if not os.path.exists(pdf_path):
            raise FileNotFoundError(f"PDF file not found: {pdf_path}")
        
        # Read and encode PDF
        with open(pdf_path, 'rb') as f:
            pdf_data = base64.standard_b64encode(f.read()).decode('utf-8')
        
        print(f"[*] PDF encoded ({len(pdf_data)} bytes)")
        print("[*] Sending to Claude AI for analysis...")
        
        # Create analysis prompt
        prompt = self._create_analysis_prompt()
        
        try:
            # Call Claude API
            message = self.client.messages.create(
                model="claude-sonnet-4-20250514",
                max_tokens=4000,
                messages=[{
                    "role": "user",
                    "content": [
                        {
                            "type": "document",
                            "source": {
                                "type": "base64",
                                "media_type": "application/pdf",
                                "data": pdf_data
                            }
                        },
                        {
                            "type": "text",
                            "text": prompt
                        }
                    ]
                }]
            )
            
            print("[+] Analysis complete!")
            
            # Extract and parse response
            response_text = message.content[0].text
            assessment = self._parse_response(response_text)
            
            # Add metadata
            assessment['analysis_metadata'] = {
                'analyzed_at': datetime.now().isoformat(),
                'pdf_source': pdf_path,
                'model_used': 'claude-sonnet-4-20250514',
                'pricing_model': self.PRICING_MODEL
            }
            
            return assessment
            
        except Exception as e:
            print(f"[!] Error during analysis: {e}")
            raise
    
    def _create_analysis_prompt(self):
        """Create the prompt for Claude AI analysis"""
        return f"""You are an expert cyber insurance underwriter analyzing a Tenable vulnerability scan report.

**Your Task:**
Analyze this vulnerability scan PDF and calculate a monthly cyber insurance premium based on the risk profile.

**Pricing Model:**
- Base Premium: ${self.PRICING_MODEL['base_premium']}/month (for basic coverage)
- Critical vulnerabilities (CVSS 9.0-10.0): +${self.PRICING_MODEL['critical_vuln_cost']} each/month
- High vulnerabilities (CVSS 7.0-8.9): +${self.PRICING_MODEL['high_vuln_cost']} each/month
- Medium vulnerabilities (CVSS 4.0-6.9): +${self.PRICING_MODEL['medium_vuln_cost']} each/month
- Low vulnerabilities (CVSS 0.1-3.9): +${self.PRICING_MODEL['low_vuln_cost']} each/month

**Risk Multipliers (applied to total):**
- Internet-facing assets: {self.PRICING_MODEL['risk_multipliers']['internet_facing']}x
- Unpatched critical systems (>30 days): {self.PRICING_MODEL['risk_multipliers']['unpatched_critical']}x
- No MFA detected: {self.PRICING_MODEL['risk_multipliers']['no_mfa']}x
- Outdated OS/Software: {self.PRICING_MODEL['risk_multipliers']['outdated_systems']}x

**Instructions:**
1. Count vulnerabilities by severity (Critical, High, Medium, Low)
2. Identify risk factors present
3. Calculate premium using the model above
4. List top 5 most critical vulnerabilities
5. Provide remediation priorities
6. Make insurability decision (APPROVED, CONDITIONAL, or DECLINED)

**CRITICAL: Return ONLY valid JSON in this exact format:**

{{
  "scan_summary": {{
    "scan_date": "YYYY-MM-DD",
    "assets_scanned": 0,
    "total_vulnerabilities": 0,
    "scan_duration": "X hours"
  }},
  "vulnerability_breakdown": {{
    "critical": 0,
    "high": 0,
    "medium": 0,
    "low": 0,
    "info": 0
  }},
  "premium_calculation": {{
    "base_premium": {self.PRICING_MODEL['base_premium']},
    "critical_cost": 0,
    "high_cost": 0,
    "medium_cost": 0,
    "low_cost": 0,
    "subtotal_before_multipliers": 0,
    "risk_multiplier": 1.0,
    "total_monthly_premium": 0,
    "annual_premium": 0
  }},
  "risk_factors": [
    "List of identified risk factors"
  ],
  "top_vulnerabilities": [
    {{
      "name": "Vulnerability name",
      "severity": "Critical/High/Medium/Low",
      "cvss_score": 0.0,
      "affected_hosts": 0,
      "description": "Brief description",
      "remediation": "How to fix"
    }}
  ],
  "remediation_priority": [
    "Priority 1: Description",
    "Priority 2: Description",
    "Priority 3: Description"
  ],
  "insurability_decision": "APPROVED|CONDITIONAL|DECLINED",
  "underwriting_notes": "Detailed explanation of decision and conditions",
  "estimated_breach_cost": 0,
  "coverage_recommendation": "Recommended coverage amount"
}}

Do NOT include markdown code blocks or any text outside the JSON.
"""
    
    def _parse_response(self, response_text):
        """Parse and validate Claude's JSON response"""
        # Remove markdown code blocks if present
        if "```json" in response_text:
            response_text = response_text.split("```json")[1].split("```")[0].strip()
        elif "```" in response_text:
            response_text = response_text.split("```")[1].split("```")[0].strip()
        
        response_text = response_text.strip()
        
        try:
            assessment = json.loads(response_text)
            return assessment
        except json.JSONDecodeError as e:
            print(f"[!] Failed to parse JSON response: {e}")
            print(f"[!] Raw response: {response_text[:500]}...")
            raise
    
    def save_assessment(self, assessment, output_path='reports/premium_assessment.json'):
        """Save assessment to JSON file"""
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        
        with open(output_path, 'w') as f:
            json.dump(assessment, f, indent=2)
        
        print(f"[+] Assessment saved: {output_path}")
    
    def print_summary(self, assessment):
        """Print a formatted summary of the assessment"""
        print("\n" + "="*70)
        print("CYBER INSURANCE PREMIUM ASSESSMENT SUMMARY")
        print("="*70)
        
        # Scan info
        scan = assessment['scan_summary']
        print(f"\nScan Date: {scan['scan_date']}")
        print(f"Assets Scanned: {scan['assets_scanned']}")
        print(f"Total Vulnerabilities: {scan['total_vulnerabilities']}")
        
        # Vulnerability breakdown
        vulns = assessment['vulnerability_breakdown']
        print(f"\nVulnerability Breakdown:")
        print(f"  Critical: {vulns['critical']}")
        print(f"  High:     {vulns['high']}")
        print(f"  Medium:   {vulns['medium']}")
        print(f"  Low:      {vulns['low']}")
        
        # Premium calculation
        premium = assessment['premium_calculation']
        print(f"\nPremium Calculation:")
        print(f"  Base Premium:        ${premium['base_premium']:,}")
        print(f"  Critical Vulns Cost: ${premium['critical_cost']:,}")
        print(f"  High Vulns Cost:     ${premium['high_cost']:,}")
        print(f"  Medium Vulns Cost:   ${premium['medium_cost']:,}")
        print(f"  Low Vulns Cost:      ${premium['low_cost']:,}")
        print(f"  Subtotal:            ${premium['subtotal_before_multipliers']:,}")
        print(f"  Risk Multiplier:     {premium['risk_multiplier']}x")
        print(f"  ------------------------")
        print(f"  MONTHLY PREMIUM:     ${premium['total_monthly_premium']:,}")
        print(f"  ANNUAL PREMIUM:      ${premium['annual_premium']:,}")
        
        # Decision
        decision = assessment['insurability_decision']
        print(f"\nInsurability Decision: {decision}")
        print(f"Notes: {assessment['underwriting_notes'][:200]}...")
        
        # Top vulnerabilities
        print(f"\nTop 3 Critical Vulnerabilities:")
        for i, vuln in enumerate(assessment['top_vulnerabilities'][:3], 1):
            print(f"  {i}. {vuln['name']} (CVSS: {vuln['cvss_score']})")
        
        print("\n" + "="*70 + "\n")


def main():
    """Main execution function"""
    parser = argparse.ArgumentParser(
        description='AI-Powered Cyber Insurance Premium Calculator',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Analyze a Tenable PDF scan
  python claude_analyzer.py --pdf reports/latest_scan.pdf
  
  # Analyze and save to custom location
  python claude_analyzer.py --pdf scan.pdf --output custom_assessment.json

Environment Variables Required:
  CLAUDE_API_KEY    Your Anthropic Claude API key
        """
    )
    
    parser.add_argument('--pdf', required=True, help='Path to Tenable PDF scan report')
    parser.add_argument('--output', default='reports/premium_assessment.json', 
                       help='Output path for assessment JSON (default: reports/premium_assessment.json)')
    
    args = parser.parse_args()
    
    # Initialize analyzer
    try:
        analyzer = CyberInsuranceAnalyzer()
    except ValueError as e:
        print(f"[!] Error: {e}")
        print("\nPlease set environment variable:")
        print("  export CLAUDE_API_KEY='your_api_key'")
        sys.exit(1)
    
    # Analyze scan
    try:
        assessment = analyzer.analyze_scan_pdf(args.pdf)
        analyzer.save_assessment(assessment, args.output)
        analyzer.print_summary(assessment)
        
        # Exit with code based on insurability
        decision = assessment['insurability_decision']
        if decision == 'DECLINED':
            sys.exit(2)  # Declined
        elif decision == 'CONDITIONAL':
            sys.exit(1)  # Conditional approval
        else:
            sys.exit(0)  # Approved
            
    except Exception as e:
        print(f"[!] Analysis failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
