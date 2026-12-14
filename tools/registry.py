from tools import apps, browser, files, gui

# The model can only call what is listed here
FUNCTIONS = [
    apps.open_application, apps.close_application,
    files.search_files, files.open_file, files.create_folder,
    files.create_file, files.rename_file,
    gui.type_text, gui.press_key, gui.take_screenshot,
    browser.open_website, browser.search_web,
]
TOOLS = {f.__name__: f for f in FUNCTIONS}
NEEDS_CONFIRM = {"close_application", "rename_file"}
