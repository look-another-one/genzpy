from typing import Annotated
import typer

app = typer.Typer()

@app.command()
def project(template: Annotated[str, typer.Argument()], location: Annotated[str, typer.Argument()] = ""):
    '''
    Generate Template from json
    '''
    pass

@app.command()
def list():
    '''
    List Templates
    '''
    pass

if __name__ == "__main__":
    app()