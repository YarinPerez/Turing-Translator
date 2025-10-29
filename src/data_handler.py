import json

def load_sentences_from_file(file_path):
    """
    Reads sentences from a text file, validating each for word count.
    
    Args:
        file_path (str): The path to the text file.

    Returns:
        list: A list of valid sentences.
    """
    valid_sentences = []
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            sentence = line.strip()
            if sentence:
                word_count = len(sentence.split())
                if 10 <= word_count <= 20:
                    valid_sentences.append(sentence)
                else:
                    print(f"Skipping invalid sentence (word count {word_count}): {sentence}")
    return valid_sentences

def save_results_to_json(results, file_path="results.json"):
    """
    Saves the detailed translation results to a JSON file.
    
    Args:
        results (dict): The dictionary containing the results.
        file_path (str): The output file path.
    """
    with open(file_path, 'w', encoding='utf-8') as f:
        json.dump(results, f, ensure_ascii=False, indent=4)

