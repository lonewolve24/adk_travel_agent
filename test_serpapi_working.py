#!/usr/bin/env python3
"""
Test SerpAPI with working codes
"""

import os
import sys
import serpapi
from dotenv import load_dotenv

load_dotenv('/home/ai/Desktop/bwai/executive/.env')

api_key = os.getenv('SERPAPI_API_KEY')
client = serpapi.Client(api_key=api_key)

print("="*60)
print("SERPAPI TEST - Using Working Parameters")
print("="*60)

# Test 1: Flight Search (YOUR working example)
print("\nTEST 1: Flight Search (BJL → LHR)")
print("-"*60)

try:
    results = client.search({
        "engine": "google_flights",
        "currency": "USD",
        "type": "2",
        "outbound_date": "2026-05-02",
        "departure_id": "BJL",
        "arrival_id": "LHR"
    })
    print("✅ Flight search successful!")
    if "best_flights" in results:
        print(f"   Found {len(results['best_flights'])} best flights\n")
        for i, flight in enumerate(results['best_flights'][:3], 1):
            print(f"   Flight {i}:")
            for key, value in flight.items():
                print(f"      {key}: {value}")
            print()
    print(f"   Full response keys: {list(results.keys())}")
except Exception as e:
    print(f"❌ Flight search failed: {str(e)}")

# Test 2: Hotel Search
print("\nTEST 2: Hotel Search (Lisbon)")
print("-"*60)

try:
    results = client.search({
        "engine": "google_hotels",
        "q": "Lisbon"
    })
    print("✅ Hotel search successful!")
    if "properties" in results:
        print(f"   Found {len(results['properties'])} properties")
    print(f"   Full response keys: {list(results.keys())}")
except Exception as e:
    print(f"❌ Hotel search failed: {str(e)}")

print("\n" + "="*60)
print("✅ Tests complete!")
print("="*60)
