# Copyright (c) 2026 Innovation Trigger B.V.
#
# Licensed under the MIT licence. See the LICENSE file in this repository --
# that file travels with the copy you received, which a URL does not.
"""Skip with a reason; conftest.py prints `SKIPPED (not a pass): <reason>` on stderr."""
import pytest


def skip(reason: str) -> None:
    pytest.skip(reason)
