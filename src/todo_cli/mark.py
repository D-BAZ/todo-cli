import datetime

import typer
from rich.console import Console
from typing_extensions import Annotated

import todo_cli.saving as saving
import todo_cli.status as status

app = typer.Typer()
err_console = Console(stderr=True)


@app.command()
def mark(
    id: Annotated[int, typer.Argument(show_default=False)],
    status: Annotated[status.Status, typer.Argument(show_default=False)],
):
    """
    updates the status of task with given id , type mark --help to see option status
    """
    tasks = saving.try_read()
    try:
        task = tasks[id]
        task["status"] = status
        task["updatedAt"] = datetime.datetime.now().strftime("%H:%M:%S %A, %B %d, %Y")
        print(f'Task named : "{task["name"]}" marked as {str(task["status"].value)}')
        saving.write(tasks)
    except IndexError:
        err_console.print("No task with this id exists")
