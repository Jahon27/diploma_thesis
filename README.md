# Generating Source Code from UML Diagrams

## Project Description

This project focuses on automated source code generation from UML diagrams.  
The aim of the thesis is to analyze possibilities of model-driven code generation and compare classical parser-based approaches with AI-assisted generation using Large Language Models (LLMs).

The implemented prototype processes UML diagrams exported from draw.io XML files and generates Python source code from:
- UML class diagrams
- UML sequence diagrams

The project combines:
- procedural parsing techniques,
- grammar-based parsing using ANTLR,
- intermediate textual representations,
- direct LLM-based code generation,
- and iterative code generation and repair using separate agents.

---

# Thesis Goals

- Analyze existing approaches for UML-based source code generation
- Study Model-Driven Development (MDD)
- Investigate parser generators and ANTLR
- Study AI-assisted code generation approaches
- Implement UML class diagram extraction
- Implement UML sequence diagram parsing
- Design intermediate SQD language
- Generate Python source code from UML diagrams
- Compare parser-based and AI-based approaches

---

# Current Progress

Implemented:
- UML class diagram XML extraction
- UML sequence diagram extraction
- Intermediate SQD language
- ANTLR grammar for sequence diagrams
- Visitor-based semantic analysis
- Python source code generation
- Initial support for:
  - method calls
  - return messages
  - self-calls
  - alt fragments
  - loop fragments
- Direct LLM-based Python generation through OpenRouter
- Evaluation of generated code against reference implementations, including syntax and UML fidelity
- LangGraph workflow with separate generation and repair agents and evaluator feedback

In Progress:
- Extended semantic analysis
- More advanced UML fragment support
- Comparison of parser-based, direct LLM, and agent-assisted generation
- Thesis writing, with a focus on the implementation and experimental evaluation

---

# Project Seminar 1 Progress

## Week 1 (20.02 – 26.02)
- Initial research on diploma thesis topic
- Study of UML diagrams and Model-Driven Development
- Search for scientific papers related to code generation
- Analysis of existing UML-to-code approaches

## Week 2 (27.02 – 05.03)
- Research on parser generators and ANTLR
- Study of grammar-based parsing techniques
- Analysis of UML sequence and class diagrams
- Investigation of draw.io XML structure

## Week 3 (06.03 – 12.03)
- Selection and study of scientific papers
- Research on AI-assisted code generation
- Investigation of ChatGPT and LLM-based approaches
- Comparison of parser-based and AI-based generation concepts

## Week 4 (13.03 – 19.03)
- Search and analysis of UML datasets
- Investigation of synthetic UML datasets
- Selection of datasets for future experiments and AI training

## Week 5 (20.03 – 26.03)
- Design of overall project architecture
- Definition of UML processing pipeline
- Preparation of Python project structure
- Setup of ANTLR environment

## Week 6 (27.03 – 02.04)
- Implementation of UML class diagram extractor
- XML parsing of draw.io class diagrams
- Extraction of classes, attributes, methods, and relationships

## Week 7 (03.04 – 09.04)
- Development of internal semantic model
- Initial Python code generation from UML class diagrams
- Testing on sample UML diagrams

## Week 8 (10.04 – 16.04)
- Design of intermediate SQD language
- Development of sequence diagram extraction
- Transformation of UML sequence diagrams into SQD format

## Week 9 (17.04 – 23.04)
- Creation of ANTLR grammar for SQD language
- Generation of lexer and parser using ANTLR4
- Implementation of visitor-based semantic analysis

## Week 10 (24.04 – 30.04)
- Development of sequence diagram code generator
- Generation of Python method calls from parsed sequence models
- Integration of parser pipeline components

## Week 11 (01.05 – 08.05)
- Extension of sequence diagram support
- Initial implementation of:
  - alt fragments
  - loop fragments
- Creation of experimental UML examples
- Preparation of thesis presentation and documentation

---

# Project Seminar 2 Progress

## Week 1 (01.09 – 06.09)
- Continued from the initial parser and LLM comparisons on the online shopping and user authentication examples
- Reviewed the evaluation criteria for syntax, classes, methods, attributes, calls, and control flow

## Week 2 (07.09 – 13.09)
- Worked on extending the UML test cases beyond the two initial examples
- Prepared additional class and sequence diagrams for comparing generated code

