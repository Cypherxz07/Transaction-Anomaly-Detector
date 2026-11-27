from src.utils import timer, log_call

@timer
@log_call
def add(a, b):
    return a + b

@timer
def timed_add(a, b):
    return a + b

@log_call
def logged_add(a, b):
    return a + b

def test_return_value_unchanged():
    assert add(2, 3) == 5

def test_timer(capsys):
    timed_add(2, 3)
    captured = capsys.readouterr()
    assert "timed_add" in captured.out
    assert "ran in" in captured.out

def test_log_call(capsys):
    logged_add(2, 3)
    captured = capsys.readouterr()
    assert "running" in captured.out
    assert "finished" in captured.out
    assert "logged_add" in captured.out