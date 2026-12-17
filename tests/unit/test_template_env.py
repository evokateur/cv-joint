from renderers.latex.template_env import emphasis_tex


def test_emphasis_tex_converts_single_asterisks_to_emph():
    assert emphasis_tex("I *don't* mind") == r"I \emph{don't} mind"


def test_emphasis_tex_escapes_special_characters():
    assert emphasis_tex("*R&D* at 100%") == r"\emph{R\&D} at 100\%"


def test_emphasis_tex_leaves_unpaired_asterisk():
    assert emphasis_tex("5 * 3") == "5 * 3"
