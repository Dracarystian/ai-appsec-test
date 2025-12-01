"""Main CLI entry point for AI AppSec Triage."""

import click
import sys
from pathlib import Path

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent))

from validator.verifier import VulnerabilityVerifier
from reporter.json_reporter import JSONReporter
from utils.file_utils import load_json_file


@click.command()
@click.option('--findings', '-f', required=True, type=click.Path(exists=True), 
              help='Path to SAST findings JSON file')
@click.option('--source-path', '-s', required=True, type=click.Path(exists=True),
              help='Path to source code directory')
@click.option('--output', '-o', default='report.json', type=click.Path(),
              help='Output report file path')
@click.option('--ai-provider', default='gemini', type=click.Choice(['gemini', 'openai', 'anthropic']),
              help='AI provider to use (default: gemini)')
def main(findings, source_path, output, ai_provider):
    """AI-assisted vulnerability validation for SAST findings."""
    try:
        click.echo(f"AI AppSec Triage - Vulnerability Analysis")
        click.echo(f"Findings: {findings}")
        click.echo(f"Source: {source_path}")
        click.echo(f"AI Provider: {ai_provider}")
        click.echo(f"Output: {output}\n")
        
        # Load findings
        findings_data = load_json_file(Path(findings))
        click.echo(f"Loaded {len(findings_data)} findings\n")
        
        # Initialize verifier
        verifier = VulnerabilityVerifier(ai_provider=ai_provider)
        
        # Process findings
        results = []
        for i, finding in enumerate(findings_data, 1):
            click.echo(f"[{i}/{len(findings_data)}] Analyzing {finding.get('id', 'unknown')}: {finding.get('type', 'unknown')}")
            click.echo(f"   File: {finding.get('file', 'unknown')} line {finding.get('line', 'unknown')}")
            
            result = verifier.verify_finding(finding, Path(source_path))
            
            if result.get('verification_status') == 'completed':
                click.echo(f"   Result: {'VULNERABLE' if result.get('is_vulnerable') else 'FALSE POSITIVE'}")
            else:
                click.echo(f"   ERROR: {result.get('error', 'Unknown error')}")
            
            results.append(result)
        
        # Generate report
        reporter = JSONReporter()
        reporter.generate_report(results, Path(output))
        
        # Summary
        vulnerable = sum(1 for r in results if r.get('is_vulnerable', False))
        errors = sum(1 for r in results if r.get('verification_status') == 'error')
        
        click.echo(f"\n[SUCCESS] Analysis complete! Report saved to: {Path(output).absolute()}")
        click.echo(f"\nSUMMARY:")
        click.echo(f"  Total findings: {len(results)}")
        click.echo(f"  Successfully analyzed: {len(results) - errors}")
        click.echo(f"  Identified as vulnerable: {vulnerable}")
        click.echo(f"  False positives: {len(results) - vulnerable - errors}")
        
    except Exception as e:
        click.echo(f"[ERROR] {e}", err=True)
        sys.exit(1)


if __name__ == '__main__':
    main()