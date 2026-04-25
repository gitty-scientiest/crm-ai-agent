from crewai import Task, Crew
from csv_reader_agent import csv_reader_agent
from classifier_agent import classifier_agent
from bug_analysis_agent import bug_analysis_agent
from ticket_creator_agent import ticket_creator_agent
from dotenv import load_dotenv
import subprocess
import streamlit as st
import pandas as pd
import sys
import os

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

# Load environment variables
load_dotenv()
# Paths
# Base directory of current file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Correct paths
app_reviews_path = os.path.join(BASE_DIR, "../../data/input/app_store_reviews.csv")
support_emails_path = os.path.join(BASE_DIR, "../../data/input/support_emails.csv")

# Normalize paths
app_reviews_path = os.path.abspath(app_reviews_path)
support_emails_path = os.path.abspath(support_emails_path)

# Read files using Python
app_reviews_df = pd.read_csv(app_reviews_path)
support_emails_df = pd.read_csv(support_emails_path)

# Convert small sample to text
app_reviews_text = app_reviews_df.head(5).to_string(index=False)
support_emails_text = support_emails_df.head(5).to_string(index=False)

# Task 1
read_task = Task(
    description=f"""
    Here are sample app store reviews:

    {app_reviews_text}

    Here are sample support emails:

    {support_emails_text}

    Summarize this feedback.
    """,
    expected_output="Summary of feedback.",
    agent=csv_reader_agent
)

# Task 2
classify_task = Task(
    description=f"""
    Classify the following feedback into:
    Bug / Feature Request / Praise / Complaint / Spam

    App Reviews:
    {app_reviews_text}

    Support Emails:
    {support_emails_text}
    """,
    expected_output="Classified feedback.",
    agent=classifier_agent
)

# Task 3
bug_task = Task(
    description=f"""
    Analyze only the bug-related feedback from the following:

    App Reviews:
    {app_reviews_text}

    Support Emails:
    {support_emails_text}

    For each bug:
    - Determine severity (Low / Medium / High / Critical)
    - Extract probable cause
    - Identify reproduction steps if possible
    """,
    expected_output="Detailed bug analysis report.",
    agent=bug_analysis_agent
)

# Task 4 - Ticket Creation\
ticket_task = Task(
    description="""
    Convert the analyzed bugs into Jira-style tickets.

    Each ticket should include:
    - Title
    - Description
    - Severity
    - Steps to Reproduce
    - Suggested Team (Backend / Frontend / Mobile / QA)
    """,
    expected_output="Structured engineering tickets.",
    agent=ticket_creator_agent
)

# Crew
crew = Crew(
    agents=[
        csv_reader_agent,
        classifier_agent,
        bug_analysis_agent,
        ticket_creator_agent
    ],
    tasks=[
        read_task,
        classify_task,
        bug_task,
        ticket_task
    ],
    verbose=True
)

if __name__ == "__main__":
    result = crew.kickoff()
    print("\n=== FINAL OUTPUT ===\n")
    print(result)