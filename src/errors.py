"""Ошибки трансляции учебного конфигурационного языка."""


class ConfLangError(Exception):
    """Базовое исключение транслятора."""


class SemanticErrorConfLang(ConfLangError):
    """Семантическая ошибка."""
