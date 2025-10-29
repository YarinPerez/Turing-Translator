# Product Requirements Document: Turing Machine Translation Error Analysis

## 1. Introduction

This document outlines the product and technical requirements for the "Turing Machine" project. The project aims to measure the semantic drift that occurs when text is translated through a sequential chain of multiple languages and then back to the original language. By quantifying this drift, we can gain insights into the fidelity of modern translation models.

## 2. Problem & Objective

### 2.1. Problem Statement

Machine translation systems, while powerful, can introduce semantic errors, especially when translations are chained. It is difficult to quantify the extent of this "semantic drift." Understanding this drift is crucial for applications requiring high-fidelity translation.

### 2.2. Objective

The primary objective is to quantify the average translation error by comparing original English sentences with their final translated versions after passing through a multi-language translation pipeline (English → French → Hebrew → English).

## 3. Goals & Success Criteria

### 3.1. Goals

-   Generate or load a standardized dataset of 100 English sentences.
-   Translate each sentence through the entire pipeline.
-   Calculate the semantic similarity between the original and final sentences.
-   Determine the average translation error across the dataset.

### 3.2. Success Criteria

-   Successfully generate or validate 100 sentences, each containing 10-20 words.
-   Complete all translation steps for all 100 sentences without runtime errors.
-   Calculate cosine distance for all 100 original-final sentence pairs.
-   Report a final average error metric with basic statistical analysis.

## 4. Features & Requirements

### 4.1. Sentence Generation

-   **Requirement 1.1 (LLM Generation):** The system must be able to generate 100 English sentences using a large language model.
    -   Each sentence must be between 10 and 20 words.
    -   Topics should be random.
    -   The generated sentences must be saved to a file.
-   **Requirement 1.2 (File Loading):** The system must be able to load sentences from a pre-generated text or JSON file.
    -   It must validate that each sentence meets the 10-20 word count constraint.

### 4.2. Translation Pipeline

-   **Requirement 2.1:** For each sentence, the system must use the defined agents to perform the following sequential translations:
    1.  **Agent 1:** English → French
    2.  **Agent 2:** French → Hebrew
    3.  **Agent 3:** Hebrew → English

### 4.3. Semantic Analysis

-   **Requirement 3.1:** The system must encode the original and final English sentences into 384-dimensional vector embeddings.
-   **Requirement 3.2:** It must calculate the cosine similarity for each sentence pair and convert it to cosine distance (`1 - similarity`).
-   **Requirement 3.3:** It must calculate the average cosine distance across all 100 sentence pairs.

## 5. Technical Specifications

### 5.1. System Architecture

The system will be composed of three sequential translation agents:
1.  **Agent 1:** English → French Translator
2.  **Agent 2:** French → Hebrew Translator
3.  **Agent 3:** Hebrew → English Translator

### 5.2. Models & Libraries

-   **Translation Model:**
    -   **Model:** `facebook/nllb-200-3.3B` (No Language Left Behind)
    -   **Provider:** Hugging Face Transformers library
    -   **Language Codes:** `eng_Latn` (English), `fra_Latn` (French), `heb_Hebr` (Hebrew)
-   **Embedding Model:**
    -   **Model:** `sentence-transformers/all-MiniLM-L6-v2`
    -   **Provider:** Sentence Transformers library
-   **Core Libraries:**
    -   `transformers`
    -   `sentence-transformers`
    -   `torch`
    -   `numpy`

### 5.3. Execution Environment

The program must be executed within a `uv` virtual environment to ensure dependency isolation and reproducibility.

## 6. Evaluation & Metrics

### 6.1. Primary Metric

The primary evaluation metric will be **Cosine Distance**, which measures the semantic divergence between the original and final sentences.
-   **Range:** 0 to 2 (practically 0 to 1).
-   **Interpretation:**
    -   `0`: Perfect semantic preservation.
    -   `> 0`: Increasing semantic drift.

### 6.2. Reporting

The final output should include:
1.  The dataset of 100 original sentences.
2.  A log of all intermediate and final translations for each sentence.
3.  The calculated cosine distance for each sentence pair.
4.  The final average error (average cosine distance) for the entire dataset.

## 7. Research Questions (Future Scope)

While not required for the initial implementation, the project should be structured to potentially answer the following:
1.  What is the average semantic drift after three sequential translations?
2.  Which translation step contributes most to the error?
3.  Do certain sentence structures or topics preserve meaning better than others?
4.  How does sentence length correlate with translation error?
