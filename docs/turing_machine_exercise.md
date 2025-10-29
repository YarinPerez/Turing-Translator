# Turing Machine Translation Error Analysis

## Project Overview

This project measures the semantic drift that occurs when text is translated through multiple languages in a sequential chain, then back to the original language.

## Objective

Quantify the average translation error by comparing original English sentences with their final translated versions after passing through a multi-language translation pipeline.

## Architecture

The "Turing Machine" consists of three sequential translation agents:

1. **Agent 1:** English → French translator
2. **Agent 2:** French → Hebrew translator
3. **Agent 3:** Hebrew → English translator

## Technical Specifications

### Translation Model
- **Model:** `facebook/nllb-200-3.3B`
- **Provider:** Meta's No Language Left Behind (NLLB)
- **Access:** Hugging Face Transformers library
- **Purpose:** Perform all three translation steps in the pipeline

### Embedding Model
- **Model:** `sentence-transformers/all-MiniLM-L6-v2`
- **Dimensions:** 384
- **Provider:** Sentence Transformers library
- **Purpose:** Convert text to vector representations for similarity comparison

## Methodology

### 1. Sentence Generation
**Option A: Generate using an LLM**
- Generate 100 English sentences using an LLM (e.g., GPT, Claude, Gemini)
- **Constraint:** Each sentence must contain between 10 and 20 words
- **Topics:** Random topics (no specific domain restrictions)
- Save generated sentences to a file for reproducibility

**Option B: Load from pre-generated file**
- Read 100 pre-generated English sentences from a text file
- **File format:** One sentence per line, or JSON array
- **Validation:** Verify each sentence contains 10-20 words
- Use this option for consistent testing or if LLM access is limited

### 2. Translation Pipeline
For each of the 100 sentences:
```
Original English → French → Hebrew → Final English
```

### 3. Semantic Similarity Measurement
- Encode both original and final English sentences into 384-dimensional vectors
- Calculate cosine similarity between each original-final sentence pair
- Convert to cosine distance: `distance = 1 - cosine_similarity`

### 4. Error Calculation
```
Average Error = (1/100) × Σ(cosine_distance_i) for i = 1 to 100
```

## Expected Outputs

1. **Dataset:** 100 original English sentences (10-20 words each)
2. **Translation Results:** All intermediate translations for each sentence
   - Original English
   - French translation
   - Hebrew translation
   - Final English translation
3. **Similarity Scores:** Cosine distance for each sentence pair
4. **Final Metric:** Average error across all 100 sentences

## Evaluation Metric

**Cosine Distance** measures the semantic divergence between original and final sentences:
- **Range:** 0 to 2 (in practice, typically 0 to 1)
- **Interpretation:**
  - 0 = Perfect semantic preservation (identical meaning)
  - Closer to 0 = Lower error, better translation quality
  - Higher values = Greater semantic drift

## Implementation Requirements

### Python Libraries
```
transformers
sentence-transformers
torch
numpy
```

### Language Codes (NLLB)
- English: `eng_Latn`
- French: `fra_Latn`
- Hebrew: `heb_Hebr`

## Research Questions

1. What is the average semantic drift after three sequential translations?
2. Which translation step (EN→FR, FR→HE, or HE→EN) contributes most to error?
3. Do certain sentence structures or topics preserve meaning better?
4. How does sentence length correlate with translation error?

## Success Criteria

- Successfully generate 100 valid sentences (10-20 words)
- Complete all translations without errors
- Calculate cosine distances for all 100 sentence pairs
- Report the average error with statistical analysis