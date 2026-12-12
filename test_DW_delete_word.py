from systest import command_failed, simple_edit_test

# LEADING PARAMETER: [none, + , - , +n , -n , > , < ,   ] DW

def test_no_leading_parameter():
    simple_edit_test("dw", "abc  def  ghi\n", "def  ghi\n", ["-O"])

def test_plus_leading_parameter():
    simple_edit_test("+dw", "abc  def  ghi\n", "def  ghi\n", ["-O"])

def test_minus_leading_parameter():
    # This seems kind of buggy.
    # I would have expected "ghi" to be deleted.
    simple_edit_test(">ac-dw", "abc  def  ghi\n", "abc  ghi\n", ["-O"])

def test_positive_leading_parameter():
    simple_edit_test("2dw", "abc  def  ghi  jkl\n", "ghi  jkl\n", ["-O"])

def test_negative_leading_parameter():
    # This seems kind of buggy.
    # I would have expected "ghi" and "jkl" to be deleted.
    simple_edit_test(">ac-2dw", "abc  def  ghi  jkl\n", "abc  jkl\n", ["-O"])

def test_eop_leading_parameter():
    simple_edit_test("al>dw", "abc\n def\n  ghi\n\njkl\n", "\n\n\njkl\n", ["-O"])

def test_bop_leading_parameter():
    # This is kind of buggy.
    # If the " xyz" is removed, then ghi is not deleted :(
    simple_edit_test("2al>ac<dw", "abc\n def\n  ghi xyz\n\njkl\n", "\nxyz\n\njkl\n", ["-O"])

def test_eop_single_line_paragraph():
    simple_edit_test(">dwti/m1/", "abc def\n\nghi\n", "m1\n\nghi\n", ["-O"])

def test_eop_multi_line_paragraph():
    simple_edit_test(">dw", "abc def\nghi jkl\n\nmno\n", "\n\n\nmno\n", ["-O"])

def test_eop_multi_line_leaves_dot_at_eop_column():
    simple_edit_test(">dwti/m1/", "abc def\nghi jkl\n\nmno\n", "\n        m1\n\nmno\n", ["-O"])

def test_eop_from_word_start():
    simple_edit_test("4ac>dwti/m1/", "abc def ghi\n", "abc m1\n", ["-O"])

def test_eop_from_middle_of_word():
    simple_edit_test("5ac>dwti/m1/", "abc def ghi\n", "abc m1\n", ["-O"])

def test_eop_from_leading_space_inside_paragraph():
    simple_edit_test("al>dwti/m1/", "abc\n  def ghi\njkl\n\nmno\n", "\n    m1\n\nmno\n", ["-O"])

def test_eop_two_columns_past_line_end():
    simple_edit_test("8ac>dwti/m1/", "abc def\n\nghi\n", "abc m1\n\nghi\n", ["-O"])

def test_eop_after_advance_to_eop():
    simple_edit_test(">aw>dwti/m1/", "abc def\n\nghi\n", "abc m1\n\nghi\n", ["-O"])

def test_eop_on_blank_line_fails():
    command_failed("al>dw", "abc\n\ndef\n", ["-O"])

def test_eop_leading_space_at_top_of_file_fails():
    command_failed(">dw", "  abc def\n", ["-O"])

def test_eop_leading_space_after_blank_line_fails():
    command_failed("2al>dw", "abc\n\n  def\n", ["-O"])

def test_eop_beyond_paragraph_end_fails():
    command_failed("9ac>dw", "abc def\n\nghi\n", ["-O"])

def test_eop_beyond_last_line_fails():
    command_failed("20ac>dw", "abc def\n", ["-O"])
