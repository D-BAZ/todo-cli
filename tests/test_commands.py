from typer.testing import CliRunner

from todo_cli.clear import clear
from todo_cli.main import add_app, delete_app

runner = CliRunner()


def test_add():
    clear()
    result = runner.invoke(add_app, ["a"])
    assert result.exit_code == 0
    assert 'Task named : "a" under id 0 added' in result.output
    clear()


def test_delete():
    clear()
    result = runner.invoke(add_app, ["a"])
    result = runner.invoke(delete_app, ["0"])
    assert result.exit_code == 0
    assert 'Task named : "a" deleted' in result.output
    result = runner.invoke(delete_app, ["0"])
    assert result.exit_code == 0
    assert "No task with this id exists" in result.output
    clear()
