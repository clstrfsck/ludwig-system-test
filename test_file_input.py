import pytest

from systest import multi_file_edit_test, simple_edit_test

# Lines read from a file: tabs expand to 8-column stops, \r, \v and \f end a
# line, other control characters are dropped and trailing spaces are removed.
# No line ever ends in a space, so edits that leave trailing spaces trim them.
# In batch mode a failed command still saves the edits made before it.


def read_test(
    cmd: str,
    infile: str,
    outfile: str,
    lines_read: int,
    backup: str | None = None,
    options: tuple[str, ...] = (),
) -> None:
    # `backup` is the original file as the helpers read it back, in text mode,
    # where a lone \r or a \r\n pair comes back as \n.
    lines_written = outfile.count("\n")
    multi_file_edit_test(
        cmd,
        {"test_file": infile},
        {"test_file": outfile, "test_file~1": infile if backup is None else backup},
        [
            rf"/test_file closed \({lines_read} lines? read\)\.\Z",
            rf"/test_file created \({lines_written} lines? written\)\.\Z",
        ],
        ["-O", *options],
    )


# --- reading ---------------------------------------------------------------

def test_tab_expands_to_next_stop():
    # -T writes the expanded spaces back as they are, so the output shows them.
    read_test("ti/x/", "a\tb\n\tc\n", "xa       b\n        c\n", 2, options=("-T",))

@pytest.mark.pascal_only  # the Go port keeps them on lines that are not edited
def test_trailing_spaces_removed_on_read():
    read_test("ti/x/", "abc  \ndef \n", "xabc\ndef\n", 2)

@pytest.mark.pascal_only  # the Go port keeps blanks at the end of a line
def test_trailing_tab_removed_on_read():
    read_test("ti/x/", "abc\t\n", "xabc\n", 1)

@pytest.mark.pascal_only  # the Go port keeps them on lines that are not edited
def test_blank_line_of_spaces_and_tabs_becomes_empty():
    read_test("ti/x/", "  \n\t \nabc\n", "x\n\nabc\n", 3)

@pytest.mark.pascal_only  # the Go port takes CRLF as one line break
def test_crlf_gives_extra_empty_line():
    read_test("ti/x/", "abc\r\ndef\r\n", "xabc\n\ndef\n\n", 4, "abc\ndef\n")

@pytest.mark.pascal_only  # the Go port saves the same line breaks
def test_cr_vt_ff_end_lines():
    read_test("ti/x/", "a\rb\x0bc\x0cd\n", "xa\nb\nc\nd\n", 4, "a\nb\x0bc\x0cd\n")

@pytest.mark.pascal_only  # the Go port keeps control characters
def test_other_control_characters_dropped():
    read_test("ti/x/", "a\x01b\x7fc\n", "xabc\n", 1)

@pytest.mark.pascal_only  # the Go port does not add one
def test_last_line_without_newline():
    read_test("ti/x/", "abc\ndef", "xabc\ndef\n", 2)


# --- trimming after edits --------------------------------------------------

@pytest.mark.pascal_only  # the Go port keeps blanks at the end of a line
def test_replace_leaves_no_trailing_space():
    simple_edit_test("r/world//", "hello world\n", "hello\n", ["-O"])

def test_dot_keeps_its_column_after_trim():
    simple_edit_test("r/world//ti/x/", "hello world\n", "hello x\n", ["-O"])

@pytest.mark.pascal_only  # the Go port keeps blanks at the end of a line
def test_inserted_trailing_spaces_trimmed():
    simple_edit_test("4ac ti/  /", "abc\n", "abc\n", ["-O"])

@pytest.mark.pascal_only  # the Go port keeps blanks at the end of a line
def test_word_delete_across_line_trims():
    simple_edit_test("7ac dw", "hello world\nnext para\n", "hello\nnext para\n", ["-O"])

@pytest.mark.pascal_only  # the Go port keeps blanks at the end of a line
def test_eop_word_delete_trims():
    simple_edit_test("20ac>dwti/m1/", "abc def\nghi\n\njkl\n", "abc\n    m1\n\njkl\n", ["-O"])


# --- saving after a failure in batch mode ----------------------------------

def test_failed_advance_word_still_saves():
    simple_edit_test("ti/x/al>aw", "abc\n", "xabc\n", ["-O"], extra_stdout=["COMMAND FAILED"])

def test_failed_delete_word_still_saves():
    simple_edit_test("ti/x/al>dw", "abc\n\ndef\n", "xabc\n\ndef\n", ["-O"], extra_stdout=["COMMAND FAILED"])

def test_failed_word_advance_mid_line_still_saves():
    simple_edit_test("ti/x/9ac>aw", "abc def\n\nghi\n", "xabc def\n\nghi\n", ["-O"], extra_stdout=["COMMAND FAILED"])
