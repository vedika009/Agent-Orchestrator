#!/usr/bin/env python3
"""
Test script for the Enterprise Customer Support Agent Orchestrator
"""

import asyncio
import json
import logging
from typing import Dict, Any

from agent_implementations import LLMUtils, AgentOrchestrator
from data_utils import DataManager

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


class MockLLMUtils:
    """Mock LLM utilities for testing without Ollama"""
    
    def __init__(self, base_url: str, model_name: str):
        self.base_url = base_url
        self.model_name = model_name
        logger.info(f"Initialized Mock LLM interface with model: {model_name}")

    def generate_response(self, prompt: str, system_prompt: str = None) -> str:
        """Generate a mock response based on the prompt content"""
        
        # Simple keyword-based response generation for testing
        prompt_lower = prompt.lower()
        
        # Router agent responses
        if "classify" in prompt_lower or "router" in prompt_lower:
            # Check for multi-part queries
            if "and also" in prompt_lower or "also want" in prompt_lower or ("trouble with" in prompt_lower and "billing" in prompt_lower):
                return json.dumps({
                    "multi_part": True,
                    "parts": [
                        {
                            "query_part": "I'm having trouble with the API integration",
                            "classification": "Technical"
                        },
                        {
                            "query_part": "I want to know if there's a discount for annual billing",
                            "classification": "Billing"
                        }
                    ]
                })
            elif "product" in prompt_lower or "feature" in prompt_lower or "pricing" in prompt_lower:
                return json.dumps({
                    "classification": "Product",
                    "confidence": 0.9,
                    "requires_clarification": False,
                    "clarification_question": ""
                })
            elif "error" in prompt_lower or "issue" in prompt_lower or "troubleshoot" in prompt_lower:
                return json.dumps({
                    "classification": "Technical",
                    "confidence": 0.9,
                    "requires_clarification": False,
                    "clarification_question": ""
                })
            elif "order" in prompt_lower or "billing" in prompt_lower or "payment" in prompt_lower:
                return json.dumps({
                    "classification": "Billing",
                    "confidence": 0.9,
                    "requires_clarification": False,
                    "clarification_question": ""
                })
            elif "user" in prompt_lower or "account" in prompt_lower:
                return json.dumps({
                    "classification": "Account",
                    "confidence": 0.9,
                    "requires_clarification": False,
                    "clarification_question": ""
                })
            else:
                return json.dumps({
                    "classification": "General",
                    "confidence": 0.7,
                    "requires_clarification": False,
                    "clarification_question": ""
                })
        
        # Product agent responses
        elif "cloud manager pro" in prompt_lower:
            return """I'm happy to outline the key features of our Cloud Manager Pro service.

Cloud Manager Pro is our comprehensive cloud management platform designed for mid-sized businesses with growing infrastructure needs. It's priced at $149.99 monthly or $1,619.89 annually (with a 10% discount).

Key features include:

1. Advanced Monitoring: Detailed monitoring with custom metrics, application-level insights, and historical trending
2. Smart Alerting: AI-powered alerts with anomaly detection and correlation analysis
3. Cost Optimization: Identifies cost-saving opportunities and provides rightsizing recommendations
4. Automation Workflows: Create simple automation routines for common tasks and remediation
5. Multi-Cloud Support: Support for AWS, Azure, and Google Cloud Platform
6. 20 User Accounts: Support for up to 20 user accounts with advanced role-based permissions

Cloud Manager Pro can monitor up to 100 resources and comes with email and chat support with a 12-hour response time.

Is there any specific feature you'd like to know more about, or would you like to compare it with our other plans?"""
        
        # Technical agent responses
        elif "error e5678" in prompt_lower:
            return """I understand you're encountering error E5678 when trying to deploy a container. This error indicates a "Container Image Verification Failed" issue, which means our Container Sentinel security checks have detected a problem with your container image.

Here are the steps to resolve this issue:

1. **Check image integrity**:
   - Try to re-pull the image from your registry
   - Verify the image digest matches the expected value
   - Run `kubectl describe pod <pod-name>` to see more detailed error information

2. **Verify signature configuration**:
   - If you're using signed images, ensure the image is signed by an authorized key
   - Check your signing configuration in Security > Image Signing
   - Update trusted signatures if necessary

3. **Review security scan results**:
   - Navigate to Security > Vulnerability Reports in Container Sentinel
   - Check if your image has critical vulnerabilities that violate your security policies
   - Address high-severity issues or create exceptions for approved cases

4. **Check registry authentication**:
   - Verify your registry credentials are valid
   - Ensure proper network access to your registry
   - Check for any registry rate limiting issues

If you need to deploy this image urgently while addressing these issues, you can create a temporary exception:
1. Go to Security > Policies > Exceptions
2. Create a new exception for your specific image
3. Set an appropriate expiration date
4. Document the justification for audit purposes

Would you like me to guide you through creating this exception, or do you need help with any specific part of the troubleshooting process?"""
        
        # Billing agent responses
        elif "order" in prompt_lower and "ord-12345" in prompt_lower:
            return """I'd be happy to check the status of your order #ORD-12345 for you.

Here are the details of your order:

Order Status: Shipped
Order Date: September 10, 2023
Shipping Date: September 12, 2023
Expected Delivery Date: September 15, 2023

Item Ordered: Cloud Manager Pro (1 quantity)
Total Amount: $149.99

Your order has already been shipped and should have been delivered. Is there anything specific about this order you'd like to know, or can I help you with anything else regarding this order?"""
        
        # Account agent responses
        elif "add user" in prompt_lower or "user" in prompt_lower:
            return """I'd be happy to help you add users to your account.

Your current subscription plan is: cm-pro.
Current number of user accounts: 3.
Available user slots: 17.

To add users, please follow these steps:
1. Log in to the customer portal at portal.techsolutions.example.com
2. Navigate to Admin > User Management > Add User
3. Enter the email addresses for the new users
4. Select the appropriate role for each new user (Admin, Operator, Auditor, or Viewer)
5. Customize permissions if needed
6. Click 'Send Invitation'

If you need to add users beyond your plan's limit, you may consider purchasing additional licenses."""
        
        # Multi-part query responses
        elif "api integration" in prompt_lower and "trouble" in prompt_lower:
            return """I'm sorry to hear you're experiencing difficulties with the API integration. To help you troubleshoot effectively, could you please share what specific issue you're encountering? Common API integration problems include authentication errors, incorrect endpoints, or permission issues. If you can provide error messages or describe the behavior you're seeing, I can provide more targeted troubleshooting steps."""
        
        elif "annual billing" in prompt_lower and "discount" in prompt_lower:
            return """Yes, we do offer a discount for annual billing! All TechSolutions subscription plans come with a 10% discount when you choose annual billing instead of monthly. This applies to our Cloud Manager Basic, Pro, and Enterprise tiers, as well as our Container Sentinel and DataProtect products.

For example, Cloud Manager Pro is $149.99/month, but with annual billing, you'd pay $1,619.89 for the year (saving approximately $180 compared to paying monthly).

Would you like more specific information about annual pricing for a particular product, or shall we focus on resolving your API integration issue first?"""
        
        # Default response
        else:
            return "I understand your question. Let me help you with that. Could you please provide more specific details about what you're looking for?"


