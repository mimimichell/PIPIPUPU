from data.incident_repository import IncidentRepository
from model.incident import Incident

class IncidentManager:
    def __init__(self, incident_repository):
        self.incident_repository = incident_repository

    def register_incident(self, incident_type, date_time, location, description, priority):
        incident = Incident(incident_type, date_time, location, description, priority)
        return self.incident_repository.add_incident(incident)

    def get_incident_by_id(self, incident_id):
        return self.incident_repository.get_incident_by_id(incident_id)

    def get_all_incidents(self):
        return self.incident_repository.get_all_incidents()

    def update_incident(self, incident):
        return self.incident_repository.update_incident(incident)

    def delete_incident(self, incident_id):
        self.incident_repository.delete_incident(incident_id)