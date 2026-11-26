"""A text message sent back by the writer's future self."""

from os import getenv, makedirs, path

MESSAGE = (
    "Hey, it's you from 2046. The houseplant survived somehow, the password's "
    "still 'password', and yes, you still haven't called mum back. Call her.")


def _sanity_check(text):
    stripped = text.strip()
    assert stripped, "message must not be blank"
    assert "\n" not in stripped, "message must be a single line"
    assert len(stripped) <= 200, "message exceeds 200 characters"


def _output_file():
    directory = getenv("MAKEFUN_OUTPUT_DIR") or "/output"
    return path.join(directory, "entry.txt")


def _emit():
    _sanity_check(MESSAGE)
    destination = _output_file()
    makedirs(path.dirname(destination), exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(MESSAGE)


_emit()
