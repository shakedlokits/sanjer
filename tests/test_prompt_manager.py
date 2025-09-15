import pytest
import tempfile
import shutil
import sys
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))

from utils.prompt_manager import PromptManager


class TestPromptManager:

    @pytest.fixture
    def temp_dir(self):
        temp_dir = tempfile.mkdtemp()
        yield Path(temp_dir)
        shutil.rmtree(temp_dir)

    @pytest.fixture
    def prompt_manager_with_temp_dir(self, temp_dir):
        return PromptManager(prompts_folder=str(temp_dir / "prompts"))

    def test_init_creates_prompts_folder(self, temp_dir):
        prompts_folder = temp_dir / "test_prompts"
        assert not prompts_folder.exists()

        PromptManager(prompts_folder=str(prompts_folder))

        assert prompts_folder.exists()
        assert prompts_folder.is_dir()

    def test_init_with_absolute_path(self, temp_dir):
        prompts_folder = temp_dir / "absolute_prompts"

        manager = PromptManager(prompts_folder=str(prompts_folder))

        assert manager.prompts_folder == prompts_folder
        assert prompts_folder.exists()

    @patch('pathlib.Path.cwd')
    def test_init_with_relative_path(self, mock_cwd, temp_dir):
        mock_cwd.return_value = temp_dir

        manager = PromptManager(prompts_folder="relative_prompts")

        expected_path = Path(__file__).parent.parent.parent / "relative_prompts"
        assert str(manager.prompts_folder).endswith("relative_prompts")

    def test_get_prompt_returns_content(self, prompt_manager_with_temp_dir):
        manager = prompt_manager_with_temp_dir
        prompt_name = "existing_prompt"
        content = "This is an existing prompt content."

        # Create the prompt file manually
        prompt_file = manager.prompts_folder / f"{prompt_name}.txt"
        with open(prompt_file, 'w', encoding='utf-8') as f:
            f.write(content)

        retrieved_content = manager.get_prompt(prompt_name)

        assert retrieved_content == content

    def test_get_prompt_strips_whitespace(self, prompt_manager_with_temp_dir):
        manager = prompt_manager_with_temp_dir
        prompt_name = "whitespace_prompt"
        content = "  \n  Content with whitespace  \n  "

        prompt_file = manager.prompts_folder / f"{prompt_name}.txt"
        with open(prompt_file, 'w', encoding='utf-8') as f:
            f.write(content)

        retrieved_content = manager.get_prompt(prompt_name)

        assert retrieved_content == "Content with whitespace"

    def test_get_prompt_handles_unicode(self, prompt_manager_with_temp_dir):
        manager = prompt_manager_with_temp_dir
        prompt_name = "unicode_prompt"
        content = "Unicode content: 🤖 AI Assistant with émojis and spëcial chars"

        # Create the prompt file manually
        prompt_file = manager.prompts_folder / f"{prompt_name}.txt"
        with open(prompt_file, 'w', encoding='utf-8') as f:
            f.write(content)

        retrieved_content = manager.get_prompt(prompt_name)

        assert retrieved_content == content

    def test_get_prompt_file_not_found(self, prompt_manager_with_temp_dir):
        manager = prompt_manager_with_temp_dir

        with pytest.raises(FileNotFoundError, match="Prompt file not found"):
            manager.get_prompt("nonexistent_prompt")

    def test_get_prompt_empty_name_raises_error(self, prompt_manager_with_temp_dir):
        manager = prompt_manager_with_temp_dir

        with pytest.raises(FileNotFoundError):
            manager.get_prompt("")

    def test_get_prompt_with_special_characters_in_name(self, prompt_manager_with_temp_dir):
        manager = prompt_manager_with_temp_dir
        prompt_name = "prompt-with_special.chars"
        content = "Content for special named prompt"

        # Create the prompt file manually
        prompt_file = manager.prompts_folder / f"{prompt_name}.txt"
        with open(prompt_file, 'w', encoding='utf-8') as f:
            f.write(content)

        retrieved_content = manager.get_prompt(prompt_name)

        assert retrieved_content == content

    @patch('builtins.open', side_effect=OSError("Disk full"))
    def test_get_prompt_os_error(self, mock_open, prompt_manager_with_temp_dir):
        manager = prompt_manager_with_temp_dir

        prompt_file = manager.prompts_folder / "test_prompt.txt"
        prompt_file.touch()

        with pytest.raises(OSError):
            manager.get_prompt("test_prompt")

    def test_large_prompt_content(self, prompt_manager_with_temp_dir):
        manager = prompt_manager_with_temp_dir
        prompt_name = "large_prompt"
        large_content = "Large prompt content\n" * 10000

        # Create the prompt file manually
        prompt_file = manager.prompts_folder / f"{prompt_name}.txt"
        with open(prompt_file, 'w', encoding='utf-8') as f:
            f.write(large_content)

        retrieved_content = manager.get_prompt(prompt_name)

        assert retrieved_content == large_content.strip()
        assert len(retrieved_content.split('\n')) == 10000