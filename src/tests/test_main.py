# Unit tests for ai_toolbox
from click.testing import CliRunner
from ai_toolbox.main import cli

def test_hello(mocker):
    """
    Test the 'hello' CLI command with a mocked streaming completion function.
    """
    # Initialize the CLI test runner
    runner = CliRunner()

    # Mock the 'completion' function in the 'ai_toolbox.main' module
    mock_completion = mocker.patch("ai_toolbox.main.completion")
    mock_completion.return_value = iter([
        mocker.Mock(choices=[mocker.Mock(delta=mocker.Mock(content="Mocked "))]),  # First chunk
        mocker.Mock(choices=[mocker.Mock(delta=mocker.Mock(content="Completion "))]),  # Second chunk
        mocker.Mock(choices=[mocker.Mock(delta=mocker.Mock(content="response"))]),  # Third chunk
    ])

    # Invoke the CLI command 'hello'
    result = runner.invoke(cli, ["hello"])

    # Assert the CLI command executed successfully
    assert result.exit_code == 0, f"Unexpected exit code: {result.exit_code}"

    # Assert the mocked response content is in the CLI output
    assert "Mocked Completion response" in result.output, "Expected output not found in CLI result"