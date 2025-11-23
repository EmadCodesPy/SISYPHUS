"""This module contains a class that connects the functionality of data utils and the model"""
from .data_utils import DataUtils
from gradio_client import Client
import threading
import httpx
import time

class Manager:
    
    def __init__(self, client_url: str):
        self.client_url = client_url
        self.client = None
        self._lock = threading.Lock()
        threading.Thread(target=self._boot_client, daemon=True).start()
        
    def _boot_client(self):
        """Boots up the client, meant for internal use only and runs on instance creation"""
        while True:
            try:
                with self._lock:
                    self.client = Client(self.client_url)
                print('Client connected!')
                break
            except httpx.RequestError:
                print('Client not ready')
                time.sleep(20)

    def get_client(self, timeout: int = 60) -> None:
        """Ensures that there is a connection to the client to communicate with the API.
        Args:
            timeout (int): The seconds you want to wait before you raise a timeout error, 60s by default
        Returns:
            None
        """
        start = time.time()
        while True:
            with self._lock:
                if self.client is not None:
                    return self.client
                if time.time() - start > timeout:
                    raise TimeoutError(f'Client not ready after {timeout}s')
                time.sleep(0.5)
    
    def build_prompt(self, input_prompt: str, suffix: str = 'summarize:') -> str:
        """Build the prompt meant to be passed to tokenizer, allows for custom instructions in suffix.
        Args:
            input_prompt (str): The main prompt to be asked.
            suffix (str): The instructions to pass to the model, 'summarize: ' by default.
        Returns:
            prompt (str): The string of the complete prompt.
        """
        clean_input_prompt = DataUtils.clean_text(input_prompt)
        prompt = suffix + ' ' + clean_input_prompt
        return prompt
    
    def get_response(self, prompt: str) -> str:
        """Gets the response of the model from the API.
        Args:
            prompt (str): The prompt to pass to the model.
        Returns:
            respnse (str): The response from the model.
        """
        client = self.get_client()
        response = client.predict(prompt=prompt, api_name="/predict")
        return response
