import typer
from rich.console import Console
from typing_extensions import Annotated

import todo_cli.saving as saving

app = typer.Typer()
err_console = Console(stderr=True)


@app.command()
def delete(id: Annotated[int, typer.Argument(show_default=False)]):
    """
    deletes task with given id
    """
    tasks = saving.try_read()
    try:
        print(f'Task named : "{tasks[id]["name"]}" deleted')
        tasks.pop(id)
        saving.write(tasks)
    except IndexError:
        err_console.print("No task with this id exists")
