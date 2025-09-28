class Incident:
    def __init__(self, incident_type, date_time, location, description, priority):
        self.incident_type = incident_type
        self.date_time = date_time
        self.location = location
        self.description = description
        self.priority = priority
        self.status = "Зарегистрировано"  # Default status
        self.media_files = []
        self.responsible_user = None
        self.id = None  # Will be assigned by the repository

    def __str__(self): # Для удобной отладки
        return f"Incident(id={self.id}, type={self.incident_type}, date={self.date_time})"

    def add_media_file(self, media_file):
        self.media_files.append(media_file)

    def set_responsible_user(self, user):
        self.responsible_user = user

    def change_status(self, new_status):
        self.status = new_status