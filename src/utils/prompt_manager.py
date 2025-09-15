import os
from pathlib import Path


class PromptManager:
    def __init__(self, prompts_folder: str = "prompts"):
        self.prompts_folder = Path(prompts_folder)
        if not self.prompts_folder.is_absolute():
            project_root = Path(__file__).parent.parent.parent
            self.prompts_folder = project_root / self.prompts_folder

        self.prompts_folder.mkdir(exist_ok=True)

    def get_prompt(self, prompt_name: str) -> str:
        prompt_file = self.prompts_folder / f"{prompt_name}.txt"

        if not prompt_file.exists():
            raise FileNotFoundError(f"Prompt file not found: {prompt_file}")

        with open(prompt_file, 'r', encoding='utf-8') as f:
            return f.read().strip()
