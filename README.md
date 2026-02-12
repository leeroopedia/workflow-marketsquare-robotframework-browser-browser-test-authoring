# Browser Test Authoring with Robot Framework

> Write and execute browser-based UI tests using the Robot Framework Browser library (Playwright-backed), covering the full lifecycle from browser setup through interaction, assertion, and cleanup.

## Overview

### What is this?

A structured workflow and reference implementation for authoring automated browser tests using [Robot Framework](https://robotframework.org/) and the [Browser library](https://github.com/MarketSquare/robotframework-browser). The Browser library provides a Playwright-powered backend that supports Chromium, Firefox, and WebKit browsers through a gRPC bridge, combining Playwright's reliability with Robot Framework's readable test syntax.

### Why use this?

Writing browser tests requires understanding several layers: browser lifecycle management, element interaction timing, assertion patterns, and async operation handling. This repository provides a structured reference that covers each of these concerns independently, with reusable keyword resources and documented patterns. Without it, teams typically piece together these patterns from scattered documentation and trial-and-error.

### When to use this?

Use this workflow when you need to:
- Create automated UI tests for web applications using Robot Framework
- Migrate from SeleniumLibrary to the Browser library
- Establish test patterns and conventions for a team
- Understand the Browser library's approach to common testing challenges

**Example use cases:**
- Functional regression testing of a web application's login, forms, and navigation
- Cross-browser testing across Chromium, Firefox, and WebKit
- Testing dynamic web applications with async content loading
- Building reusable keyword libraries for domain-specific test actions

---

## Quick Start

### Prerequisites

- Python 3.10+
- Node.js 18+ (required by the Browser library for Playwright)
- pip (Python package manager)

### Installation

```bash
git clone https://github.com/leeroopedia/workflow-marketsquare-robotframework-browser-browser-test-authoring.git
cd workflow-marketsquare-robotframework-browser-browser-test-authoring
pip install -r requirements.txt
rfbrowser init
```

Or use the setup script:

```bash
python scripts/setup_environment.py
```

### Basic Usage

Run the minimal example:

```bash
robot examples/minimal_test.robot
```

Run all test suites:

```bash
python scripts/run_tests.py
```

Run with a visible browser window:

```bash
python scripts/run_tests.py --headed --browser chromium
```

---

## Project Structure

```
workflow-marketsquare-robotframework-browser-browser-test-authoring/
├── README.md
├── requirements.txt
├── .gitignore
├── config/
│   └── browser_config.yaml        # Central test configuration
├── tests/
│   ├── basic/
│   │   ├── 01_browser_lifecycle.robot  # Step 2: Browser/context/page management
│   │   ├── 02_navigation.robot         # Step 3: Navigation and interaction
│   │   └── 03_assertions.robot         # Step 4: Page state assertions
│   └── advanced/
│       ├── 04_async_operations.robot   # Step 5: Promise To / Wait For patterns
│       └── 05_cleanup_and_reporting.robot  # Step 6: Cleanup and failure handling
├── resources/
│   ├── keywords/
│   │   ├── browser_setup.resource      # Reusable browser lifecycle keywords
│   │   ├── interaction.resource        # Reusable interaction keywords
│   │   └── assertions.resource         # Reusable assertion keywords
│   └── variables/
│       ├── common.py                   # Shared test variables (URLs, config)
│       └── selectors.py               # Centralized element selectors
├── src/
│   ├── lifecycle/
│   │   └── browser_manager.py         # Browser config data structures
│   ├── interaction/
│   │   └── form_helpers.py            # Form interaction utilities
│   ├── assertions/
│   │   └── assertion_helpers.py       # Assertion operator documentation
│   └── async_ops/
│       └── promise_patterns.py        # Async pattern documentation
├── scripts/
│   ├── run_tests.py                   # Main test runner entry point
│   └── setup_environment.py           # One-time environment setup
└── examples/
    ├── minimal_test.robot             # Simplest possible test
    ├── login_flow.robot               # Complete login flow example
    └── async_wait_pattern.robot       # Async operations example
```

**Why this structure?** Test automation repositories benefit from separating test suites, reusable keywords, variables, and utilities into distinct directories. The `tests/` directory is split into `basic/` and `advanced/` to match the 6-step workflow progression. The `resources/` directory follows Robot Framework conventions for shareable keywords and variables. The `src/` directory provides Python-level utilities that complement the Robot Framework layer.

---

## Configuration

### Environment Variables

Override defaults via environment variables:

| Variable | Description | Default |
|----------|-------------|---------|
| `BROWSER` | Browser engine (chromium, firefox, webkit) | `chromium` |
| `HEADLESS` | Run headless (`true`/`false`) | `true` |
| `BASE_URL` | Base URL for the test application | `https://the-internet.herokuapp.com` |
| `TIMEOUT` | Default keyword timeout | `10s` |
| `VIEWPORT_WIDTH` | Viewport width in pixels | `1280` |
| `VIEWPORT_HEIGHT` | Viewport height in pixels | `720` |

### Robot Framework Variables

Pass variables directly to Robot Framework:

```bash
robot --variable BROWSER:firefox --variable HEADLESS:false tests/
```

### Configuration File

Edit `config/browser_config.yaml` for persistent configuration changes.

---

## Detailed Usage

### Workflow Steps

The test suites follow the Browser Test Authoring workflow's 6 steps:

#### Step 1: Import Library and Configure

Configure the Browser library in your test suite's Settings section:

```robot
*** Settings ***
Library    Browser    timeout=15s    retry_assertions_for=2s    strict=${TRUE}
```

Key configuration parameters:

| Parameter | Description | Default |
|-----------|-------------|---------|
| `timeout` | Global keyword timeout | `10s` |
| `retry_assertions_for` | Assertion retry polling window | `1s` |
| `strict` | Enforce single-element selector matching | `True` |
| `auto_closing_level` | When to auto-close browsers (TEST/SUITE/MANUAL) | `TEST` |
| `run_on_failure` | Keyword to run when a test fails | `Take Screenshot` |

#### Step 2: Manage Browser/Context/Page Lifecycle

```robot
# Full explicit setup
New Browser    chromium    headless=${TRUE}
New Context    viewport={'width': 1280, 'height': 720}
New Page       https://example.com

# Shorthand - auto-creates browser and context
New Page       https://example.com
```

See: `tests/basic/01_browser_lifecycle.robot`

#### Step 3: Navigate and Interact

```robot
Go To          https://example.com/login
Fill Text      id=username    myuser
Fill Text      id=password    mypassword
Click          css=button[type='submit']
```

Selector strategies: `css=`, `id=`, `text=`, `xpath=`, and chained with `>>`.

See: `tests/basic/02_navigation.robot`

#### Step 4: Assert Page State

```robot
# Inline assertions with automatic retry
Get Text     id=username    ==         myuser
Get Title                   contains   Dashboard
Get Url                     matches    .*/dashboard.*

# Explicit element state wait
Wait For Elements State    css=.loading    hidden    timeout=10s
```

Supported assertion operators: `==`, `!=`, `<`, `>`, `<=`, `>=`, `contains`, `not contains`, `starts`, `ends`, `matches`, `validate`.

See: `tests/basic/03_assertions.robot`

#### Step 5: Handle Async Operations

```robot
# Promise To pattern: start wait BEFORE the triggering action
${promise}=    Promise To    Wait For Response    /api/data
Click          css=button#submit
${response}=   Wait For    ${promise}
```

See: `tests/advanced/04_async_operations.robot`

#### Step 6: Cleanup and Reporting

```robot
# Close specific or all browsers
Close Browser    CURRENT
Close Browser    ALL

# Configure failure handling
Register Keyword To Run On Failure    Take Screenshot    failure-{index}    fullPage=True
```

See: `tests/advanced/05_cleanup_and_reporting.robot`

### Running Specific Suites

```bash
# Run only basic tests
python scripts/run_tests.py --suite basic

# Run only advanced tests
python scripts/run_tests.py --suite advanced

# Run with Firefox
python scripts/run_tests.py --browser firefox

# Run a single test file
robot tests/basic/02_navigation.robot
```

---

## Development

### Running Tests

```bash
# All tests, headless
python scripts/run_tests.py

# With visible browser for debugging
python scripts/run_tests.py --headed --log-level DEBUG
```

### Adding New Test Suites

1. Create a `.robot` file in `tests/basic/` or `tests/advanced/`
2. Import shared resources from `resources/keywords/`
3. Import variables from `resources/variables/`
4. Follow the naming convention: `NN_descriptive_name.robot`

### Adding Reusable Keywords

Create `.resource` files in `resources/keywords/` following existing patterns. Import the Browser library and define keywords with `[Documentation]` and `[Arguments]`.

---

## References

- [robotframework-browser](https://github.com/MarketSquare/robotframework-browser) - Source repository
- [Browser Library Keywords](https://marketsquare.github.io/robotframework-browser/Browser.html) - Full keyword documentation
- [Playwright Documentation](https://playwright.dev/docs/intro) - Underlying browser automation engine
- [Robot Framework User Guide](https://robotframework.org/robotframework/latest/RobotFrameworkUserGuide.html) - Robot Framework documentation

---

## License

MIT