async def test_agent_system():
    """Test the agent orchestration system"""
    
    print("🚀 Testing Enterprise Customer Support Agent Orchestrator")
    print("=" * 60)
    
    # Initialize data manager
    print("📚 Loading knowledge base...")
    data_manager = DataManager()
    knowledge_base = data_manager.load_knowledge_base()
    vector_db = data_manager.prepare_vector_db(knowledge_base)
    
    # Initialize mock LLM
    print("🤖 Initializing mock LLM...")
    mock_llm = MockLLMUtils("http://localhost:11434", "mock-model")
    
    # Initialize agent orchestrator
    print("🔧 Initializing agent orchestrator...")
    orchestrator = AgentOrchestrator(mock_llm, knowledge_base, vector_db)
    
    # Test cases
    test_cases = [
        {
            "query": "What are the key features of your Cloud Manager Pro service?",
            "expected_agent": "product",
            "description": "Product Information Query"
        },
        {
            "query": "I'm getting error E5678 when trying to deploy a container. How do I fix this?",
            "expected_agent": "technical",
            "description": "Technical Support Query"
        },
        {
            "query": "Can you check the status of order #ORD-12345?",
            "expected_agent": "billing",
            "description": "Order Status Inquiry"
        },
        {
            "query": "I need to add three users to my account. Can you help with that?",
            "expected_agent": "account",
            "description": "Account Management Query"
        },
        {
            "query": "I'm having trouble with the API integration and also want to know if there's a discount for annual billing?",
            "expected_agent": "multiple",
            "description": "Multi-part Query"
        }
    ]
    
    print("\n🧪 Running test cases...")
    print("-" * 60)
    
    for i, test_case in enumerate(test_cases, 1):
        print(f"\n📋 Test {i}: {test_case['description']}")
        print(f"Query: {test_case['query']}")
        print(f"Expected Agent: {test_case['expected_agent']}")
        
        try:
            # Process the query
            result = await orchestrator.process_query(test_case['query'])
            
            print(f"Actual Agent: {result['agent']}")
            print(f"Response: {result['response'][:200]}...")
            
            # Check if the correct agent was used
            if test_case['expected_agent'] in result['agent'].lower():
                print("✅ PASS - Correct agent used")
            else:
                print("❌ FAIL - Incorrect agent used")
                
        except Exception as e:
            print(f"❌ ERROR: {str(e)}")
        
        print("-" * 40)
    
    print("\n🎉 Testing completed!")


if __name__ == "__main__":
    asyncio.run(test_agent_system())
