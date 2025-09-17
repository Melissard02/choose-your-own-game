import pygame
import pytest
import sys
import os
from unittest.mock import MagicMock
from choose_game import get_story, wrap_text

# Suppress Pygame output so test functions work
class suppress_stdout_stderr:
    def __init__(self):
        self._null = open(os.devnull, 'w')
        self._stdout = sys.stdout
        self._stderr = sys.stderr

    def __enter__(self):
        sys.stdout = self._null
        sys.stderr = self._null

    def __exit__(self, exc_type, exc_val, exc_tb):
        sys.stdout = self._stdout
        sys.stderr = self._stderr

# Test functions
def test_get_story():
    # Suppress output during pygame initialization
    with suppress_stdout_stderr():
        pygame.display.init()
        pygame.display.set_mode((1, 1))  # Set the smallest window possible

    #Make sure that the player name works, it starts in the right spot, and choices are available
    name = "Test"
    story = get_story(name)
    assert isinstance(story, dict)
    assert "start" in story
    assert "choices" in story["start"]
    assert f"Welcome, {name}" in story["start"]["Text"]

def test_wrap_text():
    # Suppress output during pygame initialization
    with suppress_stdout_stderr():
        pygame.display.init()
        pygame.display.set_mode((1, 1))  # Set the smallest window possible


    text = "This is a long text that should wrap into multiple lines. Lorem asdf feehe fnfje a gjgue w fjfjdkakdjt."
    max_width = 200
    mock_font = MagicMock()

    def size_mock(text):
        if len(text) > 50:
            return (150, 20) #Simulate too wide line
        else:
            return(100, 20) #Simulate line inside max width
        
    
    mock_font.size.side_effect = size_mock
    wrapped_lines = wrap_text(text, mock_font, max_width)

    # Ensure the result is a list of lines, and check that the total width of the first line doesn't exceed max_width
    assert isinstance(wrapped_lines, list)
    assert len(wrapped_lines) >= 1  # Check that the text is wrapped
    assert all(mock_font.size(line)[0] <= max_width for line in wrapped_lines) # checks no line exceeds max_width
# Run the tests
pytest.main(["-v", "--tb=line", "-rN", __file__])