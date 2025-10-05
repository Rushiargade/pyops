class ServiceNote:
    def __init__(self, service_name, note_text):
        self.service_name = service_name
        self.note_text = note_text

note = ServiceNote("api", "Post-deploy smoke passed.")
print("Service:", note.service_name)
print("Note:", note.note_text)

note.note_text = "Latency improving after deploy."
print("Updated note:", note.note_text)