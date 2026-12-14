from conftest import ludwig_path
from systest import run_in_sandbox

# LEADING PARAMETER: [none, + , - ,    ,    ,   ,   ,   ] FO

# -FO writes the output file and closes it. It takes no file name, so in a
# command string the next command can follow it directly.
#
# These tests check the files written and the exit status, but not what the
# editor prints. Closing the output asks for a screen update, and in batch
# mode there is no screen: a debug build of the Pascal editor prints
# "Internal logic error." there, which the Go port does not.


def test_minus_closes_the_output():
    files, exit, _, err = run_in_sandbox(
        {},
        "ed/x/ fo/out/ i/hello/ -fo",
        ludwig_path(),
        ["test_file"],
    )
    assert files == {"out": "hello\n"}
    assert exit == 0
    assert err == []


def test_minus_is_followed_by_the_next_command():
    files, exit, _, err = run_in_sandbox(
        {},
        "ed/x/ fo/out/ i/hello/ -fo fo/second/ i/again/ -fo",
        ludwig_path(),
        ["test_file"],
    )
    assert files == {"out": "hello\n", "second": "again\n"}
    assert exit == 0
    assert err == []
