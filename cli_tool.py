import click

@click.group()
def cli():
    """Main command group."""
    pass

@cli.command()
def hello():
    """Prints a greeting message."""
    click.echo("Hello from the AI toolbox!")

if __name__ == "__main__":
    cli()
