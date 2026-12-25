from conftest import ludwig_path
from systest import run_in_sandbox

# LEADING PARAMETER: [none,   ,   ,    ,    ,   ,   ,   ] FP

# A frame reads its input file until its space, set by -s or EP S, is
# nearly full, so a small space reads a file in part and FP reads more.
# How many lines a space holds depends on how the editor stores them, so
# these tests check only where the inserted markers fall among the input
# lines, not at which line.

LINES = [f"line {n:05}" for n in range(1, 2001)]


def edit(cmd, argv=()):
    files, exit, _, err = run_in_sandbox(
        {"test_file": "\n".join(LINES) + "\n"},
        cmd,
        ludwig_path(),
        list(argv) + ["test_file"],
    )
    assert exit == 0
    assert err == []
    return files["test_file"].splitlines()


def test_a_small_space_reads_the_file_in_part():
    out = edit(">a i/MARK/", ["-s", "2000"])
    mark = out.index("MARK")
    assert 0 < mark < len(LINES), "the end of the frame is part way through the file"
    assert [line for line in out if line != "MARK"] == LINES


def test_page_reads_more_of_the_file():
    out = edit(">a i/A/ fp >a i/B/", ["-s", "2000"])
    a, b = out.index("A"), out.index("B")
    assert 0 < a and a + 1 < b < len(LINES) + 1, "B is further into the file than A"
    assert [line for line in out if line not in ("A", "B")] == LINES
