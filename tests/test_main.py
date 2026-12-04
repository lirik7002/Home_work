"""Тесты интеграции и парсера."""

import pytest
from src.main import parse_file
from src.errors import ConfLangError


def test_valid_parse(tmp_path):
    """Успешный разбор корректного файла."""
    src = tmp_path / 'a.conf'
    src.write_text(
        'const A = 1.5e3;\n'
        'const B = q(hello);\n'
        'const C = { 1.0e2. 2.0e2 };\n'
        'const D = [ x => $A$, y => { q(s) } ];\n',
        encoding='utf-8',
    )
    tree = parse_file(str(src))
    assert tree is not None


def test_invalid_number(tmp_path):
    """Число без экспоненты вызывает ошибку."""
    src = tmp_path / 'b.conf'
    src.write_text('const A = 42;\n', encoding='utf-8')
    with pytest.raises(ConfLangError):
        parse_file(str(src))
