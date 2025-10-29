from src.data_handler import load_sentences_from_file, save_results_to_json
from src.translation import get_translation_agents
from src.semantic import SemanticComparer, calculate_average_error
import time

def run_analysis(sentence_file, model_name='facebook/nllb-200-3.3B'):
    """
    Runs the full translation error analysis.
    """
    print("--- Starting Turing Machine Translation Error Analysis ---")

    # 1. Load Sentences
    print(f"\n[Phase 1/4] Loading sentences from {sentence_file}...")
    original_sentences = load_sentences_from_file(sentence_file)
    if not original_sentences:
        print("No valid sentences found. Exiting.")
        return
    print(f"Loaded {len(original_sentences)} valid sentences.")

    # 2. Initialize Models
    print("\n[Phase 2/4] Initializing translation and semantic models...")
    start_time = time.time()
    agent1, agent2, agent3 = get_translation_agents(model_name)
    semantic_comparer = SemanticComparer()
    print(f"Models initialized in {time.time() - start_time:.2f} seconds.")

    # 3. Run Translation Pipeline
    print("\n[Phase 3/4] Running translation pipeline for each sentence...")
    results = {
        "sentences": [],
        "average_error": 0
    }
    distances = []

    for i, sentence in enumerate(original_sentences):
        start_time = time.time()
        print(f"  Processing sentence {i+1}/{len(original_sentences)}...")
        
        # Translate through the pipeline
        french_translation = agent1(sentence)
        hebrew_translation = agent2(french_translation)
        final_english = agent3(hebrew_translation)

        # Calculate semantic distance
        original_embedding = semantic_comparer.get_embeddings([sentence])
        final_embedding = semantic_comparer.get_embeddings([final_english])
        distance = semantic_comparer.calculate_cosine_distance(original_embedding, final_embedding)
        distances.append(distance)

        # Store results
        results["sentences"].append({
            "original_english": sentence,
            "french_translation": french_translation,
            "hebrew_translation": hebrew_translation,
            "final_english": final_english,
            "cosine_distance": distance
        })
        print(f"  Finished in {time.time() - start_time:.2f}s. Distance: {distance:.4f}")

    # 4. Calculate Final Error
    print("\n[Phase 4/4] Calculating final results...")
    average_error = calculate_average_error(distances)
    results["average_error"] = average_error
    print(f"\n--- Analysis Complete ---")
    print(f"Average Cosine Distance (Error): {average_error:.4f}")

    # Save detailed results to a file
    save_results_to_json(results)
    print(f"\nDetailed results saved to results.json")

if __name__ == "__main__":
    # Note: The default NLLB model is very large (12GB+).
    # For testing on a smaller scale, you can use 'facebook/nllb-200-distilled-600M'.
    run_analysis(
        sentence_file="sentences.txt",
        # model_name='facebook/nllb-200-distilled-600M' # Uncomment for a smaller model
    )
