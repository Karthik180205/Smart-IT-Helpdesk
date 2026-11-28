# Smart IT Helpdesk – Analytics & Assistant

**Python | SQL | Excel | JSON | Chatbot | RAG Concepts | Agentic AI | Git & GitHub**

## 1. Project Overview

The Smart IT Helpdesk Analytics & Assistant is a practical capstone project that demonstrates how different technologies can be used to analyse IT support tickets, monitor SLA performance, generate reports, and provide basic IT troubleshooting guidance.

The project uses a sample dataset containing 16 helpdesk tickets from four departments.

The main objective is to perform the same business analysis using Python, SQL, and Excel, and verify that the results are consistent across all three tools.

## 2. Business Problem

An organisation receives IT support requests from employees across different departments.

The IT support team needs to:

- Track total, open, and closed tickets.
- Monitor SLA performance.
- Identify tickets that breached SLA.
- Analyse ticket categories and departments.
- Calculate average resolution time.
- Prepare reports and dashboards.
- Provide basic troubleshooting guidance.

This project demonstrates how these requirements can be addressed using programming, database queries, spreadsheets, and introductory AI concepts.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis, calculations, and automation |
| SQL | Data retrieval, filtering, grouping, and aggregation |
| Excel | Formulas, PivotTables, and dashboards |
| JSON | Structured ticket requests and responses |
| Chatbot | FAQ-based troubleshooting |
| RAG Concepts | Understanding knowledge retrieval |
| Agentic AI Concepts | Rule-based classification and escalation |
| Git | Version control |
| GitHub | Project hosting and collaboration |
| GitHub Actions | Automated Python checks |

## 4. Dataset Information

The project uses a sample dataset containing 16 IT support tickets.

### Dataset Columns

| Column | Description |
|---|---|
| ticket_id | Unique ticket ID |
| employee | Employee who raised the ticket |
| department | Employee department |
| category | IT issue category |
| priority | Ticket priority |
| status | Open or Closed |
| resolution_hours | Time taken to resolve the ticket |
| sla_hours | Expected resolution time |

### Departments

- HR
- Finance
- IT
- Sales

### Ticket Categories

- Hardware
- Software
- Access
- Network

## 5. Project Work Completed

### Part A – Python Data Analysis

- Loaded and analysed helpdesk ticket records.
- Calculated total, open, and closed tickets.
- Analysed ticket categories and departments.
- Identified SLA breaches.
- Calculated average resolution hours.

### Part B – SQL Analysis

- Retrieved records using SELECT.
- Filtered data using WHERE.
- Used aggregate functions such as COUNT and AVG.
- Grouped records using GROUP BY.
- Analysed departments and categories.
- Calculated SLA breaches and average resolution time.

### Part C – Excel Reporting and Dashboard

- Organised helpdesk ticket data.
- Applied Excel formulas.
- Calculated ticket statistics.
- Identified SLA breaches.
- Created PivotTables.
- Analysed department-wise and category-wise ticket counts.
- Created a dashboard with KPI summaries and charts.

### Part D – JSON, Chatbot, RAG and Agentic AI Mini-Exercises

**D1 – JSON Ticket Request**

- Parsed JSON data using `json.loads()`.
- Extracted employee and ticket information.
- Created structured helpdesk responses.
- Converted Python dictionaries into JSON using `json.dumps()`.

**D2 – FAQ Knowledge Base Retrieval**

- Created a dictionary-based FAQ knowledge base.
- Used keyword matching to identify IT problems.
- Returned predefined troubleshooting guidance.
- Provided a fallback response when no verified answer was available.

**D3 – Rule-Based Agent Workflow**

- Classified IT problems into categories.
- Retrieved relevant FAQ guidance.
- Generated structured responses.
- Used escalation when guidance was unavailable.
- Returned agent responses in JSON format.

**Note:** These are self-contained learning exercises. They do not connect to an external LLM, API, vector database, or production helpdesk system.

### Part E – Cross-Tool Verification

Compared equivalent calculations from Python, SQL, and Excel.

