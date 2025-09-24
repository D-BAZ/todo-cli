import typer

import todo_cli.saving as saving

app = typer.Typer()


@app.command()
def clear():
    """
    deletes all tasks
    """
    saving.write([])
