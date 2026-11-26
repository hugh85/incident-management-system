# Incident Management System

## Overview

The Incident Management System is a command-line application developed in Python using object-oriented programming principles.

The system allows users to create, manage, assign and close incidents. It was developed as part of a programming assignment to demonstrate the use of classes, objects, methods and data encapsulation in solving a real-world business problem.

## Problem Statement

Technical incidents are currently being reported from multiple streams (Email, Phone and In-person).  Incidents are not always assigned to a support agent resulting in delays and operational disruption. E Corp needs a single digital system to improve incident management.

This application provides a simple solution for managing incidents within a support environment.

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

### SupportAgent

Stores support agent details and assigned incidents.

### IncidentManager

Provides functionality for managing incidents and system operations.

## Installation

1. Clone the repository:

```bash
git clone https://github.com/hugh85/incident-management-system.git