| Metric | Expected Result |
|---|---:|
| Total Tickets | 16 |
| Open Tickets | 4 |
| Closed Tickets | 12 |
| SLA Breaches | 4 |
| Average Resolution Hours | 13.50 |
| Hardware Tickets | 4 |
| Software Tickets | 4 |
| Access Tickets | 4 |
| Network Tickets | 4 |
| HR Tickets | 4 |
| Finance Tickets | 4 |
| IT Tickets | 4 |
| Sales Tickets | 4 |

**Cross-Tool Verification: PASSED**

## 6. Key Business Findings

- Total support tickets: 16.
- Closed tickets: 12.
- Open tickets: 4.
- SLA breaches: 4.
- Average resolution time for closed tickets: 13.50 hours.
- Each department has 4 tickets.
- Each ticket category has 4 tickets.

## 7. Project Structure

```text
Smart-IT-Helpdesk/
│
├── README.md
├── helpdesk_python.py
├── helpdesk_sql.sql
├── helpdesk_excel.xlsx
├── helpdesk_ai_assistant.py
├── comparison_results.md
├── .gitignore
│
└── .github/
    └── workflows/
        └── python-ci.yml
```

## 8. How to Run the Project

### Python

Install Python 3 and run the scripts from the project directory.

```bash
python helpdesk_python.py
```

Run the AI concepts exercise:

```bash
python helpdesk_ai_assistant.py
```

These exercises use Python's built-in functionality and do not require an external AI API key.

### SQL

1. Open your SQL database tool.
2. Create the helpdesk database and ticket table.
3. Insert the sample ticket records.
4. Execute the SQL queries.
5. Review the analytical results.

### Excel

1. Open the Excel workbook.
2. Review the ticket data and formulas.
3. Check the PivotTables.
4. Open the dashboard to review KPIs and charts.

## 9. Project Limitations

- Uses sample helpdesk ticket data.
- Chatbot responses are based on predefined FAQ keywords.
- Agent workflow uses predefined rules.
- No external LLM or AI API is connected.
- No live company helpdesk integration is implemented.

## 10. Learning Outcomes

- Python programming and data analysis.
- SQL querying and data aggregation.
- Excel formulas, PivotTables, and dashboards.
- JSON parsing and structured responses.
- FAQ-based chatbot development.
- Basic RAG and Agentic AI concepts.
- Cross-tool verification.
- Git version control and GitHub project publishing.
- Introduction to GitHub Actions and Pull Requests.

## 11. Conclusion

The Smart IT Helpdesk Analytics & Assistant project demonstrates how Python, SQL, and Excel can be used together to analyse support tickets and produce consistent business reports.

It also introduces JSON processing, FAQ-based knowledge retrieval, and rule-based agent workflows.

The project provides practical experience in data analysis, reporting, automation, introductory AI concepts, and version control.

##git

##Git, GitHub and CI/CD

##Objective
To practise version control, collaborative development workflows and automated Python testing using Git, GitHub and GitHub Actions.

### Activities Completed

1. Initialized the local Git repository.
2. Configured `.gitignore` to exclude unnecessary files.
3. Created commits to track project changes.
4. Created and worked with feature branches.
5. Merged feature branch changes into `main`.
6. Created a GitHub repository and connected it to the local repository.
7. Pushed project files to GitHub.
8. Created a Pull Request and merged the feature branch.
9. Configured GitHub Actions using a YAML workflow.
10. Created Python unit tests using the `unittest` framework.
11. Identified and corrected a Wi-Fi classification issue.
12. Verified that the automated CI workflow completed successfully.

### CI/CD Verification

| Verification | Result |
|---|---|
| Python version setup | Successful |
| Python syntax compilation | Successful |
| Unit tests discovered | 6 |
| Unit tests passed | 6 |
| Unit tests failed | 0 |
| GitHub Actions workflow | Passed |

### Final Git Verification

Command:

```bash
git status
```

Output:

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

### Learning Outcomes

- Understood Git repository management and version control.
- Practised branching, committing, merging and pushing.
- Understood GitHub Pull Request workflows.
- Learned how to configure a basic CI pipeline.
- Practised automated testing with Python.
- Learned how to identify and resolve CI workflow failures.

### Conclusion

The Git and GitHub practical was completed successfully. The Smart IT Helpdesk project is available in the GitHub repository, and the GitHub Actions workflow successfully executed the Python syntax checks and all six unit tests.