from crewai import Agent

classifier_agent = Agent(
    role="Feedback Classifier Agent",
    goal="Classify feedback into Bug, Feature Request, Praise, Complaint, or Spam",
    backstory=(
        "You are an NLP expert specialized in understanding user feedback "
        "and assigning the correct category."
    ),
    verbose=True
)