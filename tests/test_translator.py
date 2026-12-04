"""Тесты вычисления констант."""

import pytest
from src.main import parse_file
from src.translator import Translator
from src.errors import SemanticErrorConfLang


def test_const_ref(tmp_path):
    """Ссылка на константу успешно подставляется."""
    src = tmp_path / 'c.conf'
    src.write_text(
        'const A = 1.0e0;\nconst B = $A$;\n',
        encoding='utf-8',
    )
    tree = parse_file(str(src))
    result = Translator().translate(tree)
    assert result['A'] == 1.0
    assert result['B'] == 1.0


def test_unknown_const(tmp_path):
    """Ссылка на неизвестную константу — ошибка."""
    src = tmp_path / 'd.conf'
    src.write_text('const A = $Z$;\n', encoding='utf-8')
    tree = parse_file(str(src))
    with pytest.raises(SemanticErrorConfLang):
        Translator().translate(tree)
