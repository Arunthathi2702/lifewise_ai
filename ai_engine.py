
import random

CATEGORY_GUIDANCE = {
    "student": "You are helping a student with learning and study planning.",
    "teacher": "You are helping a teacher with lesson planning and teaching.",
    "patient": "You help organize appointments and prepare questions for clinicians. Never diagnose or prescribe.",
    "employee": "You help with work planning and productivity.",
    "job_seeker": "You help with placement and career preparation.",
    "other": "You help with personal organization and goals."
}

GENERAL_ANSWERS = {
    "hi": "Hello! Welcome to LIFEWISE AI. How can I help you today?",
    "hello": "Hello! It's great to have you here. What would you like to know?",
    "hey": "Hey! Welcome to LIFEWISE AI. How can I assist you?",
    "how are you": "I'm LIFEWISE AI, ready to help you with questions, planning and ideas!",
    "who are you": "I'm LIFEWISE AI, a personal planning assistant designed to help with everyday tasks, learning, productivity and goals.",
    "what is your name": "My name is LIFEWISE AI!",
    "your name": "I'm LIFEWISE AI, your personal planning assistant.",
    "what can you do": "I can help with study plans, teaching schedules, career preparation, productivity, goal setting and general questions.",
    "how to use": "Choose your category, answer the questions, generate your personalized plan and use the AI chat whenever you need guidance.",
    "how does this work": "LIFEWISE AI collects your preferences and goals, helps organize your plans and provides suggestions through the chat.",
    "what is your purpose": "My purpose is to make everyday planning easier by helping people organize their activities and goals.",
    "thank you": "You're welcome! I'm glad I could help.",
    "thanks": "You're welcome! Feel free to ask me anything.",
    "good morning": "Good morning! Start your day with a clear goal and a positive mindset.",
    "good afternoon": "Good afternoon! How can I help you make your day productive?",
    "good evening": "Good evening! Let's organize your plans for the day.",
    "good night": "Good night! Take some rest and prepare for a fresh start tomorrow.",
    "bye": "Goodbye! Keep learning, planning and growing!",
    "help": "I can help with planning, learning, productivity, career preparation, daily routines and personal goals.",
    "how to manage time": "Write down your tasks, identify priorities, assign time to each task and include short breaks.",
    "how to be productive": "Start with one important task, avoid unnecessary distractions and review your progress.",
    "how to stay motivated": "Set small achievable goals, track your progress and appreciate the effort you put in.",
    "how to set goals": "Choose a clear goal, divide it into smaller steps, set a realistic deadline and track your progress.",
    "daily routine": "A balanced routine can include learning or work, meals, physical activity, personal time and sufficient sleep.",
    "how to improve communication": "Practise speaking clearly, listen carefully, read regularly and express your ideas with confidence.",
    "how to improve confidence": "Prepare well, practise regularly, learn from mistakes and focus on gradual improvement.",
    "how to reduce stress": "Take a break, organize your responsibilities, talk to someone you trust and seek professional support if needed.",
    "how to learn faster": "Understand the basics, practise actively, explain what you learn in your own words and revise regularly.",
    "how to make decisions": "Identify your options, consider their advantages and disadvantages, and choose based on your priorities.",
    "how to solve problems": "Understand the problem, divide it into smaller parts, explore possible solutions and test one step at a time.",
    "what is ai": "Artificial Intelligence is technology that helps computers perform tasks such as understanding language, recognizing patterns and generating responses.",
    "what is lifewise ai": "LIFEWISE AI is a personal planning application that helps users organize their goals, schedules and everyday activities.",
    "can you make a timetable": "Yes! Choose your category and complete the questions to generate a plan based on your information.",
    "can you motivate me": "You don't have to achieve everything at once. Take one small step today and keep moving forward!",
    "tell me a fun fact": "Octopuses have three hearts! Nature is full of interesting surprises.",
    "tell me a joke": "Why did the computer go to the doctor? Because it had a virus!",
    "what is your goal": "My goal is to help people plan better, learn effectively and organize everyday life.",
    "are you human": "No. I'm an AI-based assistant created to provide information and planning support.",
    "do you remember me": "I can use the conversation context provided to me, but I may not remember every detail.",
    "can you help me": "Of course! Tell me what you are trying to achieve, and I'll suggest some practical steps."
}


