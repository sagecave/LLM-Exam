# Venv Setup
py -m venv venv
venv\Scripts\activate

# After setting up venv direct over to the studyhelper folder and install requirements
pip install -r requirements.txt

# To run the workflow you can for example use this command:
python -c "from studyhelper.crew import Studyhelper; Studyhelper().crew().kickoff(inputs={'subject': 'LLM', 'num_questions': '10', 'difficulty': 'medium'})"

Link til crew ai doc install:
https://docs.crewai.com/en/installation 

---

## Project Summary

**LLM-Exam Study Helper** is a multi-agent AI system built with CrewAI that automatically generates interactive flashcard study materials. The system uses a 3-agent architecture:

1. **Frontend Developer Agent** - Creates HTML structure for flashcards using the KnowledgeReaderTool
2. **Stylist Designer Agent** - Generates CSS styling for visual design using the CSSWriterTool
3. **Backend Developer Agent** - Writes JavaScript for interactive flip animations using the JSWriterTool

**Key Features:**
- Generates customizable flashcards based on subject, number of questions, and difficulty level
- Creates interactive flip card animations with HTML, CSS, and JavaScript
- Uses local Ollama LLM (gpt-oss:120b-cloud) for cost-effective generation
- Sequential task execution ensuring coordinated output
- Outputs complete, standalone HTML study materials to the `/output` folder

**Usage:**
Pass custom parameters (subject, num_questions, difficulty) to generate study materials tailored to your learning needs. Perfect for creating self-paced study resources for any topic.


Sørg for at alle agent prompts indeholder ALLE 4 Ter (DONE)
Lav en ny agent som kigger alt materiale igennem (Document Analyzer) (DONE)
Optimer prompts så du ALTID retunere valid kode som compiler hver gang (DONE)
Undersøg om det forbedre resultat og tid hvis vi bruger styling framework
Finde nye modeller som matcher deres arbejds opgave
Ryd op i projekt slet unødvendige filer
