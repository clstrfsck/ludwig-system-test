from systest import command_failed, simple_edit_test

# LEADING PARAMETER: [none, + , - , +n , -n , > , < ,   ] AW

def test_no_leading_parameter():
    simple_edit_test("awti/m1/", "abc def ghi\n", "abc m1def ghi\n", ["-O"])

def test_plus_leading_parameter():
    simple_edit_test("+awti/m1/", "abc def ghi\n", "abc m1def ghi\n", ["-O"])

def test_minus_leading_parameter():
    simple_edit_test(">ac-awti/m1/", "abc def ghi\n", "abc m1def ghi\n", ["-O"])

def test_zero_leading_parameter():
    simple_edit_test(">ac0awti/m1/", "abc def ghi\n", "abc def m1ghi\n", ["-O"])

def test_positive_leading_parameter():
    simple_edit_test("2awti/m1/", "abc def ghi\n", "abc def m1ghi\n", ["-O"])

def test_negative_leading_parameter():
    simple_edit_test(">ac-2awti/m1/", "abc def ghi jkl\n", "abc m1def ghi jkl\n", ["-O"])

def test_bop_leading_parameter():
    simple_edit_test("2al>ac<awti/m1/", "abc def ghi\n\njkl mno pqr\n", "abc def ghi\n\nm1jkl mno pqr\n", ["-O"])

def test_eop_leading_parameter():
    simple_edit_test(">awti/m1/", "abc def ghi\n\njkl mno pqr\n", "abc def ghi m1\n\njkl mno pqr\n", ["-O"])

def test_eop_multi_line_paragraph():
    simple_edit_test(">awti/m1/", "abc def\nghi jkl\n\nmno\n", "abc def\nghi jkl m1\n\nmno\n", ["-O"])

def test_eop_from_middle_of_paragraph():
    simple_edit_test("4ac>awti/m1/", "abc def\nghi\n\njkl\n", "abc def\nghi m1\n\njkl\n", ["-O"])

def test_eop_indented_last_line():
    simple_edit_test("al>awti/m1/", "abc def\n  ghi\n\njkl\n", "abc def\n  ghi m1\n\njkl\n", ["-O"])

def test_eop_last_paragraph_in_file():
    simple_edit_test("2al>awti/m1/", "abc\n\ndef ghi\njkl\n", "abc\n\ndef ghi\njkl m1\n", ["-O"])

def test_eop_from_leading_space():
    simple_edit_test(">awti/m1/", "  abc def\n", "  abc def m1\n", ["-O"])

def test_eop_repeated_stays_at_eop():
    simple_edit_test(">aw>awti/m1/", "abc def\n\nghi\n", "abc def m1\n\nghi\n", ["-O"])

def test_eop_two_columns_past_line_end():
    simple_edit_test("8ac>awti/m1/", "abc def\n\nghi\n", "abc def m1\n\nghi\n", ["-O"])

def test_eop_past_line_end_inside_paragraph():
    simple_edit_test("20ac>awti/m1/", "abc def\nghi\n\njkl\n", "abc def\nghi m1\n\njkl\n", ["-O"])

def test_eop_on_blank_line_fails():
    command_failed("al>aw", "abc\n\ndef\n", ["-O"])

def test_eop_at_end_of_file_fails():
    command_failed("al>aw", "abc\n", ["-O"])

def test_eop_beyond_paragraph_end_fails():
    command_failed("9ac>aw", "abc def\n\nghi\n", ["-O"])

def test_eop_beyond_last_line_fails():
    command_failed("20ac>aw", "abc def\n", ["-O"])
