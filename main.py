import typer
import subprocess
# it gonna init the uv and install one module

app = typer.Typer()

@app.command()
def init(pkg:str, module:str):
    '''
    init the uv
    '''
    if pkg == "uv":
        subprocess.run([pkg, "init"])
        subprocess.run([pkg,"add",module])


if __name__ == "__main__":
    app()
