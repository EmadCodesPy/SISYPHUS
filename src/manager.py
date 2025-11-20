"""This module contains a class that connects the functionality of data utils and the model"""
from .model_loader import ModelLoader
from .data_utils import DataUtils
from torch import Tensor
from typing import Dict


class Manager:
    """This class is for managing interactions with the model."""
    def __init__(self):
        """Initialize the model+tokenizer into memory."""
        self.manager = ModelLoader('google-t5/t5-small')
        self.model = self.manager.model
        self.tokenizer = self.manager.tokenizer
    
    def build_prompt(input_prompt: str, suffix: str = 'summarize: ') -> str:
        """Build the prompt meant to be passed to tokenizer, allows for custom instructions in suffix.
        Args:
            input_prompt (str): The main prompt to be asked.
            suffix (str): The instructions to pass to the model, 'summarize: ' by default.
        Returns:
            prompt (str): The string of the complete prompt.
        """
        clean_input_prompt = DataUtils.clean_text(input_prompt)
        prompt = suffix + clean_input_prompt
        return prompt
    
    async def get_response(self, prompt: str) -> str:
        """Passes the prompt to the model and generates a response.
        Args:
            prompt (str): The prompt to be passed to the model.
        Returns:
            output (str): The generated response of the model.
        """
        inputs: Dict[str, Tensor] = await self.manager.tokenize(prompt)
        output: str = await self.manager.generate(inputs)
        return output.strip()