# Contributing

We welcome contributions in the form of bug reports, bug fixes, improvements to the documentation, ideas for enhancements, or the enhancements themselves!

You can find a [list of current issues](https://github.com/CameronDevine/json2latex/issues) in the project's GitHub repository. Feel free to tackle any existing bugs or enhancement ideas by submitting a [pull request](https://github.com/CameronDevine/json2latex/pulls). Some issues may be marked as `beginner-friendly`. These issues are a great place to start working with `json2latex`, if you're new here.

## Bug Reports

* Please include a short (but detailed) code snippet or explanation for reproducing the problem. Attach or include a link to any input files that will be needed to reproduce the error.
* Explain the behavior you expected, and how what you got differed.
* Include the full text of any error messages.

## Pull Requests

* **Make sure the test suite passes** on your computer. Install the library with `python -m pip install -e .` and the development tools with `python -m pip install -r requirements.txt`, then run `python -m pytest`. Tests require `pdflatex` (including the `geometry` package) and `pdftotext` on your PATH.
* _Always_ add tests and docs for your code.
* Please reference relevant GitHub issues in your commit messages (for example `#123`).
* Changes should be formatted with the [black](https://pypi.org/project/black/) code formatter.
* Keep style fixes to a separate commit to make your pull request more readable.
* Docstrings should follow the [Google style](https://sphinxcontrib-napoleon.readthedocs.io/en/latest/example_google.html).
* When you start working on a pull request, start by creating a new branch pointing at the latest commit on [GitHub master](https://github.com/CameronDevine/json2latex/tree/master).
* The copyright policy is detailed in the [`LICENSE`](https://github.com/CameronDevine/json2latex/blob/master/LICENSE).

## Releases

Install the development tools with `python -m pip install -r requirements.txt`.
From a clean worktree, run `bump-my-version bump patch` (or `minor` / `major`).
This updates `pyproject.toml`, commits the change, and creates a matching version
tag. Push the commit and tag with `git push --follow-tags`.

GitHub Actions runs `python -m pytest` on every push. Version tags also build and publish
the source distribution and wheel to PyPI after the tests pass. Tags must exactly
match the package version (for example, `0.0.4`, without a `v` prefix).

## Meta

Thanks to the useful [contributing guide of thermostate](https://github.com/bryanwweber/thermostate/blob/master/CONTRIBUTING.md), which served as an inspiration and starting point for this guide.
