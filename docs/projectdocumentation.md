Agentic Content Generation System – GlowBoost Vitamin C Serum

Problem Statement

The objective of this assignment is to design and implement a modular, multi-agent automation system that takes a small structured product dataset (GlowBoost Vitamin C Serum) and automatically generates three structured, machine-readable content pages in JSON format. The required output pages are:
• FAQ Page
• Product Description Page
• Comparison Page (GlowBoost versus a fictional Product B)
The emphasis of the project is on system architecture, agent-based modularity, orchestration, reusable content logic blocks, and template-based JSON generation. The goal is engineering design rather than user interface or domain expertise.

Solution Overview

Input:
A single product dataset provided in data/product_data.json.

Processing:
• The ParsingAgent reads the dataset and converts it into an internal Product model.
• The QuestionAgent generates categorized user questions using available product fields.
• The FAQAgent builds the FAQ page using logic blocks and the FAQ template.
• The ProductPageAgent builds a structured product description page from product data.
• The ComparisonAgent compares GlowBoost with a fictional Product B and generates the comparison page.

Output:
• output/faq.json
• output/product_page.json
• output/comparison_page.json

All outputs are created as machine-readable JSON files with well-defined structure.

Scopes and Assumptions

• All information about GlowBoost comes only from the provided dataset.
• No external research, APIs, or additional domain knowledge is introduced.
• Product B is fictional but structured with name, ingredients, benefits, and price, as permitted in the assignment.
• The focus is on engineering design rather than UI development or external integrations.
• The system runs locally in Python without databases, Docker, or cloud services.

System Design

4.1 High-Level Components

Models:
The Product model represents the internal structure of the product data.

Logic Blocks (src/blocks):
• question_blocks: Generates categorized user questions based on product attributes.
• faq_blocks: Converts product and question data into FAQ items (question-answer pairs).
• product_blocks: Builds product summary, benefit, usage, and safety descriptions.
• comparison_blocks: Creates a fictional Product B and performs feature-wise comparison.

Templates (src/templates):
• faq_template: Defines the JSON structure for the FAQ page.
• product_template: Defines the JSON structure for the product description page.
• comparison_template: Defines the JSON structure for the comparison page.

Agents (src/agents):
• ParsingAgent: Converts raw JSON into a Product model.
• QuestionAgent: Takes the Product model and returns categorized questions.
• FAQAgent: Takes categorized questions and the Product model to generate the FAQ JSON page.
• ProductPageAgent: Takes the Product model and generates the product description JSON page.
• ComparisonAgent: Takes the Product model and generates the comparison JSON page using fictional Product B.

Orchestrator (src/orchestrator.py):
Controls the pipeline by executing the agents in sequence and saving the generated JSON files.

4.2 Orchestration Flow (Step Pipeline)

Step 1: ParsingAgent reads data/product_data.json and produces a Product model.
Step 2: QuestionAgent receives the Product model and generates categorized user questions (informational, usage, safety, purchase, comparison, and additional).
Step 3: FAQAgent receives categorized questions and the Product model and generates faq.json using logic blocks and a template.
Step 4: ProductPageAgent receives the Product model and generates product_page.json using logic blocks and a template.
Step 5: ComparisonAgent receives the Product model, creates fictional Product B, performs comparison using logic blocks and a template, and generates comparison_page.json.

4.3 Agentic Design

• Each agent performs one dedicated responsibility with clearly defined input and output.
• There is no global shared state. All data flows through explicit function parameters and return values.
• The orchestrator forms a step pipeline that represents the automation graph and controls execution order.
• The design makes the behavior easy to trace, test, and extend.

4.4 Extensibility

The architecture allows new page types to be added without modifying existing agents. To introduce a new page, one would only need to:
• create new relevant logic blocks
• create a new page template
• create a new agent
• add that agent call to the orchestrator

Because the system separates models, logic blocks, templates, and agents, it remains modular, scalable, and maintainable for future extension.