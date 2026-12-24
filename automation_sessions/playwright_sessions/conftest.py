from pathlib import Path
import allure, pytest
from slugify import slugify

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item,call):
    pytest_html = item.config.pluginmanager.getplugin("html")
    outcome = yield
    screen_file = ''
    report = outcome.get_result()
    extra = getattr(report,"extra",[])
    if report.when == "call":
        xfail = hasattr(report,"wasxfail")
        if report.failed or xfail and "page" in item.funcargs:
            page = item.funcargs.get("page")
            screenshot_dir = Path("screenshots")
            screenshot_dir.mkdir(exist_ok=True)
            screen_file = str(screenshot_dir/f"{slugify(item.nodeid)}.png")
            page.screenshot(path=screen_file)

        # for attaching the screenshot to the report
        if (report.skipped and xfail) or (report.failed and not xfail):
            # add the screenshot to the html report
            extra.append(pytest_html.extras.png(screen_file))
            # Attach to allure-report
            allure.attach(
                screen_file,
                name="Failure Screenshot",
                attachment_type=allure.attachment_type.PNG
            )
        report.extra = extra