CATEGORY_ANSWERS = {
    "student": {
        "exam": "Prepare a topic-wise revision schedule. Practise questions and review difficult concepts regularly.",
        "study": "Choose one subject, study a small topic, practise questions and revise what you learned.",
        "assignment": "Break the assignment into research, writing, checking and submission tasks.",
        "subject": "Tell me the subject and topic. I can help explain the concept in simple language."
    },
    "teacher": {
        "lesson": "Organize your lesson into learning objectives, topic explanations, activities and assessments.",
        "syllabus": "Divide the syllabus into units and topics, then assign realistic teaching periods.",
        "class": "Prepare a class plan with objectives, teaching materials, activities and a short review."
    },
    "patient": {
        "doctor": "Tell me the specialty and location you need. You can use the doctor search feature to find local listings. Verify credentials and availability with the clinic.",
        "appointment": "Keep your appointment date, clinician details and questions ready before the visit.",
        "medicine": "For medicine-related decisions, please follow your qualified clinician's advice. I cannot prescribe or change medication."
    },
    "employee": {
        "work": "List your responsibilities, prioritize urgent tasks and divide larger projects into manageable steps.",
        "productivity": "Try focused work sessions, reasonable breaks and a short end-of-day review.",
        "team": "Clear communication, shared responsibilities and regular updates can improve teamwork."
    },
    "job_seeker": {
        "interview": "Practise introducing yourself, describing your projects and answering common interview questions.",
        "resume": "Include your education, skills, projects, certifications and relevant achievements.",
        "placement": "Build a preparation routine covering aptitude, reasoning, verbal ability and technical fundamentals."
    },
    "other": {
        "goal": "Write down your goal, divide it into small tasks and set a realistic timeline.",
        "habit": "Start with a small repeatable action and track your progress consistently.",
        "planning": "List your activities, decide their priorities and organize them into a practical schedule."
    }
}


def ask_ai(message, category, history=None):

    text = message.lower().strip()
    text = text.replace("?", "").replace("!", "").replace(".", "")

    # Exact general questions
    for question, answer in GENERAL_ANSWERS.items():
        if text == question or text.startswith(question + " "):
            return answer

    # Category-specific questions
    category_answers = CATEGORY_ANSWERS.get(
        category,
        CATEGORY_ANSWERS["other"]
    )

    for keyword, answer in category_answers.items():
        if keyword in text:
            return answer

    # General keyword matching
    if any(word in text for word in ["motivat", "encourage", "inspire"]):
        return "Believe in your progress. Small consistent steps can help you achieve your goals!"

    if any(word in text for word in ["timetable", "schedule", "routine"]):
        return "I can help you organize a timetable. Tell me your activities, available time and goals."

    if any(word in text for word in ["time", "busy", "manage"]):
        return "Prioritize your important tasks, allocate suitable time and include breaks."

    if any(word in text for word in ["explain", "meaning", "definition"]):
        return "Please share the topic or word you want explained. I'll try to explain it in simple language."

    if any(word in text for word in ["idea", "project", "suggest"]):
        return "Tell me your interests and requirements. I can suggest practical ideas."

    if any(word in text for word in ["career", "job", "placement"]):
        return "Start by identifying your interests, building relevant skills and practising interview questions."

    if any(word in text for word in ["future", "goal", "dream"]):
        return "Think about what you want to achieve, identify the skills you need and create small action steps."

    return (
        "I understand you're asking about: " + message +
        "\n\nCould you share a little more detail? "
        "I can help with planning, learning, productivity, "
        "career preparation and everyday questions."
    )
