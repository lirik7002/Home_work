"""CLI-точка входа транслятора ConfLang -> XML."""

import argparse
import sys

from antlr4 import FileStream, CommonTokenStream
from antlr4.error.ErrorListener import ErrorListener

from src.grammar.ConfLangLexer import ConfLangLexer
from src.grammar.ConfLangParser import ConfLangParser
from src.translator import Translator
from src.xml_builder import XmlBuilder
from src.errors import ConfLangError


class CollectingErrorListener(ErrorListener):
    """Собирает синтаксические ошибки ANTLR в список."""

    def __init__(self):
        super().__init__()
        self.errors = []

    def syntaxError(self, recognizer, offending, line, column,
                    msg, e):
        """Добавляет сообщение об ошибке."""
        self.errors.append(f"строка {line}:{column} — {msg}")


def parse_file(path):
    """Разбирает файл и возвращает AST или бросает ошибку."""
    stream = FileStream(path, encoding='utf-8')
    lexer = ConfLangLexer(stream)
    lex_listener = CollectingErrorListener()
    lexer.removeErrorListeners()
    lexer.addErrorListener(lex_listener)

    tokens = CommonTokenStream(lexer)
    parser = ConfLangParser(tokens)
    parse_listener = CollectingErrorListener()
    parser.removeErrorListeners()
    parser.addErrorListener(parse_listener)

    tree = parser.program()
    errors = lex_listener.errors + parse_listener.errors
    if errors:
        raise ConfLangError('\n'.join(errors))
    return tree


def build_arg_parser():
    """Создаёт парсер аргументов командной строки."""
    ap = argparse.ArgumentParser(
        description='Транслятор ConfLang -> XML'
    )
    ap.add_argument('-i', '--input', required=True,
                    help='путь к входному файлу')
    ap.add_argument('-o', '--output', required=True,
                    help='путь к выходному XML-файлу')
    return ap


def main(argv=None):
    """Точка входа CLI."""
    args = build_arg_parser().parse_args(argv)
    try:
        tree = parse_file(args.input)
        translator = Translator()
        constants = translator.translate(tree)
        builder = XmlBuilder()
        root = builder.build(constants)
        with open(args.output, 'w', encoding='utf-8') as out:
            out.write(builder.to_string(root))
    except ConfLangError as exc:
        print(f'Ошибка: {exc}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
