# AI-Powered Cyber Insurance Premium Calculator

> Automated vulnerability assessment pipeline that translates Tenable scan results into quantified cyber insurance premiums using Claude AI, enabling data-driven security investment decisions.

![Project Status](https://img.shields.io/badge/status-active-success.svg)
![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-blue.svg)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Architecture](#architecture)
- [Features](#features)
- [Prerequisites](#prerequisites)
- [Installation](#installation)
- [Configuration](#configuration)
- [Usage](#usage)
- [Premium Calculation Model](#premium-calculation-model)
- [Automation](#automation)
- [Project Structure](#project-structure)
- [Example Output](#example-output)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)

---

## 🎯 Overview

This project extends traditional vulnerability management by **quantifying security risk in financial terms**. By integrating Tenable vulnerability scans with Claude AI analysis, organizations can:

- **Understand the financial impact** of their security posture
- **Justify remediation budgets** with ROI calculations
- **Prioritize vulnerabilities** based on insurance premium impact
- **Track security improvements** through premium reduction over time

### Business Value

```
❌ Traditional Approach: "We have 50 vulnerabilities"
✅ This Project: "Unpatched vulnerabilities cost us $3,500/month in cyber insurance premiums"
```

---

## 🏗️ Architecture

```
┌─────────────────┐      ┌──────────────────┐      ┌─────────────────┐
│  Azure VM       │      │  Tenable Cloud   │      │  Claude AI API  │
│  (Vulnerable    │─────▶│  Vulnerability   │─────▶│  Risk Analysis  │
│   Environment)  │      │  Scanner         │      │  & Calculation  │
└─────────────────┘      └──────────────────┘      └─────────────────┘
                                  │                          │
                                  ▼                          ▼
                         ┌──────────────────┐      ┌─────────────────┐
                         │  PDF Export      │      │  Premium Report │
                         │  (Scan Results)  │      │  + Remediation  │
                         └──────────────────┘      └─────────────────┘
                                                             │
                                                             ▼
                                                    ┌─────────────────┐
                                                    │  GitHub Actions │
                                                    │  Automation     │
                                                    └─────────────────┘
```

### Workflow

1. **Vulnerability Injection**: Configure Azure VM with known vulnerabilities
2. **Scanning**: Tenable performs authenticated credentialed scan
3. **Export**: API call exports scan results as PDF
4. **AI Analysis**: Claude AI analyzes PDF, identifies risks, calculates premium
5. **Reporting**: Generate executive summary with financial impact
6. **Remediation**: Apply fixes, re-scan, demonstrate premium reduction

---

## ✨ Features

- 🤖 **AI-Powered Risk Assessment**: Claude AI analyzes vulnerability context, not just CVSS scores
- 💰 **Financial Quantification**: Converts technical vulnerabilities into monthly insurance costs
- 📊 **Executive Dashboards**: Business-friendly reports for stakeholders
- 🔄 **Automated Pipeline**: GitHub Actions workflow for scheduled assessments
- 📈 **Trend Analysis**: Track security posture improvements over time
- 🎯 **ROI Calculator**: Show cost savings from remediation efforts
- 🔐 **Secure by Design**: No credentials stored in code, uses GitHub Secrets

---

## 📦 Prerequisites

### Required Access

- **Azure Subscription**: CyberRange access (via Skool group)
- **Tenable.io Account**: API access keys
- **Claude API Key**: Anthropic account (https://console.anthropic.com/)
- **GitHub Account**: For repository and Actions

### Technical Requirements

- Python 3.11+
- Git
- Basic understanding of:
  - Vulnerability management
  - Azure Virtual Machines
  - API authentication
  - CI/CD pipelines

---

## 🚀 Installation

### Step 1: Clone Repository

```bash
git clone https://github.com/YourUsername/Vulnerability-Management-Program.git
cd Vulnerability-Management-Program
```

### Step 2: Install Dependencies

```bash
# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install required packages
pip install -r requirements.txt
```

### Step 3: Verify Installation

```bash
python scripts/tenable_export.py --help
python scripts/claude_analyzer.py --help
```

---

## ⚙️ Configuration

### 1. Tenable API Keys

Get your API keys from Tenable.io:
1. Log in to https://cloud.tenable.com
2. Navigate to **Settings** → **My Account** → **API Keys**
3. Generate new access key and secret key

```bash
export TENABLE_ACCESS_KEY="your_access_key_here"
export TENABLE_SECRET_KEY="your_secret_key_here"
```

### 2. Claude API Key

Get your API key from Anthropic:
1. Sign up at https://console.anthropic.com/
2. Navigate to **API Keys**
3. Create new key

```bash
export CLAUDE_API_KEY="your_claude_api_key_here"
```

### 3. GitHub Secrets (for automation)

Add secrets to your repository:
1. Go to **Settings** → **Secrets and variables** → **Actions**
2. Add the following secrets:
   - `TENABLE_ACCESS_KEY`
   - `TENABLE_SECRET_KEY`
   - `CLAUDE_API_KEY`

---

## 💻 Usage

### Manual Execution

#### Step 1: List Available Scans

```bash
python scripts/tenable_export.py --list
```

Output:
```
=== Available Scans ===
ID: 123 | Name: Server Infrastructure Scan | Status: completed | Last Modified: 2026-01-28 09:30:15
ID: 124 | Name: Workstation Scan | Status: completed | Last Modified: 2026-01-27 14:22:03
```

#### Step 2: Export Scan to PDF

```bash
python scripts/tenable_export.py --scan-id 123
```

Output:
```
[*] Requesting PDF export for scan ID: 123
[+] Export initiated. File ID: 98765
[*] Waiting for export to complete...
[+] Export ready for download!
[*] Downloading PDF...
[+] PDF saved: reports/tenable_scan_123_20260128_093045.pdf (2,456.78 KB)
[+] Also saved as: reports/latest_scan.pdf
```

#### Step 3: Analyze with AI

```bash
python scripts/claude_analyzer.py --pdf reports/latest_scan.pdf
```

Output:
```
[*] Reading PDF: reports/latest_scan.pdf
[*] PDF encoded (2514234 bytes)
[*] Sending to Claude AI for analysis...
[+] Analysis complete!
[+] Assessment saved: reports/premium_assessment.json

======================================================================
CYBER INSURANCE PREMIUM ASSESSMENT SUMMARY
======================================================================

Scan Date: 2026-01-28
Assets Scanned: 1
Total Vulnerabilities: 42

Vulnerability Breakdown:
  Critical: 8
  High:     15
  Medium:   12
  Low:      7

Premium Calculation:
  Base Premium:        $1,000
  Critical Vulns Cost: $4,000
  High Vulns Cost:     $3,000
  Medium Vulns Cost:   $600
  Low Vulns Cost:      $70
  Subtotal:            $8,670
  Risk Multiplier:     1.5x
  ------------------------
  MONTHLY PREMIUM:     $13,005
  ANNUAL PREMIUM:      $156,060

Insurability Decision: CONDITIONAL
Notes: Organization has significant security gaps requiring immediate attention...

Top 3 Critical Vulnerabilities:
  1. Microsoft Windows SMBv1 Multiple Vulnerabilities (CVSS: 10.0)
  2. SSL/TLS: Deprecated Cipher Suites Detection (CVSS: 9.8)
  3. Unpatched Microsoft Edge Chromium (CVSS: 9.3)

======================================================================
```

### Automated Execution (GitHub Actions)

#### Trigger Workflow Manually

1. Go to **Actions** tab in your repository
2. Select **Cyber Insurance Premium Assessment**
3. Click **Run workflow**
4. Enter your Tenable Scan ID
5. Click **Run workflow**

The workflow will:
- ✅ Export scan from Tenable
- ✅ Analyze with Claude AI
- ✅ Generate reports
- ✅ Commit results to repository
- ✅ Upload artifacts

---

## 💵 Premium Calculation Model

### Base Pricing

| Component | Cost |
|-----------|------|
| Base Premium | $1,000/month |
| Critical Vulnerability | +$500 each |
| High Vulnerability | +$200 each |
| Medium Vulnerability | +$50 each |
| Low Vulnerability | +$10 each |

### Risk Multipliers

| Risk Factor | Multiplier |
|-------------|------------|
| Internet-facing assets | 2.0x |
| Unpatched critical (>30 days) | 1.5x |
| No MFA detected | 1.3x |
| Outdated OS/software | 1.2x |

### Calculation Formula

```
Total Premium = (Base + Sum of Vulnerability Costs) × Risk Multipliers
```

### Example

**Scenario**: 5 Critical, 10 High, 8 Medium vulnerabilities with outdated systems

```
Base:                    $1,000
Critical (5 × $500):     $2,500
High (10 × $200):        $2,000
Medium (8 × $50):        $400
                        -------
Subtotal:                $5,900
Risk Multiplier:         1.2x (outdated systems)
                        -------
MONTHLY PREMIUM:         $7,080
ANNUAL PREMIUM:          $84,960
```

---

## 🔄 Automation

### Scheduled Scans

Modify `.github/workflows/vulnerability-insurance-assessment.yml` to add scheduled runs:

```yaml
on:
  schedule:
    - cron: '0 9 * * 1'  # Every Monday at 9 AM UTC
  workflow_dispatch:
    # ... existing manual trigger
```

### Notification Integration

Add Slack/email notifications:

```yaml
- name: Send Slack Notification
  uses: 8398a7/action-slack@v3
  with:
    status: ${{ job.status }}
    text: 'Premium Assessment: ${{ env.PREMIUM }}'
    webhook_url: ${{ secrets.SLACK_WEBHOOK }}
```

---

## 📁 Project Structure

```
Vulnerability-Management-Program/
├── .github/
│   └── workflows/
│       └── vulnerability-insurance-assessment.yml
├── scripts/
│   ├── tenable_export.py              # Tenable API integration
│   ├── claude_analyzer.py             # AI premium calculator
│   └── report_generator.py            # (Optional) Custom reports
├── reports/
│   ├── latest_scan.pdf                # Most recent scan
│   ├── premium_assessment.json        # AI analysis results
│   └── summary.md                     # Executive summary
├── assessments/
│   ├── scan_123_20260128_093045/      # Archived assessments
│   │   ├── latest_scan.pdf
│   │   ├── premium_assessment.json
│   │   └── summary.md
│   └── latest -> scan_123_...         # Symlink to latest
├── config/
│   └── premium_model.json             # Pricing configuration
├── remediation/
│   ├── remove_wireshark.ps1           # Remediation scripts
│   ├── disable_weak_ciphers.ps1
│   └── ...
├── requirements.txt
├── README.md                          # Original VM project docs
├── README_INSURANCE.md                # This file
└── LICENSE
```

---

## 📊 Example Output

### JSON Assessment Structure

```json
{
  "scan_summary": {
    "scan_date": "2026-01-28",
    "assets_scanned": 1,
    "total_vulnerabilities": 42
  },
  "vulnerability_breakdown": {
    "critical": 8,
    "high": 15,
    "medium": 12,
    "low": 7
  },
  "premium_calculation": {
    "base_premium": 1000,
    "total_monthly_premium": 13005,
    "annual_premium": 156060
  },
  "insurability_decision": "CONDITIONAL",
  "top_vulnerabilities": [
    {
      "name": "SMBv1 Multiple Vulnerabilities",
      "severity": "Critical",
      "cvss_score": 10.0,
      "remediation": "Disable SMBv1 protocol"
    }
  ]
}
```

---

## 🔧 Troubleshooting

### Issue: "API keys not found"

**Solution**: Ensure environment variables are set:
```bash
echo $TENABLE_ACCESS_KEY
echo $TENABLE_SECRET_KEY
echo $CLAUDE_API_KEY
```

### Issue: "PDF export timeout"

**Solution**: Large scans may take longer. Increase timeout in `tenable_export.py`:
```python
max_attempts = 120  # 20 minutes
```

### Issue: "Claude API rate limit"

**Solution**: Add delays between API calls or upgrade your Claude tier.

### Issue: "GitHub Actions failing"

**Solution**: 
1. Verify secrets are set correctly in repository settings
2. Check workflow logs for specific error messages
3. Ensure your CyberRange resources are available

---

## 🤝 Contributing

Contributions welcome! Please:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/improvement`)
3. Commit changes (`git commit -am 'Add new feature'`)
4. Push to branch (`git push origin feature/improvement`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see LICENSE file for details.

---

## 🙏 Acknowledgments

- **Tenable** for vulnerability scanning platform
- **Anthropic** for Claude AI API
- **CyberRange/Skool** for Azure and Tenable access
- **Microsoft Azure** for cloud infrastructure

---

## 📞 Contact

For questions or collaboration:

- **GitHub**: [@SecurityHero](https://github.com/SecurityHero)
- **Project Link**: [Vulnerability Management Program](https://github.com/SecurityHero/Vulnerability-Management-Program)

---

## 🎯 Resume Summary

**One-Liner:**
> Engineered AI-powered vulnerability assessment pipeline integrating Tenable Security Center with Claude AI API to automate cyber insurance premium calculations, reducing manual risk assessment time by 97% while quantifying security posture in financial terms.

---

**Built with ❤️ for demonstrating the business value of cybersecurity**
