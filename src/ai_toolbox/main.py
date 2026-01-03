import click
from litellm import completion
from litellm.exceptions import AuthenticationError
from dotenv import load_dotenv
from typing import Any
from textwrap import dedent
from ai_toolbox.command.commit import commit

@click.group()
def cli():
    """Main command group."""
    pass

# Load environment variables from .env file
load_dotenv()

@click.command()
def hello():
    """Prints a greeting message dynamically using litellm."""
    prompt=dedent(
                """                
                "Generate a one sentence, friendly and concise greeting message for the AI toolbox."

                """
            )
    try:
        # Initialize litellm completion
        response: Any = completion(
            model="openai/gpt-4o-mini",
            messages=[{"role": "user", "content": prompt}],
            stream=True
        )
        # Stream and print the generated message chunk by chunk
        for chunk in response:
            content = chunk.choices[0].delta.content
            if content:
                click.echo(content, nl=False)
        click.echo()  # Print a newline at the end
    except AuthenticationError as e:        
        click.echo("Authentication failed. Please check your API Key.", {e})
        
    except Exception as e:
        click.echo(f"Error generating message: {e}")
    
cli.add_command(hello)
cli.add_command(commit)

if __name__ == "__main__":
    cli()