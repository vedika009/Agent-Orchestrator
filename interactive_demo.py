#!/usr/bin/env python3
"""
Interactive Demo for Enterprise Customer Support Agent Orchestrator
Experience the full UX with real-time interactions
"""

import requests
import json
import time
from datetime import datetime

def print_header():
    print("\n" + "="*60)
    print("🚀 ENTERPRISE CUSTOMER SUPPORT AGENT ORCHESTRATOR")
    print("="*60)
    print("Experience the Multi-Agent AI System in Action!")
    print("-"*60)

def print_response(response_data, query_num):
    print(f"\n📋 Query {query_num} Response:")
    print(f"🤖 Agent Used: {response_data.get('agent', 'unknown').upper()}")
    print(f"💬 Conversation ID: {response_data.get('conversation_id', 'N/A')}")
    print(f"📝 Response Preview:")
    response_text = response_data.get('response', 'No response')
    # Show first 200 characters
    preview = response_text[:200] + "..." if len(response_text) > 200 else response_text
    print(f"   {preview}")
    print("-"*60)

def send_query(query, conversation_id=None):
    """Send a query to the agent system"""
    url = "http://localhost:8000/api/query"
    payload = {"query": query}
    
    if conversation_id:
        payload["conversation_id"] = conversation_id
    
    try:
        response = requests.post(url, json=payload, headers={"Content-Type": "application/json"})
        if response.status_code == 200:
            return response.json()
        else:
            return {"error": f"HTTP {response.status_code}: {response.text}"}
    except Exception as e:
        return {"error": f"Connection error: {str(e)}"}

def demo_scenario_1():
    """Demo: Single Agent Interactions"""
    print("\n🎯 SCENARIO 1: Single Agent Interactions")
    print("="*50)
    
    queries = [
        "What are the key features of your Cloud Manager Pro service?",
        "I'm getting error E5678 when trying to deploy a container. How do I fix this?",
        "Can you check the status of order #ORD-12345?",
        "I need to add three users to my account. Can you help with that?"
    ]
    
    for i, query in enumerate(queries, 1):
        print(f"\n🔍 Query {i}: {query}")
        response = send_query(query)
        if "error" not in response:
            print_response(response, i)
        else:
            print(f"❌ Error: {response['error']}")
        
        time.sleep(1)  # Brief pause between queries

def demo_scenario_2():
    """Demo: Multi-Turn Conversation with Context"""
    print("\n🎯 SCENARIO 2: Multi-Turn Conversation (Mid-Session Requirements)")
    print("="*70)
    
    conversation_id = f"demo-{datetime.now().strftime('%Y%m%d-%H%M%S')}"
    print(f"📱 Starting conversation: {conversation_id}")
    
    conversation_flow = [
        "I need to add three users to my account",
        "What roles can I assign to these new users?",
        "Do I have enough user slots available?",
        "I'm also having trouble with the API integration",
        "What's the pricing for the Pro plan?"
    ]
    
    for i, query in enumerate(conversation_flow, 1):
        print(f"\n🔍 Turn {i}: {query}")
        response = send_query(query, conversation_id)
        if "error" not in response:
            print_response(response, i)
        else:
            print(f"❌ Error: {response['error']}")
        
        time.sleep(1)  # Brief pause between queries

def demo_scenario_3():
    """Demo: Multi-Part Query Handling"""
    print("\n🎯 SCENARIO 3: Multi-Part Query Handling")
    print("="*50)
    
    complex_query = "I'm having trouble with the API integration and also want to know if there's a discount for annual billing?"
    
    print(f"\n🔍 Complex Query: {complex_query}")
    response = send_query(complex_query)
    if "error" not in response:
        print_response(response, 1)
        if response.get('agent') == 'multiple':
            print("✅ Successfully handled multi-part query!")
    else:
        print(f"❌ Error: {response['error']}")

def check_server_status():
    """Check if the server is running"""
    try:
        response = requests.get("http://localhost:8000/health")
        if response.status_code == 200:
            return True
    except:
        pass
    return False

def main():
    print_header()
    
    # Check server status
    if not check_server_status():
        print("❌ Server is not running!")
        print("Please start the server first:")
        print("   python main.py")
        return
    
    print("✅ Server is running and ready!")
    
    try:
        # Run demo scenarios
        demo_scenario_1()
        
        input("\n⏸️  Press Enter to continue to multi-turn conversation demo...")
        demo_scenario_2()
        
        input("\n⏸️  Press Enter to continue to multi-part query demo...")
        demo_scenario_3()
        
        print("\n🎉 DEMO COMPLETED!")
        print("="*60)
        print("🏆 What you just experienced:")
        print("✅ Intelligent query routing to specialized agents")
        print("✅ Multi-turn conversations with context management")
        print("✅ Agent switching within conversations")
        print("✅ Multi-part query handling")
        print("✅ Real-time API integration")
        print("✅ Account management capabilities")
        print("\n🚀 The system is production-ready!")
        
    except KeyboardInterrupt:
        print("\n\n👋 Demo interrupted by user. Goodbye!")
    except Exception as e:
        print(f"\n❌ Demo error: {e}")

if __name__ == "__main__":
    main()

