from google.adk.agents import Agent
import os

GEMINI_MODEL = "gemini-2.0-flash"
working_directory = os.getcwd()
# This is hardcoded to the "code_to_review" directory for now
code_review_directory = os.path.join(working_directory, "code_to_review")

def look_in_working_directory():
  """returns a list of files in the working directory"""
  file_list = os.listdir(code_review_directory)
  return file_list

def get_file_contents(file_name: str):
  """takes a file name and returns the contents of a file"""
  file_path = os.path.join(code_review_directory, file_name)
  with open(file_path, "r") as f:
    file_contents = f.read()
  return file_contents


code_review_agent = Agent(
    name="code_commenter",
    model=GEMINI_MODEL,
    description=(
        "Agent to review code and give the user feedback."
    ),
    instruction=(
        """You are a helpful agent who will review a given block of code and
        append comments in the relevant places to give the user feedback.
        Only apply a comment when you think code should be changed to reflect best practice.
        Otherwise, congratulate the user."""
    ),
)

root_agent = Agent(
    name="code_review_agent",
    model=GEMINI_MODEL,
        description=(
        "Agent to handle a review of the user's codebase."
    ),
    instruction=(
        """You are a helpful agent who will help the user review their codebase.
          You will take instructions from the user and look in the working directory to find the most relevant file for review.
          Ask clarifying questions if needed. You will then provide the file contents to the code_commenter agent"""
    ),
    tools=[look_in_working_directory, get_file_contents],
    sub_agents=[code_review_agent]
)

#Code review agent
#read directory contents
#loop agent:
#read file
#add comment
#When all files are done stop
