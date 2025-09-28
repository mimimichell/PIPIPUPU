class IncidentRepository:
    def __init__(self):
        self.incidents = []
        self.next_id = 1

    def add_incident(self, incident):
        incident.id = self.next_id
        self.incidents.append(incident)
        self.next_id += 1
        print(
            f"Добавлен инцидент с ID: {incident.id}, всего инцидентов: {len(self.incidents)}")  # Добавляем отладочный вывод
        return incident

    def get_incident_by_id(self, incident_id):
        for incident in self.incidents:
            if incident.id == incident_id:
                return incident
        return None

    def get_all_incidents(self):
        return self.incidents

    def update_incident(self, incident):
        for i, existing_incident in enumerate(self.incidents):
            if existing_incident.id == incident.id:
                self.incidents[i] = incident
                return True
        return False

    def delete_incident(self, incident_id):
        self.incidents = [incident for incident in self.incidents if incident.id != incident_id]