"""
Tenable Vulnerability Scanner PDF Export Tool
Exports Tenable scan results as PDF for AI analysis
"""

import requests
import time
import argparse
import os
import sys
from datetime import datetime

class TenableExporter:
    """Export Tenable vulnerability scans to PDF format"""
    
    def __init__(self, access_key=None, secret_key=None):
        """
        Initialize Tenable API client
        
        Args:
            access_key: Tenable API access key (or from env TENABLE_ACCESS_KEY)
            secret_key: Tenable API secret key (or from env TENABLE_SECRET_KEY)
        """
        self.access_key = access_key or os.environ.get('TENABLE_ACCESS_KEY')
        self.secret_key = secret_key or os.environ.get('TENABLE_SECRET_KEY')
        
        if not self.access_key or not self.secret_key:
            raise ValueError("Tenable API keys not found. Set TENABLE_ACCESS_KEY and TENABLE_SECRET_KEY environment variables.")
        
        self.base_url = "https://cloud.tenable.com"
        self.headers = {
            'X-ApiKeys': f'accessKey={self.access_key}; secretKey={self.secret_key}',
            'Content-Type': 'application/json'
        }
    
    def list_scans(self):
        """List all available scans"""
        url = f"{self.base_url}/scans"
        response = requests.get(url, headers=self.headers)
        response.raise_for_status()
        
        scans = response.json().get('scans', [])
        
        print("\n=== Available Scans ===")
        for scan in scans:
            status = scan.get('status', 'unknown')
            name = scan.get('name', 'Unnamed')
            scan_id = scan.get('id')
            last_modified = scan.get('last_modification_date', 'N/A')
            
            # Convert timestamp to readable date
            if last_modified != 'N/A':
                last_modified = datetime.fromtimestamp(last_modified).strftime('%Y-%m-%d %H:%M:%S')
            
            print(f"ID: {scan_id} | Name: {name} | Status: {status} | Last Modified: {last_modified}")
        
        return scans
    
    def export_scan_pdf(self, scan_id, output_dir='reports'):
        """
        Export a Tenable scan as PDF
        
        Args:
            scan_id: The Tenable scan ID to export
            output_dir: Directory to save the PDF (default: 'reports')
            
        Returns:
            Path to the exported PDF file
        """
        print(f"\n[*] Requesting PDF export for scan ID: {scan_id}")
        
        # Create output directory if it doesn't exist
        os.makedirs(output_dir, exist_ok=True)
        
        # Request export
        export_url = f"{self.base_url}/scans/{scan_id}/export"
        export_payload = {
            "format": "pdf",
            "chapters": "vuln_by_host;vuln_by_plugin;compliance_exec;remediations;hosts"
        }
        
        try:
            response = requests.post(export_url, headers=self.headers, json=export_payload)
            response.raise_for_status()
            file_id = response.json()['file']
            print(f"[+] Export initiated. File ID: {file_id}")
        except requests.exceptions.RequestException as e:
            print(f"[!] Error requesting export: {e}")
            sys.exit(1)
        
        # Poll for export completion
        status_url = f"{self.base_url}/scans/{scan_id}/export/{file_id}/status"
        print("[*] Waiting for export to complete...")
        
        attempts = 0
        max_attempts = 60  # 10 minutes max wait time
        
        while attempts < max_attempts:
            try:
                status_response = requests.get(status_url, headers=self.headers)
                status_response.raise_for_status()
                status = status_response.json()['status']
                
                if status == 'ready':
                    print("[+] Export ready for download!")
                    break
                elif status == 'error':
                    print("[!] Export failed with error status")
                    sys.exit(1)
                else:
                    print(f"[*] Status: {status}... (attempt {attempts + 1}/{max_attempts})")
                    time.sleep(10)
                    attempts += 1
                    
            except requests.exceptions.RequestException as e:
                print(f"[!] Error checking export status: {e}")
                sys.exit(1)
        
        if attempts >= max_attempts:
            print("[!] Export timed out after 10 minutes")
            sys.exit(1)
        
        # Download the PDF
        print("[*] Downloading PDF...")
        download_url = f"{self.base_url}/scans/{scan_id}/export/{file_id}/download"
        
        try:
            pdf_response = requests.get(download_url, headers=self.headers)
            pdf_response.raise_for_status()
        except requests.exceptions.RequestException as e:
            print(f"[!] Error downloading PDF: {e}")
            sys.exit(1)
        
        # Save files
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        filename = f"{output_dir}/tenable_scan_{scan_id}_{timestamp}.pdf"
        latest_filename = f"{output_dir}/latest_scan.pdf"
        
        with open(filename, 'wb') as f:
            f.write(pdf_response.content)
        
        # Also save as 'latest' for automation
        with open(latest_filename, 'wb') as f:
            f.write(pdf_response.content)
        
        file_size = len(pdf_response.content) / 1024  # KB
        print(f"[+] PDF saved: {filename} ({file_size:.2f} KB)")
        print(f"[+] Also saved as: {latest_filename}")
        
        return filename


def main():
    """Main execution function"""
    parser = argparse.ArgumentParser(
        description='Export Tenable vulnerability scans to PDF',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # List all available scans
  python tenable_export.py --list
  
  # Export specific scan by ID
  python tenable_export.py --scan-id 12345
  
  # Export with custom output directory
  python tenable_export.py --scan-id 12345 --output ./my_reports

Environment Variables Required:
  TENABLE_ACCESS_KEY    Your Tenable API access key
  TENABLE_SECRET_KEY    Your Tenable API secret key
        """
    )
    
    parser.add_argument('--list', action='store_true', help='List all available scans')
    parser.add_argument('--scan-id', type=int, help='Scan ID to export')
    parser.add_argument('--output', default='reports', help='Output directory (default: reports)')
    
    args = parser.parse_args()
    
    # Initialize exporter
    try:
        exporter = TenableExporter()
    except ValueError as e:
        print(f"[!] Error: {e}")
        print("\nPlease set environment variables:")
        print("  export TENABLE_ACCESS_KEY='your_access_key'")
        print("  export TENABLE_SECRET_KEY='your_secret_key'")
        sys.exit(1)
    
    # Handle list command
    if args.list:
        exporter.list_scans()
        return
    
    # Handle export command
    if args.scan_id:
        exporter.export_scan_pdf(args.scan_id, args.output)
    else:
        print("[!] Please specify --scan-id or use --list to see available scans")
        parser.print_help()


if __name__ == "__main__":
    main()
