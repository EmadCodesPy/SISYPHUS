"""This module contains a class meant for loading the model+tokenizer into memory generating responses to prompts"""
from transformers import AutoModelForSeq2SeqLM, AutoTokenizer
from typing import Dict
from torch import Tensor

# model = AutoModelForSeq2SeqLM.from_pretrained('google-t5/t5-small', local_files_only=True)
# tokenizer = AutoTokenizer.from_pretrained('google-t5/t5-small', local_files_only=True)

# input_ids = tokenizer.encode('summarize this text in one sentence: For this assignment, you will work with a real-life data set. The goal is to explore the data, formulate a research question, and answer it using the methods and techniques learned in this course. You are encouraged to be creative in your approach and to reflect critically on your use of AI tools throughout the assignment.', return_tensors='pt')

# outputs = model.generate(input_ids, min_length=20, max_length=80, num_beams=8, no_repeat_ngram_size=3, length_penalty=2, early_stopping=True)
# decoded = tokenizer.decode(outputs[0], skip_special_tokens=True)
# print(decoded)

class ModelLoader:
    """Load the model+tokenizer into memory once and instantiate it."""
    def __init__(self, model_name: str) -> None:
        """Initialize the model and tokenizer.
        Args:
            model_name (str): The name of the model you want to load.
        Returns:
            None
        """
        self.model = AutoModelForSeq2SeqLM.from_pretrained(model_name, local_files_only=True)
        self.tokenizer = AutoTokenizer.from_pretrained(model_name, local_files_only=True)
    
    def tokenize(self, prompt: str) -> Dict[str, Tensor]:
        """Tokenize your prompt and return it as a pytorch Tensor Dict.
        Args:
            prompt (str): The string of your prompt.
        Returns:
            inputs (Dict[str,Tensor]): Dictionary of Tensor dict with input_ids and attention_mask.
        """
        inputs = self.tokenizer.encode(prompt, return_tensors='pt')
        return inputs
    
    def generate(self, input: Dict[str, Tensor]) -> str:
        """Generates the model response and decodes it.
        Args:
            input (Dict[str,Tensor]): Dictionary of Tensor dict with input_ids and attention_mask.
        Returns:
            decoded_response (str): The string of the model response
        """
        outputs = self.model.generate(input, min_length=20, max_length=100, num_beams=8, no_repeat_ngram_size=3, length_penalty=2, early_stopping=True)
        decoded = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
        return decoded
