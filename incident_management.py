# A basic incident management system for tracking and resolving incidents.

class Incident:
    def __init__(self, incident_id, description, status='Open', user=None, support_agent=None):
        self.incident_id = incident_id
        self.description = description
        self.status = status
        self.priority = 'Medium'
        self.user = user
        self.support_agent = support_agent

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
    def __init__(self, agents):
        self.agents = agents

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

    def create_incident(self, incident_id, description, status='Open', user=None, support_agent=None):
        incident = Incident(incident_id, description, status, user, support_agent)
        self.incidents.append(incident)
        #Add incident to the assigned support agent's list if a support agent is provided
        if support_agent:
            support_agent.assign_incident(incident)
        return incident
    
class CloseIncident:
    def close_incident(self, incident):
        incident.update_status('Closed')
        print()
        print(f"Incident {incident.incident_id} has been closed.")
class ViewOpenIncidents:
    def __init__(self, incident_manager):
        self.incident_manager = incident_manager

    def get_open_incidents(self):
        return [incident for incident in self.incident_manager.incidents if incident.status == 'Open']

def main():

    available_agents = [
        SupportAgent(1, "John Doe"), 
        SupportAgent(2, "Jane Smith"),
        SupportAgent(3, "Chris P Bacon")
    ]

    # Add incidents to the incident manager for demonstration purposes
    incident_manager = CreateIncident()
    incident_manager.create_incident("INC-001", "VPN gateway timeout", "Open", User(1, "Alice Johnson"), available_agents[0])
    incident_manager.create_incident("INC-002", "Email queue delay", "Open", User(2, "Bob Williams"), available_agents[1])
    incident_manager.create_incident("INC-003", "Password reset issue", "Open", User(3, "Charlie Brown"), available_agents[2])

    # Create a new incident
    def create_new_incident():
        incident_description = input("Enter incident description: ").strip()
        if not incident_description:
            print("Incident description cannot be empty.")
            return None

        try:
            user_id = int(input("Enter user ID: ").strip())
        except ValueError:
            print("Invalid user ID.")
            return None

        user_name = input("Enter user name: ").strip()
        if not user_name:
            print("User name cannot be empty.")
            return None

        user = User(user_id, user_name)

        incident_id = f"INC-{len(incident_manager.incidents) + 1:03d}"
        incident = incident_manager.create_incident(
            incident_id,
            incident_description,
            'Open',
            user
        )
        print()
        print(f"Incident {incident_id} created successfully.")
        return incident
    # Main Menu Options
    def display_options():
        print()
        print("Options:")
        print("1. Create a new incident")
        print("2. View open incidents")
        print("3. Assign a support agent to an incident")
        print("4. Close an incident")
        print("5. Exit")
        print()
    # Header and welcome message
    print()
    print("====================================================================")
    print(f"Welcome to the Incident Management System".upper().center(70))
    print("====================================================================")
    print("This system allows you to create, view, assign, and close incidents.")
    print("Created by: Hugh Campbell")

    # Main Loop for user interaction
    while True:
        display_options()
        option = str(input("Select an option: "))

        if option not in ['1', '2', '3', '4', '5', 'exit']:
            print("Invalid option. Please select a valid option.")
            continue
        if option == '1':
            # Create a new incident
            create_new_incident()
        elif option == '2':
            # View open incidents
            view_open_incidents = ViewOpenIncidents(incident_manager)
            open_incidents = view_open_incidents.get_open_incidents()
            if open_incidents:
                print("--------------------------------------------------")
                print("Open Incidents:")
                print("--------------------------------------------------")
                for incident in open_incidents:
                    print(f"Incident ID: {incident.incident_id}, User: {incident.user.name}, Support Agent: {incident.support_agent.name if incident.support_agent else 'Not assigned'}, Description: {incident.description}, Status: {incident.status}")
                # Future Enhancement: Add option to view details of a specific incident and update its status or priority.

            else:
                print("No open incidents.")
        elif option == '3':
                # Assign a support agent to an incident.
                view_open_incidents = ViewOpenIncidents(incident_manager)
                open_incidents = view_open_incidents.get_open_incidents()
                open_incidents = [incident for incident in open_incidents if incident.support_agent is None]
                if open_incidents:
                    print("--------------------------------------------------")
                    print("Unassigned Open Incidents:")
                    print("--------------------------------------------------")
                    for i, incident in enumerate(open_incidents):
                        print(f"Option {i + 1}. Incident ID: {incident.incident_id}, Description: {incident.description}")
                    print()
                    
                    while True:
                        try:
                            incident_to_assign = int(input("Select an incident via option number to assign a support agent: ")) - 1
                            if 0 <= incident_to_assign < len(open_incidents):
                                break
                            else:
                                print("Invalid incident number. Please try again.")
                        except ValueError:
                            print("Invalid input. Please enter a valid number.")
                    if 0 <= incident_to_assign < len(open_incidents):
                        print("--------------------------------------------------")
                        print("Available support agents:")
                        print("--------------------------------------------------")
                        for i, agent in enumerate(available_agents):
                            print(f"Option {i + 1}. Agent ID: {agent.user_id}, Name: {agent.name}")
                        print()
                        
                        while True:
                            try:
                                agent_to_assign = int(input("Select an agent via option number to assign: ")) - 1
                                if 0 <= agent_to_assign < len(available_agents):
                                    break
                                else:
                                    print("Invalid agent number. Please try again.")
                            except ValueError:
                                print("Invalid input. Please enter a valid number.")
                        if 0 <= agent_to_assign < len(available_agents):
                            assign_agent = AssignSupportAgent(available_agents)
                            assign_agent.assign_incident_to_agent(open_incidents[incident_to_assign], available_agents[agent_to_assign].user_id)
                            print()
                            print("Support agent assigned to incident.")
                        else:
                            print("Invalid agent number.")
                    else:
                        print("Invalid incident number.")
                else:
                    print("No open incidents to assign a support agent to.")
        elif option == '4':
            # Display a list of open incidents and prompt the user to select one to close.
            view_open_incidents = ViewOpenIncidents(incident_manager)
            open_incidents = view_open_incidents.get_open_incidents()
            if open_incidents:
                print("--------------------------------------------------")
                print("Open Incidents:")
                print("--------------------------------------------------")
                for i, incident in enumerate(open_incidents):
                    print(f"Option {i + 1}. Incident ID: {incident.incident_id}, Description: {incident.description}")
                print()
                
                while True:
                    try:
                        incident_to_close = int(input("Select an incident to close: ")) - 1
                        if 0 <= incident_to_close < len(open_incidents):
                            break
                        else:
                            print("Invalid incident number. Please try again.")
                    except ValueError:
                        print("Invalid input. Please enter a valid number.")
                if 0 <= incident_to_close < len(open_incidents):
                    close_incident = CloseIncident()
                    close_incident.close_incident(open_incidents[incident_to_close])
                else:
                    print("Invalid incident number.")
            else:
                print("No open incidents to close.")
        elif option == '5' or option.lower() == 'exit':
            print("Exiting the incident management system.")
            break

if __name__ == "__main__":
    main()