def create_plan(a):
    subjects = [s.strip() for s in a.get("subjects", "").split(",") if s.strip()]
    difficult = a.get("difficult", "Difficult subject")

    if not subjects:
        subjects = ["Main subject", "Revision"]

    tasks = []
    slots = ["6:00 AM", "7:00 AM", "5:00 PM", "6:00 PM", "7:00 PM"]

    for i, subject in enumerate(subjects):
        tasks.append({
            "time": slots[i % len(slots)],
            "task": f"Study {subject}"
        })

    tasks.extend([
        {"time": "8:00 PM", "task": f"Revise difficult topic: {difficult}"},
        {"time": "8:30 PM", "task": "Practice questions and review"}
    ])

    return {
        "title": "Personalized Student Study Plan",
        "content": {
            "goal": a.get("goal", ""),
            "exam_date": a.get("exam_date", ""),
            "study_tip": "Use short focused study sessions and take regular breaks."
        },
        "tasks": tasks
    }