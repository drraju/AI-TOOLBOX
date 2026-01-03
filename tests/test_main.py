# Unit tests for ai_toolbox
from click.testing import CliRunner

import sys
import os

# Add the src directory to the Python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from ai_toolbox.main import cli


def test_hello(mocker):
    runner = CliRunner()

    # Simulate streaming chunks returned by litellm completion
    class Delta:
        def __init__(self, content):
            self.content = content

    class Choice:
        def __init__(self, delta):
            self.delta = delta

    class Chunk:
        def __init__(self, content):
            self.choices = [Choice(Delta(content))]

    chunks = [Chunk("Mocked "), Chunk("Completion response")]

    mocker.patch("ai_toolbox.main.completion", return_value=chunks)

    result = runner.invoke(cli, ["hello"])

    assert result.exit_code == 0
    assert "Mocked Completion response" in result.output


def test_commit(mocker):
    from types import SimpleNamespace

    # Mock git subprocess call used in ai_toolbox.command.commit
    mock_run = mocker.patch("ai_toolbox.command.commit.subprocess.run")
    mock_run.return_value = SimpleNamespace(
        stdout="A\tnew_file.py\nM\tmodified.py\nD\tdeleted.py\n",
        returncode=0,
    )

    runner = CliRunner()
    result = runner.invoke(cli, ["commit"])

    assert result.exit_code == 0
    # Verify summarized counts and example filenames are present
    assert "Add 1 file(s)" in result.output
    assert "Modify 1 file(s)" in result.output
    assert "Delete 1 file(s)" in result.output
    assert "new_file.py" in result.output

