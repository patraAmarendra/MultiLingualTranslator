#!/usr/bin/env python3
"""
Deployment Verification Script
Verifies that your Hugging Face model integration is properly configured
"""

import os
import json
import sys

def check_file_exists(filepath, description):
    """Check if a file exists and print status"""
    if os.path.exists(filepath):
        print(f"✅ {description}: {filepath}")
        return True
    else:
        print(f"❌ {description}: {filepath} (NOT FOUND)")
        return False

def check_json_file(filepath, expected_key, expected_value, description):
    """Check if JSON file contains expected value"""
    try:
        if not os.path.exists(filepath):
            print(f"❌ {description}: {filepath} (NOT FOUND)")
            return False
            
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
            
        if expected_key in data and data[expected_key] == expected_value:
            print(f"✅ {description}: {expected_key} = {expected_value}")
            return True
        else:
            actual_value = data.get(expected_key, "NOT FOUND")
            print(f"❌ {description}: {expected_key} = {actual_value} (Expected: {expected_value})")
            return False
            
    except Exception as e:
        print(f"❌ {description}: Error reading {filepath} - {e}")
        return False

def main():
    print("🚀 Deployment Verification for Amarendra-2025/english-hindi-odia-translator")
    print("=" * 80)
    
    model_name = "Amarendra-2025/english-hindi-odia-translator"
    
    # Check 1: Core files exist
    print("\n📁 Checking Core Files:")
    print("-" * 30)
    core_files = [
        ("src/app.py", "FastAPI Backend"),
        ("src/english_to_indic.py", "Translator Class"),
        ("main.py", "Production API"),
        ("frontend/index.html", "Frontend"),
        ("frontend/index-production.html", "Production Frontend"),
        ("requirements.txt", "Dependencies"),
        ("requirements-production.txt", "Production Dependencies"),
        ("models/deployment_config.json", "Deployment Configuration"),
    ]
    
    files_ok = all(check_file_exists(f, desc) for f, desc in core_files)
    
    # Check 2: Configuration files have correct model name
    print("\n⚙️  Checking Configuration:")
    print("-" * 30)
    
    config_ok = check_json_file(
        "models/deployment_config.json",
        "huggingface_model_name",
        model_name,
        "Deployment Config"
    )
    
    # Check 3: Python code contains correct model references
    print("\n🐍 Checking Code References:")
    print("-" * 30)
    
    def check_code_file(filepath, search_text, description):
        try:
            if not os.path.exists(filepath):
                print(f"❌ {description}: {filepath} (NOT FOUND)")
                return False
                
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
                
            if search_text in content:
                print(f"✅ {description}: Contains '{model_name}'")
                return True
            else:
                print(f"❌ {description}: Missing reference to '{model_name}'")
                return False
                
        except Exception as e:
            print(f"❌ {description}: Error reading {filepath} - {e}")
            return False
    
    code_checks = [
        ("src/english_to_indic.py", model_name, "Translator Class"),
        ("main.py", model_name, "Production API"),
    ]
    
    code_ok = all(check_code_file(f, search, desc) for f, search, desc in code_checks)
    
    # Check 4: Deployment files
    print("\n🚀 Checking Deployment Files:")
    print("-" * 30)
    
    deployment_files = [
        ("Procfile", "Railway/Heroku Config"),
        ("netlify.toml", "Netlify Config"),
        (".gitignore", "Git Ignore"),
    ]
    
    deployment_ok = all(check_file_exists(f, desc) for f, desc in deployment_files)
    
    # Summary
    print("\n📊 Verification Summary:")
    print("=" * 40)
    print(f"Core Files:      {'✅ PASS' if files_ok else '❌ FAIL'}")
    print(f"Configuration:   {'✅ PASS' if config_ok else '❌ FAIL'}")
    print(f"Code References: {'✅ PASS' if code_ok else '❌ FAIL'}")
    print(f"Deployment:      {'✅ PASS' if deployment_ok else '❌ FAIL'}")
    
    overall_status = files_ok and config_ok and code_ok and deployment_ok
    
    print(f"\nOverall Status:  {'🎉 READY FOR DEPLOYMENT!' if overall_status else '⚠️  NEEDS ATTENTION'}")
    
    if overall_status:
        print("\n🎯 Next Steps:")
        print("1. Deploy backend to Railway: railway up")
        print("2. Deploy frontend to Netlify: drag frontend/ folder to netlify.com")
        print("3. Update frontend API URL in production")
        print(f"4. Test your model at: https://huggingface.co/{model_name}")
    else:
        print("\n🔧 Please fix the issues above before deployment.")

if __name__ == "__main__":
    main()