## Week 3 (14.09 – 20.09)
- Worked on using differences between generated and reference code as feedback for an LLM
- Prepared the first generation and repair workflow

## Week 4 (21.09 – 27.09)
- Added draw.io test cases and parser-generated Python examples
- Implemented the first agent runner, iteration state, feedback builder, and repair generator

## Week 5 (28.09 – 04.10)
- Worked on extracting structured class and sequence information from draw.io XML for the agent prompts
- Prepared the evaluation of additional test cases against reference implementations

## Week 6 (05.10 – 11.10)
- Implemented the first LangGraph workflow for generation, evaluation, feedback, and repair
- Saved intermediate code from agent runs and recorded parser and Gemini results for two additional cases

## Week 7 (12.10 – 18.10)
- Worked on separating initial code generation from feedback-driven repair
- Refined prompts and reviewed intermediate outputs for the shopping and order examples

## Week 8 (19.10 – 25.10)
- Refactored the workflow into dedicated generator and repair agents and simplified the runner and graph state
- Updated the shopping test case and grouped parser-generated outputs in a dedicated directory

## Week 9 (26.10 – 01.11)
- Reviewed the example runs and organized outputs from the parser, direct LLM, and agent-assisted workflows
- Worked on making the UML test cases easier to identify and compare

## Week 10 (02.11 – 08.11)
- Worked on expanding the diagram set with additional scenarios and preparing the corresponding Python generation examples

## Week 11 (09.11 – 15.11)
- Added class and sequence diagram pairs for dataset backup, parcel pickup, print batching, temperature processing, and warehouse shifts
- Saved the corresponding parser-generated Python examples and updated the default generation example

## Week 12 (16.11 – 22.11)
- Started drafting the thesis sections on the implementation and system architecture
- Worked on explaining how draw.io XML is converted into Python through the parser pipeline

## Week 13 (23.11 – 29.11)
- Continued writing about direct LLM generation and the agent workflow, including how evaluator feedback guides repair
- Reviewed related scientific papers to support the thesis methodology and comparison

## Week 14 (30.11 – 06.12)
- Worked on the experimental evaluation chapter, focusing on the test scenarios, reference implementations, and UML fidelity metrics
- Reviewed the saved results and worked on describing their limitations in the thesis

## Week 15 (07.12 – 11.12) 
- Continue drafting the thesis and revise the descriptions of the implementation and experimental setup
- Select representative diagrams, generated code, and evaluation results for the Project Seminar 2 pre-defense

---

# Planned Tasks

- Improve support for advanced UML sequence fragments
- Extend semantic validation
- Improve generated source code quality
- Add support for additional UML diagram types
- Extend the comparison of parser-based, direct LLM, and agent-assisted generation
- Investigate AI model training using UML datasets
- Evaluate the system on larger UML datasets
- Collaborate with fellow thesis student Lubos Dovicic, who is working on code-to-UML generation. Run representative UML class and sequence diagrams through the UML-to-Python pipeline, feed the generated Python into his code-to-UML pipeline, and compare the reconstructed diagrams with the originals to identify what each step preserves or loses.

---

# Technologies Used

- Python
- ANTLR4
- draw.io
- UML
- PlantUML
- XML
- Model-Driven Development (MDD)
- Large Language Models (LLMs)
- OpenRouter
- LangGraph

---

# Project Structure

```text
src/
├── agent/
├── ai_experiments/
├── antlr/
├── evaluation/
├── extractors/
├── generators/
├── outputs/
├── diagrams/
├── reference/
└── main.py
```

## Run the Web Demo

Open [demo.html](demo.html) in a browser. The page displays saved outputs and works offline without a server or an API key.

1. Choose a **Scenario**, such as **Online shopping** or **Dataset backup**.
2. Switch between **Class diagram** and **Sequence diagram** to inspect the inputs.
3. Choose an **Output** to view the generated Python. In **Online shopping**, try **Rule-based**, **Nemotron**, and **Agent iteration 0** and **1**.
4. Scroll to **Evaluation** to compare syntax, UML fidelity, call order, and conditions where scores are available. Use **Download Python** or **Download draw.io diagram** to save the selected file.

To rebuild the demo after updating the saved outputs, run the following from the repository root:

```bash
python demo/build.py
```

Then refresh `demo.html` in your browser.
