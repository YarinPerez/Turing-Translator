from sentence_transformers import SentenceTransformer, util
import numpy as np

class SemanticComparer:
    """
    A class for comparing the semantic similarity of sentences.
    """
    def __init__(self, model_name='sentence-transformers/all-MiniLM-L6-v2'):
        """
        Initializes the semantic comparer with the specified model.
        """
        self.model = SentenceTransformer(model_name)

    def get_embeddings(self, sentences):
        """
        Converts a list of sentences to their vector embeddings.

        Args:
            sentences (list): A list of sentences.

        Returns:
            numpy.ndarray: The sentence embeddings.
        """
        return self.model.encode(sentences, convert_to_tensor=False)

    def calculate_cosine_distance(self, embedding1, embedding2):
        """
        Calculates the cosine distance between two embeddings.
        Distance = 1 - Cosine Similarity.

        Args:
            embedding1 (numpy.ndarray): The first embedding.
            embedding2 (numpy.ndarray): The second embedding.

        Returns:
            float: The cosine distance.
        """
        similarity = util.cos_sim(embedding1, embedding2)
        distance = 1 - similarity.item()
        return distance

def calculate_average_error(distances):
    """
    Calculates the average of a list of distances.
    """
    if not distances:
        return 0
    return np.mean(distances)
