# Turing Machine Translation Error Analysis

This project measures the semantic drift that occurs when text is translated through multiple languages in a sequential chain, then back to the original language.

It uses a "Turing Machine" of translators (English → French → Hebrew → English) to quantify the average translation error by comparing original English sentences with their final translated versions.

## Project Structure

```
/
├── docs/
│   ├── prd.md
│   └── tasks.md
├── src/
│   ├── data_handler.py
│   ├── semantic.py
│   └── translation.py
├── main.py
├── requirements.txt
├── sentences.txt
└── README.md
```

## How It Works

The project operates in a sequential pipeline to measure semantic drift.

### 1. Sentence Loading
The process begins by reading a list of English sentences from the `sentences.txt` file. Each sentence is validated to ensure it contains between 10 and 20 words, as specified in the project requirements.

### 2. The Translation Pipeline
Each valid sentence is passed through a chain of three translation "agents." All three agents use the same underlying translation model, but are configured for different language pairs.

-   **Translation Model:** `facebook/nllb-200-3.3B`
    -   **Purpose:** A powerful multilingual translation model from Meta AI that can handle hundreds of languages. It performs all the translation tasks in the pipeline.

-   **Agent 1 (English → French):** Translates the original English sentence into French.
-   **Agent 2 (French → Hebrew):** Takes the French output and translates it into Hebrew.
-   **Agent 3 (Hebrew → English):** Takes the Hebrew output and translates it back into English. This final output is the sentence that will be compared against the original.

### 3. Semantic Analysis
To numerically measure the "semantic drift," the original English sentence is compared to the final, back-translated English sentence.

-   **Embedding Model:** `sentence-transformers/all-MiniLM-L6-v2`
    -   **Purpose:** This model converts sentences into high-dimensional vector representations (embeddings). Sentences with similar meanings will have vectors that are closer together in the vector space.

The original and final sentences are both converted into 384-dimensional vectors.

### 4. Error Calculation
The semantic difference is quantified using **Cosine Distance**.

1.  **Cosine Similarity** is calculated between the two sentence vectors. This value ranges from -1 to 1, where 1 means the vectors are identical.
2.  This is converted to **Cosine Distance** using the formula: `distance = 1 - similarity`.
3.  The resulting distance (typically between 0 and 1) represents the semantic error. A value of `0` means perfect semantic preservation, while a higher value indicates greater drift.

Finally, the average of all the cosine distances is calculated to produce the single, final "Average Error" metric for the entire dataset.

## Setup & Installation

This project uses `uv` for virtual environment and package management.

1.  **Create the virtual environment:**
    ```bash
    uv venv
    ```

2.  **Activate the environment:**
    -   On Windows:
        ```bash
        .venv\Scripts\activate
        ```
    -   On macOS/Linux:
        ```bash
        source .venv/bin/activate
        ```

3.  **Install dependencies:**
    ```bash
    uv pip install -r requirements.txt
    ```
    *Note: This will download the required models, which can be several gigabytes in size. The initial setup may take a while.*

## How to Run

Once the setup is complete, run the main analysis script from the root directory:

```bash
python main.py
```

The script will:
1.  Load the sentences from `sentences.txt`.
2.  Initialize the translation and semantic models.
3.  Process each sentence through the English → French → Hebrew → English pipeline.
4.  Calculate the cosine distance between the original and final sentence.
5.  Print the average error to the console.
6.  Save a detailed `results.json` file with all translations and scores.

### Using a Smaller Model

The default NLLB model (`facebook/nllb-200-3.3B`) is over 12GB. For faster testing or use on machines with less memory, you can switch to a smaller, distilled model.

In `main.py`, uncomment the line to use `nllb-200-distilled-600M`:

```python
if __name__ == "__main__":
    run_analysis(
        sentence_file="sentences.txt",
        model_name='facebook/nllb-200-distilled-600M' # Use smaller model
    )
```

## Example Run

### Console Output

```
(Turing-Translator) PS C:\25D\L14\Turing-Translator> python main.py
--- Starting Turing Machine Translation Error Analysis ---

[Phase 1/4] Loading sentences from sentences.txt...
Loaded 10 valid sentences.

[Phase 2/4] Initializing translation and semantic models...
Using device: cpu
Loading checkpoint shards: 100%|██████████████████████████████████████████████████████████████████████████| 3/3 [00:00<00:00, 34.81it/s]
Models initialized in 3.82 seconds.

[Phase 3/4] Running translation pipeline for each sentence...
  Processing sentence 1/10...
  Finished in 10.88s. Distance: 0.0886
  Processing sentence 2/10...
  Finished in 8.16s. Distance: 0.0754
  Processing sentence 3/10...
  Finished in 9.40s. Distance: 0.2995
  Processing sentence 4/10...
  Finished in 8.59s. Distance: 0.1240
  Processing sentence 5/10...
  Finished in 7.62s. Distance: 0.0460
  Processing sentence 6/10...
  Finished in 11.50s. Distance: 0.0350
  Processing sentence 7/10...
  Finished in 11.25s. Distance: 0.0396
  Processing sentence 8/10...
  Finished in 9.49s. Distance: 0.0426
  Processing sentence 9/10...
  Finished in 12.77s. Distance: 0.1011
  Processing sentence 10/10...
  Finished in 12.20s. Distance: 0.1593

[Phase 4/4] Calculating final results...

--- Analysis Complete ---
Average Cosine Distance (Error): 0.1011

Detailed results saved to results.json
```

