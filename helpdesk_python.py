tickets = [
    {"ticket_id": 101, "employee": "Rahul", "department": "HR", "category": "Hardware", "priority": "High", "status": "Closed", "resolution_hours": 6, "sla_hours": 8},
    {"ticket_id": 102, "employee": "Priya", "department": "Finance", "category": "Software", "priority": "Medium", "status": "Closed", "resolution_hours": 30, "sla_hours": 24},
    {"ticket_id": 103, "employee": "Amit", "department": "IT", "category": "Access", "priority": "High", "status": "Open", "resolution_hours": None, "sla_hours": 4},
    {"ticket_id": 104, "employee": "Neha", "department": "Sales", "category": "Network", "priority": "Critical", "status": "Closed", "resolution_hours": 5, "sla_hours": 4},
    {"ticket_id": 105, "employee": "Rohan", "department": "HR", "category": "Software", "priority": "Low", "status": "Closed", "resolution_hours": 20, "sla_hours": 48},
    {"ticket_id": 106, "employee": "Anjali", "department": "Finance", "category": "Hardware", "priority": "Medium", "status": "Closed", "resolution_hours": 12, "sla_hours": 24},
    {"ticket_id": 107, "employee": "Arjun", "department": "Sales", "category": "Access", "priority": "High", "status": "Closed", "resolution_hours": 3, "sla_hours": 4},
    {"ticket_id": 108, "employee": "Meera", "department": "IT", "category": "Network", "priority": "Medium", "status": "Open", "resolution_hours": None, "sla_hours": 8},
    {"ticket_id": 109, "employee": "Kabir", "department": "Finance", "category": "Access", "priority": "Critical", "status": "Closed", "resolution_hours": 10, "sla_hours": 8},
    {"ticket_id": 110, "employee": "Isha", "department": "HR", "category": "Network", "priority": "Low", "status": "Closed", "resolution_hours": 40, "sla_hours": 48},
    {"ticket_id": 111, "employee": "Dev", "department": "IT", "category": "Hardware", "priority": "High", "status": "Closed", "resolution_hours": 9, "sla_hours": 8},
    {"ticket_id": 112, "employee": "Sara", "department": "Sales", "category": "Software", "priority": "Medium", "status": "Closed", "resolution_hours": 18, "sla_hours": 24},
    {"ticket_id": 113, "employee": "Nikhil", "department": "Finance", "category": "Network", "priority": "High", "status": "Open", "resolution_hours": None, "sla_hours": 12},
    {"ticket_id": 114, "employee": "Pooja", "department": "HR", "category": "Access", "priority": "Medium", "status": "Closed", "resolution_hours": 7, "sla_hours": 8},
    {"ticket_id": 115, "employee": "Vikram", "department": "IT", "category": "Software", "priority": "Critical", "status": "Closed", "resolution_hours": 2, "sla_hours": 4},
    {"ticket_id": 116, "employee": "Tara", "department": "Sales", "category": "Hardware", "priority": "Low", "status": "Open", "resolution_hours": None, "sla_hours": 24}
]
 
# Print all ticket ids using loop
for ticket in tickets:
    print(ticket["ticket_id"])
 
# Total number of tickets
total_tickets = len(tickets)
print("Total:", total_tickets)
 
# Count Open tickets and Closed tickets
open_count = 0
closed_count = 0
for ticket in tickets:
    if ticket["status"] == "Open":
        open_count += 1
    elif ticket["status"] == "Closed":
        closed_count += 1
print("Open Tickets:", open_count)
print("Closed Tickets:", closed_count)
 
 
#Priority count
priority_count = {}
for t in tickets:
    priority=t["priority"]
    priority_count[priority]= priority_count.get(priority,0)+1
print(priority_count)
 
 
#Department count.
 
department_count = {}
for ticket in tickets:
    department = ticket["department"]
    department_count[department]=department_count.get(department,0)+1
print(department_count)
 
 
#category count.
category_count = {}
for ticket in tickets:
    category = ticket["category"]
    category_count[category]=category_count.get(category,0)+1
print(category_count)
 
 
# Calculate the average resolution time using Closed tickets only.
closed_hours = [ t["resolution_hours"] for t in tickets if t["status"]=="Closed"] 

average_resolution = sum(closed_hours)/len(closed_hours)
print("Average:", round(average_resolution,2))


# Find all closed tickets that breached the SLA. Apply the rule resolution_hours > sla_hours.
sla_breaches = []
for ticket in tickets:
    if (
        ticket["status"] == "Closed"
        and ticket["resolution_hours"] > ticket["sla_hours"]
    ):
        sla_breaches.append(ticket["ticket_id"])
 
print("SLA Breached Ticket IDs:", sla_breaches)
print("Total SLA Breaches:", len(sla_breaches))
 

# Display the employee name and ticket ID for every Critical ticket.
for t in tickets:
    if t["priority"] == "Critical":
        print(t["employee"], t["ticket_id"])
        
# Write a function count_by_status(tickets, status) that returns the count for a supplied status.
 
def count_by_status(tickets, status):
    count = 0
    for ticket in tickets:
        if ticket["status"] == status:
            count += 1
    return count
 
open_tickets = count_by_status(tickets, "Open")
closed_tickets = count_by_status(tickets, "Closed")
 
print("Open Tickets:", open_tickets)
print("Closed Tickets:", closed_tickets)
 
 
# Write a function get_sla_breaches(tickets) that returns a list of breached ticket IDs.
 
def get_sla_breaches(tickets):
    breached_ids = []
    for ticket in tickets:
        if (
            ticket["status"] == "Closed"
            and ticket["resolution_hours"] > ticket["sla_hours"]
        ):
            breached_ids.append(ticket["ticket_id"])
    return breached_ids
 
breach_list = get_sla_breaches(tickets)
print("SLA Breached Tickets:", breach_list)
 
# Write a function department_summary(tickets) that returns ticket counts by department.
 
def department_summary(tickets):
    summary = {}
    for ticket in tickets:
        department = ticket["department"]
        if department in summary:
            summary[department] += 1
        else:
            summary[department] = 1
    return summary
department_report = department_summary(tickets)
print("Department Summary:")
print(department_report)
 
 
# Handle an invalid status input gracefully, for example 'Pending'.
 
def count_by_status(tickets, status):
    valid_statuses = ["Open", "Closed"]
    if status not in valid_statuses:
        print("Invalid status. Please enter Open or Closed.")
        return 0
    count = 0
    for ticket in tickets:
        if ticket["status"] == status:
            count += 1
    return count
 
print("Open Tickets:", count_by_status(tickets, "Open"))
print("Closed Tickets:", count_by_status(tickets, "Closed"))
print("Pending Tickets:", count_by_status(tickets, "Pending"))
 
 
# Create a dictionary called report containing total, open, closed, SLA breaches and average resolution hours.
 
total = len(tickets)
open_tickets = count_by_status(tickets, "Open")
closed_tickets = count_by_status(tickets, "Closed")
sla_breaches = len(get_sla_breaches(tickets))
total_resolution_hours = 0
 
for ticket in tickets:
    if ticket["status"] == "Closed":
        total_resolution_hours += ticket["resolution_hours"]
average_resolution = total_resolution_hours / closed_tickets
report = {
    "total": total,
    "open": open_tickets,
    "closed": closed_tickets,
    "SLA breaches": sla_breaches,
    "average resolution hours": average_resolution
}
print("Helpdesk Performance Report:")
print(report)
 
 
# Convert into JSON
import json
json_report = json.dumps(report, indent=4)
print(json_report)
 
 