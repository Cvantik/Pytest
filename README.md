# TAU-Introduction-to-pytest

<img src="https://thumb.wikimedia.org/wikipedia/commons/thumb/b/ba/Pytest_logo.svg/960px-Pytest_logo.svg.png?utm_source=en.wikipedia.org&utm_campaign=imageinfo&utm_content=thumbnail" width="120" hspace="120" alt="pytest Logo" />

The foundational concepts, course structure, and testing exercises in this repository were inspired by Andrew Knight's [Introduction to pytest](https://applitools.com) course on Test Automation University.

The unit, API, and Playwright UI test suites, fixtures, custom markers, and local configurations were written and implemented by me.

| File Name | Description |
| :--- | :--- |
| <code>stuff/accum.py</code> | <details><summary><b>Expand</b></summary><br>**Description:**<br>The application source module under test, defining the `Accumulator` class used to practice object-oriented unit testing, state mutations, and property assertions.</details> |
| <code>tests/conftest.py</code> | <details><summary><b>Expand</b></summary><br>**Description:**<br>Defines shared `pytest` fixtures (such as pre-configured `Accumulator` instances) that handle test setup ("Arrange") across multiple test modules without code duplication.</details> |
| <code>tests/test_math.py</code> | <details><summary><b>Expand</b></summary><br>**Description:**<br>Demonstrates core `pytest` fundamentals including basic assertions, exception verification with `pytest.raises`, and data-driven testing using `@pytest.mark.parametrize` across equivalence classes.</details> |
| <code>tests/test_accum.py</code> | <details><summary><b>Expand</b></summary><br>**Description:**<br>Follows the Arrange-Act-Assert (AAA) pattern to validate the `Accumulator` class behaviors, default state, increment logic, and read-only property constraints.</details> |
| <code>tests/test_api.py</code> | <details><summary><b>Expand</b></summary><br>**Description:**<br>Implements REST API integration tests using the `requests` library to query the DuckDuckGo Instant Answer API and validate HTTP status codes and JSON response payloads.</details> |
| <code>tests/test_ui.py</code> | <details><summary><b>Expand</b></summary><br>**Description:**<br>Automates end-to-end browser UI testing with `pytest-playwright` against the Acme Bank demo web app, verifying login workflows and visible page elements.</details> |
| <code>pytest.ini</code> | <details><summary><b>Expand</b></summary><br>**Description:**<br>Project configuration file registering custom test markers (`@pytest.mark.math`, `accum`, `api`, `ui`, `duckduckgo`, `acme_bank`) for selective test execution and filtering.</details> |

## Quick Start

```bash
# Install dependencies
pip install -r requirements.txt
playwright install

# Run the full test suite
pytest

# Run tests by custom marker (e.g., unit, API, or UI)
pytest -m "not ui"
```
