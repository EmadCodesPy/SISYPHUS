"""This module contains a class that is meant to clean the data being passed to the model"""
import re

class DataUtils:
    """This is class cleans and formats all inputs"""
    @staticmethod
    def clean_text(text: str) -> str:
        """This function is mainly for cleaning user input to improve token usage and relevance for the model.
        Args:
            text (str): Text you would like to clean.
        Returns:
            text (str): The text after its been cleaned.
        """
        
        #remove any weird non ASCII text
        text = text.encode(encoding='ascii', errors='ignore').decode()
        
        #multiple punctuation
        text = re.sub(r'!+', '!', text)
        #extra whitespaces
        text = re.sub(r'[ \t]+', ' ', text)
        #paragaph breaks
        text = re.sub(r'\n\s+\n', '\n\n', text)
        #multiple commas
        text = re.sub(r'[,]+', ',', text)
        #multiple periods
        text = re.sub(r'[.]+', '.', text)    
        
        return text.strip()
    
    @staticmethod
    def normalize_text(text: str) -> str:
        """This function takes text and returns it after normalizing things like capital letters and grammar
        Args:
            text (str): The text that you want to normalize
        Returns:
            text (str): The text after its been normalized
        """
        pass