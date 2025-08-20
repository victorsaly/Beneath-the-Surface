#!/usr/bin/env python3
"""
🔍 Replicate Account Status Checker
Check your credits and account status
"""

import os
import requests

def check_replicate_status():
    """Check Replicate account status and credits"""
    
    api_token = os.getenv('REPLICATE_API_TOKEN')
    if not api_token:
        print("❌ No API token found")
        return
    
    print("🔍 Checking Replicate account status...")
    print(f"🔑 Token: {api_token[:8]}...{api_token[-8:]}")
    
    try:
        # Check account info
        headers = {
            'Authorization': f'Token {api_token}',
            'Content-Type': 'application/json'
        }
        
        # Try to get account info (this endpoint might exist)
        response = requests.get(
            'https://api.replicate.com/v1/account',
            headers=headers
        )
        
        print(f"📊 API Response Status: {response.status_code}")
        
        if response.status_code == 200:
            print("✅ API token is valid and active")
            data = response.json()
            if 'credit_balance' in data:
                print(f"💰 Credit balance: ${data['credit_balance']}")
        elif response.status_code == 401:
            print("❌ Invalid API token")
        elif response.status_code == 402:
            print("💳 Insufficient credits - need to add billing")
        else:
            print(f"⚠️  Status: {response.status_code}")
            print(f"📝 Response: {response.text}")
            
    except Exception as e:
        print(f"❌ Error checking status: {e}")
    
    print("\n💡 Next steps:")
    print("1. Check: https://replicate.com/account/billing#billing")
    print("2. Ensure payment processed (may take 2-5 minutes)")
    print("3. Try again: python shutterstock_generator.py faces/Image.jpeg half_skull")

if __name__ == "__main__":
    check_replicate_status()
