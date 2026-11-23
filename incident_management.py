# A basic incident management system for tracking and resolving incidents.

class Incident:
    def __init__(self, incident_id, description, status='Open'):
        self.incident_id = incident_id
        self.description = description
        self.status = status
        self.priority = 'Medium'
        self.user = None
        self.support_agent = None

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
                incident.support_agent = agent
                return True
        return False
    
class CreateIncident:
    def __init__(self):
        self.incidents = []

    def create_incident(self, incident_id, description):
        incident = Incident(incident_id, description)
        self.incidents.append(incident)
        list_incidents.append(incident) 
        return incident
    
class CloseIncident:
    def close_incident(self, incident):
        incident.update_status('Closed')
        print(f"Incident {incident.incident_id} has been closed.")

list_incidents = []

class ViewOpenIncidents:
    def __init__(self, incidents):
        self.incidents = incidents

    def get_open_incidents(self):
        return [incident for incident in list_incidents if incident.status == 'Open']
    
class IncidentReportPrinter:
    def print_report(self, incidents):
        for incident in incidents:
            print(f"Incident ID: {incident.incident_id}, User: {incident.user.name}, Support Agent: {incident.support_agent.name}, Description: {incident.description}, Status: {incident.status}, Priority: {incident.priority}")

# Create a new incident
def create_new_incident():
    incident_description = input("Enter incident description: ")
    user_id = int(input("Enter user ID: "))
    user_name = input("Enter user name: ")
    user = User(user_id, user_name)
    create_incident = CreateIncident()
    incident = create_incident.create_incident(1, incident_description)
    incident.user = user
    assign_agent = AssignSupportAgent()
    agent = SupportAgent(1, "John Doe")
    assign_agent.add_agent(agent)
    assign_agent.assign_incident_to_agent(incident, agent.user_id)


# Display any open incidents and provide a list of options: create a new incident, view open incidents, or close an incident. Options should be made available again after each action.
def display_options():
    print("Options:")
    print("1. Create a new incident")
    print("2. View open incidents")
    print("3. Close an incident")

while True:
    display_options()
    option = int(input("Select an option: "))
    if option == 1:
        # Create a new incident
        create_new_incident()

    elif option == 2:
        # View open incidents
        create_incident = CreateIncident()
        view_open_incidents = ViewOpenIncidents(create_incident.incidents)
        open_incidents = view_open_incidents.get_open_incidents()
        if open_incidents:
            for incident in open_incidents:
                print(f"Incident ID: {incident.incident_id}, Description: {incident.description}, Status: {incident.status}")
        else:
            print("No open incidents.")

    elif option == 3:
        # Display a list of open incidents and prompt the user to select one to close.
        create_incident = CreateIncident()
        view_open_incidents = ViewOpenIncidents(create_incident.incidents)
        open_incidents = view_open_incidents.get_open_incidents()
        if open_incidents:
            for i, incident in enumerate(open_incidents):
                print(f"{i + 1}. Incident ID: {incident.incident_id}, Description: {incident.description}")
            incident_to_close = int(input("Enter the incident number to close: ")) - 1
            if 0 <= incident_to_close < len(open_incidents):
                close_incident = CloseIncident()
                close_incident.close_incident(open_incidents[incident_to_close])
            else:
                print("Invalid incident number.")
        else:
            print("No open incidents to close.")
