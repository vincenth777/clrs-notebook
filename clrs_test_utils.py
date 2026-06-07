"""Shared test helper for the CLRS notebook.

Every test loads the module under test through :func:`load_solution` instead of
importing it directly. This does two things:

1.  It loads the module *by file path* under a unique synthetic module name, so
    two algorithms can both expose a function (or a module named
    ``solution_reference``) without clobbering each other in ``sys.modules``.

2.  It lets you point the whole suite at either your own implementation (the
    default) or the hidden reference solution, controlled by the ``CLRS_TARGET``
    environment variable:

        pytest                         # tests YOUR stub implementation
        CLRS_TARGET=reference pytest   # tests the reference solutions

The second form is how the repo verifies that every reference is correct.
"""

from __future__ import annotations

import importlib.util
import os
import sys
from types import ModuleType


def load_solution(test_file: str, module_basename: str) -> ModuleType:
    """Load the implementation that a test should exercise.

    Parameters
    ----------
    test_file:
        Pass ``__file__`` from the calling test module.
    module_basename:
        The name of the stub module for this algorithm, e.g.
        ``"insertion_sort"`` (no ``.py``). This is the file you implement.
    """
    folder = os.path.dirname(os.path.abspath(test_file))

    target = os.environ.get("CLRS_TARGET", "").strip().lower()
    if target in {"reference", "ref", "solution_reference"}:
        filename = "solution_reference.py"
    else:
        filename = module_basename + ".py"

    path = os.path.join(folder, filename)
    if not os.path.exists(path):
        # Fall back to the stub if a reference is missing for some folder.
        path = os.path.join(folder, module_basename + ".py")
        filename = module_basename + ".py"

    unique_name = "clrs__%s__%s" % (
        os.path.basename(folder),
        os.path.splitext(filename)[0],
    )

    spec = importlib.util.spec_from_file_location(unique_name, path)
    if spec is None or spec.loader is None:  # pragma: no cover - defensive
        raise ImportError("Could not load %s" % path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[unique_name] = module
    spec.loader.exec_module(module)
    return module
