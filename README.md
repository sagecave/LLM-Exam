# Venv Setup
py -m venv venv
venv\Scripts\activate

# After setting up venv direct over to the studyhelper folder and install requirements
pip install -r requirements.txt

# To run the workflow you can for example use this command:
python -c "from studyhelper.crew import Studyhelper; Studyhelper().crew().kickoff(inputs={'subject': 'LLM', 'num_questions': '10', 'difficulty': 'medium'})"

Link til crew ai doc install:
https://docs.crewai.com/en/installation 