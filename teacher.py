def create_plan(a):
    topics = [
        t.strip() for t in a.get("syllabus", "").replace("\n", ",").split(",")
        if t.strip()
    ]

    if not topics:
        topics = ["Prepare lesson content", "Class revision"]

    tasks = [
        {"time": "8:00 AM", "task": "Review today's lesson objectives"},
        {"time": "9:00 AM", "task": f"Prepare teaching materials for {a.get('subjects', 'your subject')}"},
    ]

    for i, topic in enumerate(topics):
        tasks.append({
            "time": f"{10 + i}:00 AM",
            "task": f"Prepare and teach: {topic}"
        })

    tasks.extend([
        {"time": "3:00 PM", "task": "Evaluate student understanding"},
        {"time": "4:00 PM", "task": "Prepare the next lesson"}
    ])

    return {
        "title": "Teacher's Content-Based Timetable",
        "content": {
            "department": a.get("department", ""),
            "classes": a.get("classes", ""),
            "subjects": a.get("subjects", ""),
            "topics": topics,
            "tip": "Adjust each session according to your actual class timetable."
        },
        "tasks": tasks
    }