"""
Quick script to verify the HTML template is valid.
"""

from pathlib import Path

template_path = Path(__file__).parent / 'templates' / 'index.html'

if template_path.exists():
    content = template_path.read_text(encoding='utf-8')
    
    # Check for basic HTML structure
    checks = {
        'Has DOCTYPE': '<!DOCTYPE html>' in content,
        'Has <html>': '<html' in content,
        'Has <head>': '<head>' in content,
        'Has <body>': '<body>' in content,
        'Has <script>': '<script>' in content,
        'Has </script>': '</script>' in content,
        'Has </html>': '</html>' in content,
        'Script tags balanced': content.count('<script>') == content.count('</script>'),
    }
    
    print("Template Validation:")
    print("=" * 60)
    for check, result in checks.items():
        status = "[OK]" if result else "[FAIL]"
        print(f"  {status} {check}")
    
    # Check for common issues
    issues = []
    if content.count('<script>') != content.count('</script>'):
        issues.append("Unbalanced script tags")
    if '${' in content and '`' in content:
        # Check if template literals are properly closed
        template_literal_count = content.count('`')
        if template_literal_count % 2 != 0:
            issues.append("Unclosed template literals")
    
    if issues:
        print("\nIssues found:")
        for issue in issues:
            print(f"  - {issue}")
    else:
        print("\nTemplate appears valid!")
        
    print(f"\nFile size: {len(content)} bytes")
    print(f"File path: {template_path}")


