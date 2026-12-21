
import os
import pytest
from datetime import datetime

PROJECT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCREENSHOT_DIR = os.path.join(PROJECT_DIR, "screenshots")

os.makedirs(SCREENSHOT_DIR, exist_ok=True)

TEST_RESULTS = {}


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()

    if report.when == "call":
        TEST_RESULTS[item.nodeid] = report.outcome

    elif report.when == "setup" and report.outcome in ("failed", "skipped"):
        TEST_RESULTS[item.nodeid] = report.outcome

    # Capture screenshot when a test fails
    if report.when == "call" and report.failed:
        driver = item.funcargs.get("driver")

        if driver:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            screenshot_name = f"{item.name}_{timestamp}.png"
            screenshot_path = os.path.join(
                SCREENSHOT_DIR, screenshot_name
            )

            driver.save_screenshot(screenshot_path)
            print(f"\nFailure screenshot saved: {screenshot_path}")


def pytest_html_report_title(report):
    report.title = "Student Registration and Login System - Test Dashboard"


def pytest_html_results_summary(prefix, summary, postfix, session):

    total = len(TEST_RESULTS)
    passed = list(TEST_RESULTS.values()).count("passed")
    failed = list(TEST_RESULTS.values()).count("failed")
    skipped = list(TEST_RESULTS.values()).count("skipped")

    if total > 0:
        passed_percent = passed / total * 100
        failed_percent = failed / total * 100
        skipped_percent = skipped / total * 100
    else:
        passed_percent = failed_percent = skipped_percent = 0

    dashboard = f"""
    <section class="dashboard">

        <div class="dashboard-header">
            <div>
                <h2>Student Registration and Login System</h2>
                <p>Automated Software Testing Dashboard</p>
            </div>

            <div class="dashboard-actions">
                <span class="dashboard-label">PYTEST REPORT</span>
                <button class="pdf-button" onclick="window.print()">
                    Download PDF
                </button>
            </div>
        </div>

        <div class="metric-grid">

            <div class="metric-card total-card">
                <span class="metric-icon">▤</span>
                <p>Total Tests</p>
                <h3>{total}</h3>
                <small>Executed test cases</small>
            </div>

            <div class="metric-card passed-card">
                <span class="metric-icon">✓</span>
                <p>Passed</p>
                <h3>{passed}</h3>
                <small>{passed_percent:.1f}% success rate</small>
            </div>

            <div class="metric-card failed-card">
                <span class="metric-icon">✕</span>
                <p>Failed</p>
                <h3>{failed}</h3>
                <small>Tests requiring attention</small>
            </div>

            <div class="metric-card skipped-card">
                <span class="metric-icon">Ⅱ</span>
                <p>Skipped</p>
                <h3>{skipped}</h3>
                <small>Tests not executed</small>
            </div>

        </div>

        <div class="chart-grid">

            <div class="chart-card">
                <h3>Test Execution Overview</h3>
                <p class="chart-subtitle">Distribution of test results</p>

                <div class="donut-layout">
                    <div class="donut-chart"
                         style="background: conic-gradient(
                         #16a34a 0% {passed_percent}%,
                         #dc2626 {passed_percent}% {passed_percent + failed_percent}%,
                         #f59e0b {passed_percent + failed_percent}% 100%
                         );">

                        <div class="donut-center">
                            <strong>{total}</strong>
                            <span>Total Tests</span>
                        </div>
                    </div>

                    <div class="chart-legend">
                        <div>
                            <i class="legend-dot passed-dot"></i>
                            Passed <b>{passed}</b>
                        </div>

                        <div>
                            <i class="legend-dot failed-dot"></i>
                            Failed <b>{failed}</b>
                        </div>

                        <div>
                            <i class="legend-dot skipped-dot"></i>
                            Skipped <b>{skipped}</b>
                        </div>
                    </div>
                </div>
            </div>

            <div class="chart-card">
                <h3>Test Results Comparison</h3>
                <p class="chart-subtitle">Number of tests by status</p>

                <div class="bar-chart">

                    <div class="bar-row">
                        <span>Passed</span>
                        <div class="bar-track">
                            <div class="bar-fill passed-fill"
                                 style="width:{passed_percent}%"></div>
                        </div>
                        <b>{passed}</b>
                    </div>

                    <div class="bar-row">
                        <span>Failed</span>
                        <div class="bar-track">
                            <div class="bar-fill failed-fill"
                                 style="width:{failed_percent}%"></div>
                        </div>
                        <b>{failed}</b>
                    </div>

                    <div class="bar-row">
                        <span>Skipped</span>
                        <div class="bar-track">
                            <div class="bar-fill skipped-fill"
                                 style="width:{skipped_percent}%"></div>
                        </div>
                        <b>{skipped}</b>
                    </div>

                </div>
            </div>

        </div>

        <div class="execution-heading">
            <h3>Test Execution Results</h3>
            <p>Detailed results of automated test cases</p>
        </div>

    </section>
    """

    prefix.append(dashboard)
