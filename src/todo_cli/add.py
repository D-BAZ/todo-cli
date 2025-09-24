import datetime

import typer
from typing_extensions import Annotated

import todo_cli.saving as saving
import todo_cli.status as status

app = typer.Typer()


@app.command()
def add(task_name: Annotated[str, typer.Argument(show_default=False)]):
    """
    creates new task
    """
    list = saving.try_read()
    list.append(
        {
            "name": task_name,
            "status": status.Status.TODO,
            "createdAt": datetime.datetime.now().strftime("%H:%M:%S %A, %B %d, %Y"),
            "updatedAt": datetime.datetime.now().strftime("%H:%M:%S %A, %B %d, %Y"),
        }
    )
    saving.write(list)
    print(f'Task named : "{task_name}" under id {len(list) - 1} added')
