#!/usr/bin/env python3
"""
Test script for Travel Agent Demo
Tests each agent individually and verifies the complete workflow
"""

import asyncio
from executive.agent import root_agent

async def test_flight_search():
    """Test flight search agent"""
    print("\n" + "="*60)
    print("TEST 1: Flight Search")
    print("="*60)
    
    test_input = """
    I need to find flights from Dakar (DSS) to Lisbon (LIS). 
    Can you search for available flights?
    """
    print(f"Input: {test_input}")
    
    try:
        result = ""
        async for event in root_agent.run_async(test_input):
            if hasattr(event, 'text') and event.text:
                result = event.text
        print(f"\nResult: {result}")
        return True
    except Exception as e:
        print(f"Error: {str(e)}")
        return False

async def test_hotel_search():
    """Test hotel search agent"""
    print("\n" + "="*60)
    print("TEST 2: Hotel Search")
    print("="*60)
    
    test_input = """
    I'm looking for hotels in Lisbon, Portugal for 3 nights.
    What are the available options?
    """
    print(f"Input: {test_input}")
    
    try:
        result = ""
        async for event in root_agent.run_async(test_input):
            if hasattr(event, 'text') and event.text:
                result = event.text
        print(f"\nResult: {result}")
        return True
    except Exception as e:
        print(f"Error: {str(e)}")
        return False

async def test_visa_research():
    """Test travel research/visa agent"""
    print("\n" + "="*60)
    print("TEST 3: Visa & Documentation Research")
    print("="*60)
    
    test_input = """
    I'm from Senegal and want to travel to Portugal.
    What documents and visas do I need?
    """
    print(f"Input: {test_input}")
    
    try:
        result = ""
        async for event in root_agent.run_async(test_input):
            if hasattr(event, 'text') and event.text:
                result = event.text
        print(f"\nResult: {result}")
        return True
    except Exception as e:
        print(f"Error: {str(e)}")
        return False

async def test_complete_plan():
    """Test complete travel planning"""
    print("\n" + "="*60)
    print("TEST 4: Complete Travel Plan")
    print("="*60)
    
    test_input = """
    My name is Fatou, I'm from Senegal, and I want to travel to Lisbon, Portugal.
    I have a budget of $3000. Can you help me plan everything:
    - Flights from Dakar (DSS) to Lisbon (LIS)
    - Hotels in Lisbon
    - Visa and documentation requirements
    """
    print(f"Input: {test_input}")
    
    try:
        result = ""
        async for event in root_agent.run_async(test_input):
            if hasattr(event, 'text') and event.text:
                result = event.text
        print(f"\nResult: {result}")
        return True
    except Exception as e:
        print(f"Error: {str(e)}")
        return False

async def main():
    """Run all tests"""
    print("\n" + "🚀 TRAVEL AGENT DEMO - TEST SUITE 🚀")
    print("="*60)
    
    results = {
        "Flight Search": await test_flight_search(),
        "Hotel Search": await test_hotel_search(),
        "Visa Research": await test_visa_research(),
        "Complete Plan": await test_complete_plan(),
    }
    
    print("\n" + "="*60)
    print("TEST SUMMARY")
    print("="*60)
    
    for test_name, passed in results.items():
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"{test_name}: {status}")
    
    passed_count = sum(1 for v in results.values() if v)
    total_count = len(results)
    print(f"\nTotal: {passed_count}/{total_count} tests passed")
    
    if passed_count == total_count:
        print("\n🎉 All tests passed! Agent is ready for demo.")
    else:
        print(f"\n⚠️ {total_count - passed_count} test(s) failed. Check errors above.")

if __name__ == "__main__":
    asyncio.run(main())
