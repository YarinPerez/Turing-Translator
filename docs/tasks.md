# Project Implementation Tasks: Turing Machine Translation Error Analysis

This document breaks down the tasks required to implement the project as defined in the [Product Requirements Document](prd.md).

## Phase 1: Project Setup & Environment

-   [ ] **Task 1.1: Initialize Project Structure**
    -   [ ] Create main project directory.
    -   [ ] Initialize a Git repository.

-   [ ] **Task 1.2: Set Up Virtual Environment**
    -   [ ] Initialize a `uv` virtual environment.
    -   [ ] Add a `.gitignore` file to exclude the environment directory (e.g., `.venv`).

-   [ ] **Task 1.3: Install Dependencies**
    -   [ ] Use `uv pip install` to add the required libraries:
        -   `transformers`
        -   `sentence-transformers`
        -   `torch`
        -   `numpy`
    -   [ ] Freeze dependencies into a `requirements.txt` file.

-   [ ] **Task 1.4: Create Core Scripts**
    -   [ ] Create a main application file (e.g., `main.py`).
    -   [ ] Create a directory for translation modules (e.g., `src/`).

## Phase 2: Sentence Data Handling

-   [ ] **Task 2.1: Implement Sentence Loading**
    -   [ ] Create a function to read sentences from a text file (one per line).
    -   [ ] Add a validation step to ensure each sentence has between 10 and 20 words.

-   [ ] **Task 2.2: Implement Sentence Generation (Optional)**
    -   [ ] Create a function to generate sentences using an LLM (e.g., via an API).
    -   [ ] Ensure generated sentences meet the 10-20 word constraint.
    -   [ ] Add functionality to save the generated sentences to a file.

-   [ ] **Task 2.3: Create Sample Data**
    -   [ ] Create a sample `sentences.txt` file with at least 10 valid sentences for testing.

## Phase 3: Translation & Embedding Pipeline

-   [ ] **Task 3.1: Implement Translation Agent Logic**
    -   [ ] Create a reusable class or function that initializes the `facebook/nllb-200-3.3B` model and tokenizer.
    -   [ ] This component should accept text, a source language code, and a target language code to perform translation.

-   [ ] **Task 3.2: Define Translation Agents**
    -   [ ] Instantiate or define **Agent 1** for English (`eng_Latn`) to French (`fra_Latn`) translation.
    -   [ ] Instantiate or define **Agent 2** for French (`fra_Latn`) to Hebrew (`heb_Hebr`) translation.
    -   [ ] Instantiate or define **Agent 3** for Hebrew (`heb_Hebr`) to English (`eng_Latn`) translation.

-   [ ] **Task 3.3: Implement Semantic Embedding**
    -   [ ] Create a function to initialize the `sentence-transformers/all-MiniLM-L6-v2` model.
    -   [ ] Create a function that takes one or more sentences and returns their vector embeddings.

## Phase 4: Main Application & Analysis

-   [ ] **Task 4.1: Develop Core Workflow**
    -   [ ] Write the main script logic to load the 100 input sentences.
    -   [ ] Loop through each sentence and pass it through the full translation pipeline (Agent 1 → Agent 2 → Agent 3).
    -   [ ] Store the original sentence, all intermediate translations, and the final English translation.

-   [ ] **Task 4.2: Implement Similarity Calculation**
    -   [ ] For each sentence, get the embeddings for the original and final English versions.
    -   [ ] Calculate the cosine similarity and convert it to cosine distance (`1 - similarity`).
    -   [ ] Store the distance score for each sentence pair.

-   [ ] **Task 4.3: Calculate Final Error Metric**
    -   [ ] After processing all sentences, calculate the average of all cosine distance scores.

## Phase 5: Reporting & Documentation

-   [ ] **Task 5.1: Implement Output Reporting**
    -   [ ] Create a function to format and display the final results as specified in the PRD (section 6.2).
    -   [ ] The output should clearly show the average error.
    -   [ ] The output should also include a detailed breakdown per sentence (original, translations, final, and score), potentially written to a `.json` or `.csv` file.

-   [ ] **Task 5.2: Create README**
    -   [ ] Write a `README.md` file.
    -   [ ] Include a project description, setup instructions (how to create the `uv` environment and install dependencies), and instructions on how to run the analysis.
