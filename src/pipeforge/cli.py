import click
import os
import yaml
from .web.server import app
from .validators.schema_validator import validate_yaml

@click.group()
def cli():
    """pipeforge - Visual CI/CD Pipeline Builder CLI"""
    pass

@cli.command()
@click.option('--port', default=5000, help='Port to run the UI server on.')
def ui(port):
    """Start the Visual Pipeline Builder UI"""
    click.echo(f"Starting pipeforge UI on http://localhost:{port}")
    app.run(host='0.0.0.0', port=port, debug=False)

@cli.command()
@click.argument('file_path', type=click.Path(exists=True))
@click.option('--platform', type=click.Choice(['github', 'gitlab']), required=True)
def validate(file_path, platform):
    """Validate a CI/CD pipeline YAML file"""
    try:
        with open(file_path, 'r') as f:
            content = f.read()
        
        is_valid, message = validate_yaml(content, platform)
        if is_valid:
            click.secho(f"✅ Validation successful: {file_path} is a valid {platform} pipeline.", fg='green')
        else:
            click.secho(f"❌ Validation failed: {message}", fg='red')
    except Exception as e:
        click.secho(f"Error reading file: {e}", fg='red')

@cli.command()
@click.argument('file_path', type=click.Path(exists=True))
@click.option('--from-platform', type=click.Choice(['github', 'gitlab']), required=True)
@click.option('--to-platform', type=click.Choice(['github', 'gitlab']), required=True)
def convert(file_path, from_platform, to_platform):
    """Convert pipeline between platforms (Experimental)"""
    click.echo(f"Conversion from {from_platform} to {to_platform} for {file_path} is not yet fully supported.")

if __name__ == '__main__':
    cli()
