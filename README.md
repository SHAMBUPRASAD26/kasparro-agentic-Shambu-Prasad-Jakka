Kasparro – Agentic Content Generation System

This repository contains a modular, multi-agent content generation system built for a single product dataset: GlowBoost Vitamin C Serum. The system processes the dataset and automatically produces three structured and machine-readable JSON pages. These generated pages are:

faq.json – Frequently Asked Questions page

product_page.json – Detailed Product Description page

comparison_page.json – Comparison page between GlowBoost and a fictional structured Product B

The purpose of the project is to demonstrate engineering depth through agent-based system design, orchestration, reusable logic blocks, template-driven JSON creation, and clean automation flow. The project intentionally avoids UI development, prompting shortcuts, APIs, databases, external research, and Docker.

Tech Stack:
The project is built using Python 3.x. It runs entirely offline and does not require any external services, APIs, databases, or containers.

Project Structure:
data – contains the input file product_data.json
src/models – contains the internal Product model
src/blocks – contains reusable content logic blocks for question generation, FAQ responses, product details, and comparison
src/templates – contains the templates defining the JSON structure for the three generated pages
src/agents – contains the agents that each handle one dedicated task in the pipeline
src/orchestrator.py – controls and executes the full agent workflow
src/main.py – entry point of the program
output – stores the generated JSON files after execution
docs/projectdocumentation.md – contains the full documentation including problem statement, scope, solution overview, and system design

How the System Works:

The Parsing Agent reads the product_data.json file and maps the raw fields into an internal Product model.

The Question Agent generates categorized user questions based only on the data available in the dataset.

The FAQ Agent uses reusable FAQ logic blocks together with the FAQ template to build the FAQ JSON page.

The Product Page Agent generates a detailed product description JSON page using product content blocks and the product template.

The Comparison Agent introduces a fictional structured Product B (as allowed by the assignment) and builds a comparison page using comparison logic and a comparison template.

The orchestrator runs all agents in the correct order and stores the JSON outputs inside the output folder.

Running the Project:
Open the project in Visual Studio Code or any IDE of your choice.
(Optionally) activate the Python virtual environment if you created one.
Execute the following command from the project root directory:
python -m src.main
After execution, the JSON files faq.json, product_page.json, and comparison_page.json will appear inside the output folder automatically.

Repository Naming Requirement:
As instructed in the assignment, the GitHub repository name follows this format:
kasparro-ai-agentic-content-generation-system-shambu-prasad-jakka

Purpose of the Project:
The project demonstrates production-style engineering principles including modularity, abstraction, agentic workflows, reusability, orchestration, structured data handling, and extendability. It is designed as a scalable solution where new content pages can be introduced simply by adding a new logic block, a new template, and a new agent and then registering that agent inside the orchestrator.

End of README.