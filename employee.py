def create_plan(a):
    tasks = [
        {"time": "Start of work", "task": "Review priorities and plan the day"},
        {"time": "Morning", "task": "Work on the most important responsibility"},
        {"time": "Midday", "task": "Check progress and take a short break"},
        {"time": "Afternoon", "task": "Complete pending tasks"},
        {"time": "End of work", "task": "Review achievements and plan tomorrow"}
    ]

    return {
        "title": "Personalized Employee Work Plan",
        "content": {
            "role": a.get("role", ""),
            "responsibilities": a.get("responsibilities", ""),
            "challenge": a.get("challenge", ""),
            "goal": a.get("goal", ""),
            "motivation": "Progress is built one manageable task at a time. Your effort today is a step towards your goal.",
            "suggestion": "Break large responsibilities into smaller tasks and prioritize them."
        },
        "tasks": tasks
    }