from crewai import Agent

ticket_creator_agent = Agent(
    role="Ticket Creator Agent",
    goal="Convert analyzed bugs into structured engineering tickets.",
    backstory=(
        "You are a product operations and engineering support specialist. "
        "You create concise and actionable bug tickets for development teams."
    ),
    verbose=True
)