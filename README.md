# Incident Management System

## Overview

The Incident Management System is a command-line application developed in Python using object-oriented programming principles.

The system allows users to create, manage, assign and close incidents. It was developed as part of a programming assignment to demonstrate the use of classes, objects, methods and data encapsulation in solving a real-world business problem.

## How to run the program

### Option 1: Run the Compiled Executable (Windows)

A standalone Windows executable (.exe) is available via **GitHub Releases**.

1. Navigate to https://github.com/hugh85/incident-management-system/releases.
2. Under the latest release, expand **Assets** and download `incident_management.exe`.
3. Double-click `incident_management.exe` to launch the application.

> **Note on Windows Defender:** Windows may display a *"Windows protected your PC"* security prompt. To run the program, click **More info** and then select **Run anyway**.

### Option 2: Run from Source Code (Cross-Platform)

1. **Clone the repository:**
   ```bash
   git clone https://github.com/hugh85/incident-management-system.git
   cd incident-management-system
   ```

3. **Run the application:**
   ```bash
   python incident_management.py
   ```

## Features

- Create incidents
- View open incidents
- Assign incidents to support agents
- Close incidents
- Display incident details
- Generate unique incident IDs

## Technologies Used

- Python 3.x
- Object-Oriented Programming (OOP)

## Classes

### Incident

Stores incident information including:

- Incident ID
- User Name
- Description
- Status
- Assigned Agent

### User

Stores User details and assigned incidents.
- User ID
- Name

### SupportAgent(User)

Stores support agent details and assigned incidents.
- Instance of User class
- User ID
- Name
- Incidents

### IncidentManager()

Provides functionality for managing incidents and system operations.

## Screenshots

Start

<img width="460" alt="start" src="https://github.com/user-attachments/assets/99acee95-24bc-4ddc-b39b-35026c525a6a" />

Options for User role

<img width="460" alt="user_options" src="https://github.com/user-attachments/assets/72eb3cc0-acfa-4876-86e8-9505d4e78d10" />

Capture Incident

<img width="460" alt="capture_incident" src="https://github.com/user-attachments/assets/bd3ee69e-5ef2-47e3-9353-a89f941de56f" />

Support Manager Options

<img width="460" alt="support_manager_options" src="https://github.com/user-attachments/assets/75324d13-df29-4349-8ff8-5850ec752d60" />

View unassigned incidents

<img width="460" alt="view_unassigned-incidents" src="https://github.com/user-attachments/assets/bd0d013e-ffd1-4ec6-9cdd-b0b2b83bf41d" />

Select agent to assign to incident

<img width="460" alt="select_agent" src="https://github.com/user-attachments/assets/8de3a4e0-b4be-4546-bab1-e4a00fe5dcc9" />

View open incidents

<img width="856" height="131" alt="view_open_incidents" src="https://github.com/user-attachments/assets/bba5d46f-dda0-45dc-8d64-cbeca1ffd036" />
