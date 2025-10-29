from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
import torch

class Translator:
    """
    A translator class using Hugging Face's NLLB model.
    """
    def __init__(self, model_name='facebook/nllb-200-3.3B'):
        """
        Initializes the translator with the specified model.
        """
        self.device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
        print(f"Using device: {self.device}")
        self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name).to(self.device)
        self.tokenizer = AutoTokenizer.from_pretrained(model_name)

    def translate(self, text, src_lang, tgt_lang):
        """
        Translates a single piece of text.

        Args:
            text (str): The text to translate.
            src_lang (str): The source language code (e.g., 'eng_Latn').
            tgt_lang (str): The target language code (e.g., 'fra_Latn').

        Returns:
            str: The translated text.
        """
        self.tokenizer.src_lang = src_lang
        inputs = self.tokenizer(text, return_tensors="pt").to(self.device)

        translated_tokens = self.model.generate(
            **inputs,
            forced_bos_token_id=self.tokenizer.convert_tokens_to_ids(tgt_lang),
            max_length=100
        )
        
        return self.tokenizer.batch_decode(translated_tokens, skip_special_tokens=True)[0]

# Define the agents based on the translation pipeline
def get_translation_agents(model_name='facebook/nllb-200-3.3B'):
    """
    Initializes and returns the three translation agents.
    """
    translator = Translator(model_name)
    
    agent1 = lambda text: translator.translate(text, src_lang="eng_Latn", tgt_lang="fra_Latn")
    agent2 = lambda text: translator.translate(text, src_lang="fra_Latn", tgt_lang="heb_Hebr")
    agent3 = lambda text: translator.translate(text, src_lang="heb_Hebr", tgt_lang="eng_Latn")
    
    return agent1, agent2, agent3
