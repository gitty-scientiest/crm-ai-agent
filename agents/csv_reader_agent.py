from crewai import Agent

csv_reader_agent = Agent(
    role="CSV Reader Agent",
    goal="Read and parse app store reviews and support emails from CSV files",
    backstory=(
        "You are an expert in reading structured and unstructured CSV datasets "
        "and preparing them for downstream processing."
    ),
    verbose=True
)