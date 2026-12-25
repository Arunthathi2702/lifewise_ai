def create_plan(a):
    tasks = [
        {"time": "As scheduled", "task": "Confirm your appointment with the clinic"},
        {"time": "Before appointment", "task": "Prepare your questions for the doctor"},
        {"time": "Before appointment", "task": "Keep relevant medical documents ready"},
        {"time": "After appointment", "task": "Record the doctor's instructions"}
    ]

    return {
        "title": "Patient Appointment Organizer",
        "content": {
            "specialty": a.get("specialty", ""),
            "location": a.get("location", ""),
            "appointment_date": a.get("appointment_date", ""),
            "notes": a.get("notes", ""),
            "notice": "This organizer does not diagnose conditions or recommend treatment. Follow your qualified clinician's advice."
        },
        "tasks": tasks
    }