"""
Test script to diagnose UI issues.
"""

import sys
from pathlib import Path

# Add project root to path
project_root = Path(__file__).parent.parent
if str(project_root) not in sys.path:
    sys.path.insert(0, str(project_root))

def test_imports():
    """Test if all required modules can be imported."""
    print("Testing imports...")
    try:
        from flask import Flask
        print("  [OK] Flask imported")
    except ImportError as e:
        print(f"  [FAIL] Flask import failed: {e}")
        return False
    
    try:
        from fbme.phase6_integration import FBMEWorkflow
        print("  [OK] FBMEWorkflow imported")
    except ImportError as e:
        print(f"  [FAIL] FBMEWorkflow import failed: {e}")
        return False
    
    return True

def test_app_creation():
    """Test if Flask app can be created."""
    print("\nTesting Flask app creation...")
    try:
        from ui.app import app
        print(f"  [OK] App created: {app}")
        print(f"  [OK] Template folder: {app.template_folder}")
        return True
    except Exception as e:
        print(f"  [FAIL] App creation failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_template_exists():
    """Test if template file exists."""
    print("\nTesting template file...")
    template_path = Path(__file__).parent / 'templates' / 'index.html'
    if template_path.exists():
        print(f"  [OK] Template exists: {template_path}")
        return True
    else:
        print(f"  [FAIL] Template not found: {template_path}")
        return False

def test_workflow():
    """Test if workflow can be initialized."""
    print("\nTesting workflow initialization...")
    try:
        from fbme.phase6_integration import FBMEWorkflow
        wf = FBMEWorkflow()
        print("  [OK] Workflow initialized")
        
        # Test registration
        wf.register_sender('s1')
        wf.register_receiver('r1')
        wf.register_moderator('judge')
        print("  [OK] Entities registered")
        return True
    except Exception as e:
        print(f"  [FAIL] Workflow test failed: {e}")
        import traceback
        traceback.print_exc()
        return False

def main():
    """Run all tests."""
    print("=" * 60)
    print("UI Diagnostic Tests")
    print("=" * 60)
    
    results = []
    results.append(("Imports", test_imports()))
    results.append(("Template File", test_template_exists()))
    results.append(("App Creation", test_app_creation()))
    results.append(("Workflow", test_workflow()))
    
    print("\n" + "=" * 60)
    print("Summary")
    print("=" * 60)
    for test_name, passed in results:
        status = "[OK]" if passed else "[FAIL]"
        print(f"  {status} {test_name}")
    
    all_passed = all(result[1] for result in results)
    if all_passed:
        print("\nAll tests passed! UI should work.")
    else:
        print("\nSome tests failed. Check the errors above.")

if __name__ == '__main__':
    main()


