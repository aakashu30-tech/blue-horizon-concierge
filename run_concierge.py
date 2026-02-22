import asyncio
import os
from dotenv import load_dotenv
 
load_dotenv()
 
async def run_pipeline(query: str) -> dict:
    """
    Main entry point for the concierge pipeline.
    Agents are imported and wired here progressively each week.
    """
    result = {
        "query":    query,
        "response": f"Pipeline placeholder for: {query}",
        "agent":    "none (Week 2 baseline)",
        "status":   "ok"
    }
    return result
 
async def main():
    test_queries = [
        "Is a Deluxe Suite available this weekend?",
        "What time does the spa close?",
        "What is the late checkout policy?",
    ]
    print("\n=== Blue Horizon Concierge — Pipeline Test ===")
    for query in test_queries:
        result = await run_pipeline(query)
        print(f"\nQ: {result['query']}")
        print(f"A: {result['response']}")
        print(f"Agent: {result['agent']}")
 
if __name__ == "__main__":
    asyncio.run(main())
