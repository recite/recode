"""In __init__.py, replace MyPackage with the distribution name."""

import warnings
from importlib.metadata import PackageNotFoundError, metadata


def citation_message():
    try:
        info = metadata("MyPackage")
    except PackageNotFoundError:
        return None

    author = info.get("Author")
    credit = f" by {author}" if author else ""
    return f"Please cite {info['Name']} v{info['Version']}{credit}."


def issue_citation_warning():
    message = citation_message()
    if message:
        warnings.warn(message, UserWarning, stacklevel=2)


# For a filterable warning, replace this block with issue_citation_warning().
message = citation_message()
if message:
    print(message)
