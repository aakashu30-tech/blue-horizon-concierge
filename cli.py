import asyncio
import os
from dotenv import load_dotenv
from rich.console import Console
from rich.panel import Panel
 
load_dotenv()
console = Console()
 
async def handle_query(user_input: str) -> str:
    """
    Placeholder dispatcher — routes to the appropriate agent.
    Week 3 will add booking_agent, Week 4 search_agent.
    """
    return f"[Week 2 placeholder] You asked: '{user_input}'"
 
async def main():
    console.print(Panel(
        "[bold cyan]Blue Horizon AI Concierge[/bold cyan]\n[dim]Type your query. Type exit to quit.[/dim]",
        title="🏨 Welcome",
        border_style="blue"
    ))
 
    while True:
        try:
            user_input = input("\n🧑 Guest: ").strip()
            if user_input.lower() in ("exit", "quit", "q"):
                console.print("[yellow]Goodbye![/yellow]")
                break
            if not user_input:
                continue
 
            response = await handle_query(user_input)
            console.print(f"[green]🤖 Concierge:[/green] {response}")
 
        except KeyboardInterrupt:
            console.print("\n[yellow]Session ended.[/yellow]")
            break
 
if __name__ == "__main__":
    asyncio.run(main())