### Generated `results.json`

```json
{
    "sentences": [
        {
            "original_english": "The quick brown fox jumps over the lazy dog near the river.",
            "french_translation": "Le renard brun rapide saute sur le chien paresseux près de la rivière.",
            "hebrew_translation": "השועל החום המהיר קופץ על הכלב העצל ליד הנהר.",
            "final_english": "The swift brown fox jumps on the lazy dog by the river.",
            "cosine_distance": 0.08861881494522095
        },
        {
            "original_english": "Technology has revolutionized the way we communicate with each other across the globe.",
            "french_translation": "La technologie a révolutionné la façon dont nous communiquons les uns avec les autres à travers le monde.",
            "hebrew_translation": "הטכנולוגיה שינתה את האופן שבו אנו מתקשרים זה עם זה ברחבי העולם.",
            "final_english": "Technology has changed the way we communicate with each other around the world.",
            "cosine_distance": 0.0754285454750061
        },
        {
            "original_english": "Despite the heavy rain, the dedicated team continued their work on the project.",
            "french_translation": "Malgré la pluie battante, l'équipe dévouée a continué son travail sur le chantier.",
            "hebrew_translation": "למרות הגשם הרסני, הצוות המוקדש המשיך בעבודה על הבניין.",
            "final_english": "Despite the devastating rain, the sanctuary team continued to work on the building.",
            "cosine_distance": 0.29954588413238525
        },
        {
            "original_english": "Artificial intelligence is rapidly changing various industries, from healthcare to finance.",
            "french_translation": "L'intelligence artificielle est en train de changer rapidement divers secteurs, de la santé à la finance.",
            "hebrew_translation": "בינה מלאכותית משנה במהירות מגוון של תחומים, החל בריאות ועד פיננסים.",
            "final_english": "AI is rapidly changing a variety of fields, from health to finance.",
            "cosine_distance": 0.12399601936340332
        },
        {
            "original_english": "The old library at the end of the street is a treasure trove of knowledge.",
            "french_translation": "La vieille bibliothèque au bout de la rue est un trésor de connaissances.",
            "hebrew_translation": "הספרייה הישנה בקצה הרחוב היא אוצר של ידע.",
            "final_english": "The old library down the street is a treasure trove of knowledge.",
            "cosine_distance": 0.04599112272262573
        },
        {
            "original_english": "She baked a delicious chocolate cake for her best friend's surprise birthday party.",
            "french_translation": "Elle a fait un délicieux gâteau au chocolat pour la fête surprise d'anniversaire de sa meilleure amie.",
            "hebrew_translation": "היא הכינה עוגת שוקולד טעימה למסיבת יום ההולדת הפתאומית של החברה הכי טובה שלה.",
            "final_english": "She made a delicious chocolate cake for her best friend's surprise birthday party.",
            "cosine_distance": 0.034954965114593506
        },
        {
            "original_english": "Many people enjoy hiking in the mountains to escape the busy city life.",
            "french_translation": "Beaucoup de gens aiment faire de la randonnée dans les montagnes pour échapper à la vie trépidante de la ville.",
            "hebrew_translation": "אנשים רבים אוהבים לטייל בהרים כדי להימלט מהחיי העירייה העמוסים.",
            "final_english": "Many people like to hike in the mountains to escape the busy city life.",
            "cosine_distance": 0.03958451747894287
        },
        {
            "original_english": "Learning a new language can be a challenging but very rewarding experience.",
            "french_translation": "Apprendre une nouvelle langue peut être une expérience difficile, mais très enrichissante.",
            "hebrew_translation": "לימוד שפה חדשה יכול להיות ניסיון קשה, אך גם מאוד מפרנס.",
            "final_english": "Learning a new language can be a difficult experience, but it can also be very rewarding.",
            "cosine_distance": 0.04264819622039795
        },
        {
            "original_english": "The solar system consists of the sun, eight planets, and countless other celestial bodies.",
            "french_translation": "Le système solaire est composé du soleil, de huit planètes et d'innombrables autres corps célestes.",
            "hebrew_translation": "מערכת השמש מורכבת מהשמש, שמונה כוכבי הלכת ומספרים לא סופיים של גופים שמימיים.",
            "final_english": "The solar system is made up of the sun, eight planets and an infinite number of celestial bodies.",
            "cosine_distance": 0.10105264186859131
        },
        {
            "original_english": "He carefully assembled the intricate model ship with patience and incredible precision.",
            "french_translation": "Il a soigneusement assemblé le modèle complexe de navire avec patience et une précision incroyable.",
            "hebrew_translation": "הוא הרכיב את הדגם המורכב של הספינה בזהירות, בסבלנות ובהגינות מדהימה.",
            "final_english": "He assembled the intricate model of the ship with care, patience and incredible fairness.",
            "cosine_distance": 0.1592625379562378
        }
    ],
    "average_error": 0.10110832452774048
}
```