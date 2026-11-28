import json

def json_ticket():
    print("\n" + "=" * 55)
    print("D1 - JSON TICKET REQUEST")
    print("=" * 55)
    ticket_json = '''
    {
        "employee_id": 101,
        "department": "HR",
        "question": "My laptop is connected to Wi-Fi but internet is not working"
    }
    '''
    ticket = json.loads(ticket_json)

    print("Employee ID:", ticket["employee_id"])
    print("Department:", ticket["department"])
    print("Question:", ticket["question"])

    response = {
        "employee_id": ticket["employee_id"],
        "detected_category": "Network",
        "suggested_action": (
            "Check whether Wi-Fi is enabled, reconnect to the "
            "approved network, and restart the network adapter. "
            "Contact IT if the issue continues."
        )
    }

    response_json = json.dumps(response, indent=4)

    print("\nHelpdesk Response:")
    print(response_json)

faq = {

    "password": {
        "keywords": ["password", "reset"],
        "guidance": (
            "Use the company password reset portal. "
            "Never share your password with anyone."
        )
    },

    "wifi": {
        "keywords": ["wifi", "internet"],
        "guidance": (
            "Check whether Wi-Fi is enabled, reconnect to the "
            "approved network, and restart the network adapter. "
            "Contact IT if the issue continues."
        )
    },

    "software": {
        "keywords": ["software", "access"],
        "guidance": (
            "Raise an access request through the approved "
            "company service desk and include the business reason."
        )
    },

    "laptop": {
        "keywords": ["overheating", "laptop"],
        "guidance": (
            "Save your work, close unnecessary applications, "
            "keep ventilation areas clear and contact IT support "
            "if overheating continues."
        )
    },

    "account": {
        "keywords": ["locked", "account"],
        "guidance": (
            "Use the approved account unlock process or contact "
            "the IT service desk. Do not share passwords or "
            "one-time codes."
        )
    }
}
def search_faq(question):
    question = question.lower()
    question = question.replace("wi-fi", "wifi")
    question = question.replace("wi fi", "wifi")
    for topic, details in faq.items():
        for keyword in sorted(details["keywords"],key=len,reverse=True):
            if keyword in question:
                return details["guidance"]
    return None

def faq_retrieval():

    print("\n" + "=" * 55)
    print("D2 - FAQ KNOWLEDGE BASE RETRIEVAL")
    print("=" * 55)

    user_question = input("Enter your IT problem: ")
    guidance = search_faq(user_question)
    if guidance is not None:
        print("\nApproved Guidance:")
        print(guidance)
    else:
        print(
            "\nI could not find a verified answer. "
            "Please contact the IT service desk."
        )

def classify_issue(question):
    question = question.lower()
    question = question.replace("wi-fi", "wifi")
    question = question.replace("wi fi", "wifi")
    if (
        "wifi" in question
        or "internet" in question
        or "network" in question
    ):
        return "Network"

    elif (
        "password" in question
        or "account" in question
        or "locked" in question
        or "access" in question
    ):
        return "Access"

    elif (
        "laptop" in question
        or "overheating" in question
        or "hardware" in question
    ):
        return "Hardware"

    elif (
        "software" in question
        or "application" in question
    ):
        return "Software"

    else:
        return "Unknown"

def helpdesk_agent(question):
    category = classify_issue(question)
    guidance = search_faq(question)
    question_lower = question.lower()
    if (
        "laptop" in question_lower
        and "overheating" not in question_lower
    ):
        guidance = None
    if guidance is not None and category != "Unknown":

        result = {
            "category": category,
            "action": guidance,
            "status": "Guidance Found"
        }
    else:

        result = {
            "category": category,
            "action": "Please contact the IT service desk.",
            "status": "Escalation Required"
        }

    return result

def agent_workflow():

    print("\n" + "=" * 55)
    print("D3 - RULE-BASED AGENT WORKFLOW")
    print("=" * 55)

    user_question = input("Enter your IT problem: ")
    agent_response = helpdesk_agent(user_question)
    agent_json = json.dumps(agent_response, indent=4)
    print("\nAgent Response:")
    print(agent_json)

def main():

    print("=" * 55)
    print("SMART IT HELPDESK CAPSTONE")
    print("PART D - PYTHON PRACTICAL")
    print("=" * 55)

    json_ticket()
    faq_retrieval()
    agent_workflow()

    print("\n" + "=" * 55)
    print("PART D EXECUTION COMPLETED")
    print("=" * 55)

if __name__ == "__main__":
    main()
