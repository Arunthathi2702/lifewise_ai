def create_plan(a):
    tasks = [
        {"time": "Morning", "task": "Practice numerical ability"},
        {"time": "Late morning", "task": "Practice logical reasoning"},
        {"time": "Afternoon", "task": "Learn and practice a job-related skill"},
        {"time": "Evening", "task": "Practice verbal ability"},
        {"time": "Night", "task": "Review interview questions and update your progress"}
    ]

    return {
        "title": "Career Preparation Plan",
        "content": {
            "qualification": a.get("qualification", ""),
            "skills": a.get("skills", ""),
            "target_job": a.get("target_job", ""),
            "goal": a.get("goal", ""),
            "tip": "Keep a record of your learning and practice consistently."
        },
        "tasks": tasks
    }