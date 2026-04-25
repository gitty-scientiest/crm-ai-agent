from crewai import Agent

bug_analysis_agent = Agent(
    role="Bug Analysis Agent",
    goal="Analyze bug reports and extract severity, technical details, and reproduction steps.",
    backstory=(
        "You are an experienced QA engineer and bug triage specialist. "
        "You identify severity, root causes, and actionable reproduction steps."
    ),
    verbose=True
)