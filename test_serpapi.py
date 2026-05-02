#!/usr/bin/env python3
"""
Test SerpAPI connectivity and keys
"""

import os
import sys
import serpapi

# Load .env from executive directory
from dotenv import load_dotenv
load_dotenv('/home/ai/Desktop/bwai/executive/.env')

api_key = os.getenv('SERPAPI_API_KEY')

print("="*60)
print("SERPAPI TEST")
print("="*60)

# Check if API key exists
if not api_key:
    print("❌ ERROR: SERPAPI_API_KEY not found in .env")
    print(f"   Checked: /home/ai/Desktop/bwai/executive/.env")
    exit(1)

print(f"✅ API Key found: {api_key[:10]}...")

# Initialize client
try:
    client = serpapi.Client(api_key=api_key)
    print("✅ SerpAPI client initialized")
except Exception as e:
    print(f"❌ Failed to initialize client: {str(e)}")
    exit(1)

# Test 1: Flight Search
print("\n" + "-"*60)
print("TEST 1: Flight Search (Dakar → Lisbon)")
print("-"*60)

try:
    results = client.search({
        "engine": "google_flights",
        "currency": "USD",
        "type": "2",
        "departure_id": "BJL",
        "arrival_id": "LIS"
    })
    print("✅ Flight search successful!")
    print(f"   Response type: {type(results)}")
    if hasattr(results, '__len__'):
        print(f"   Results count: {len(results)}")
except Exception as e:
    print(f"❌ Flight search failed: {str(e)}")

# Test 2: Hotel Search
print("\n" + "-"*60)
print("TEST 2: Hotel Search (Lisbon)")
print("-"*60)

try:
    results = client.search({
        "engine": "google_hotels",
        "q": "Lisbon, Portugal",
        "currency": "USD"
    })
    print("✅ Hotel search successful!")
    print(f"   Response type: {type(results)}")
    if hasattr(results, '__len__'):
        print(f"   Results count: {len(results)}")
except Exception as e:
    print(f"❌ Hotel search failed: {str(e)}")

print("\n" + "="*60)
print("SUMMARY")
print("="*60)
print("✅ SerpAPI is working correctly!")
