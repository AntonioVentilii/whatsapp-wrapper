def wrap_text(text: str, wrap: str, each_line: bool = True) -> str:  # noqa: FBT001, FBT002
    if each_line:
        return '\n'.join(f'{wrap}{part}{wrap}' for part in text.split('\n'))
    return f'{wrap}{text}{wrap}'


def to_bold(text: str) -> str:
    return wrap_text(text, '*')


def to_italic(text: str) -> str:
    return wrap_text(text, '_')
