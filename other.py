def create_plan(a):
    tasks = [
        {"time": "Morning", "task": "Review your personal goals"},
        {"time": "Late morning", "task": "Complete one important activity"},
        {"time": "Afternoon", "task": "Work on your main goal"},
        {"time": "Evening", "task": "Complete remaining activities"},
        {"time": "Night", "task": "Review your day and plan tomorrow"}
    ]

    return {
        "title": "Personal Daily Planner",
        "content": {
            "goal": a.get("goal", ""),
            "activities": a.get("activities", ""),
            "available_time": a.get("available_time", ""),
            "challenge": a.get("challenge", ""),
            "tip": "Keep your plan realistic and make room for rest."
        },
        "tasks": tasks
    }