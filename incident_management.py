# A basic incident management system for tracking and resolving incidents.

class Incident:
    def __init__(self, incident_id, description, status='Open'):
        self.incident_id = incident_id
        self.description = description
        self.status = status
        self.priority = 'Medium'

    def update_status(self, new_status):
        self.status = new_status
    
    def update_priority(self, new_priority):
        self.priority = new_priority

class User:
    def __init__(self, user_id, name):
        self.user_id = user_id
        self.name = name

class SupportAgent(User):
    def __init__(self, user_id, name):
        super().__init__(user_id, name)
        self.assigned_incidents = []

    def assign_incident(self, incident):
        self.assigned_incidents.append(incident)

class AssignSupportAgent:
    def __init__(self):
        self.agents = []

    def add_agent(self, agent):
        self.agents.append(agent)

    def assign_incident_to_agent(self, incident, agent_id):
        for agent in self.agents:
            if agent.user_id == agent_id:
                agent.assign_incident(incident)
                return True
        return False
    
class CreateIncident:
    def __init__(self):
        self.incidents = []

    def create_incident(self, incident_id, description):
        incident = Incident(incident_id, description)
        self.incidents.append(incident)
        return incident
    
class CloseIncident:
    def close_incident(self, incident):
        incident.update_status('Closed')

class ViewOpenIncidents:
    def __init__(self, incidents):
        self.incidents = incidents

    def get_open_incidents(self):
        return [incident for incident in self.incidents if incident.status == 'Open']


# Usage example     

create_incident = CreateIncident()
incident = create_incident.create_incident(1, "Sample incident description")

assign_agent = AssignSupportAgent()
agent = SupportAgent(1, "John Doe")
assign_agent.add_agent(agent)

assign_agent.assign_incident_to_agent(incident, 1)

# View open incidents
view_open_incidents = ViewOpenIncidents(create_incident.incidents)
open_incidents = view_open_incidents.get_open_incidents()

# Close the incident
close_incident = CloseIncident()
close_incident.close_incident(incident)
