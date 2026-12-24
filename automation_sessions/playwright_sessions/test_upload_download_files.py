from playwright.sync_api import Page,expect
import time,os

def test_upload_single_file(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    # Upload single file
    page.locator("#singleFileInput").set_input_files("automation_sessions/TestFiles/Test1.txt")
    page.locator("//button[normalize-space()='Upload Single File']").click()
    time.sleep(3)

    # Validation
    expect(page.locator("#singleFileStatus")).to_contain_text("Test1.txt")
    print("File Upload Successful")
    time.sleep(3)

def test_upload_multiple_files(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/")

    # Upload multiple files
    files_list = ["automation_sessions/TestFiles/Test1.txt","automation_sessions/TestFiles/Test2.txt","automation_sessions/TestFiles/Test3.txt"]
    page.locator("#multipleFilesInput").set_input_files(files_list)
    page.locator("//button[normalize-space()='Upload Multiple Files']").click()
    time.sleep(3)

    # Validation
    msg_upload = page.locator("#multipleFilesStatus")
    expect(msg_upload).to_contain_text("Test1.txt")
    expect(msg_upload).to_contain_text("Test2.txt")
    print("Multiple files uploaded successfully...")
    time.sleep(3)

def test_download_file(page:Page):
    page.goto("https://testautomationpractice.blogspot.com/p/download-files_25.html")
    page.fill("#inputText","Welcome")
    page.click("#generateTxt")
    time.sleep(3)

    # Approach 1
    # register an event
    '''def handle_download(download):
        download.save_as("automation_sessions/Downloads/downloaded_file.txt")

    page.on("download", handle_download)'''

    # Approach 2 : Using lambda function
    page.on("download", lambda download:download.save_as("automation_sessions/Downloads/downloaded_file.txt"))

    page.click("#txtDownloadLink")
    page.wait_for_timeout(3000)
    if os.path.exists("automation_sessions/Downloads/downloaded_file.txt"):
        print("File Exists")
    else:
        print("File Not Exists")

def test_upload_multiple_files_assignment(page:Page):
    page.goto("https://davidwalsh.name/demo/multiple-file-upload.php")

    # Upload multiple files
    files_list = ["automation_sessions/TestFiles/Test1.txt","automation_sessions/TestFiles/Test2.txt","automation_sessions/TestFiles/Test3.txt"]
    page.locator("#filesToUpload").set_input_files(files_list)
    # page.locator("//button[normalize-space()='Upload Multiple Files']").click()
    time.sleep(3)

    # Validation
    msg_upload = page.locator("#fileList")
    expect(msg_upload).to_contain_text("Test1.txt")
    expect(msg_upload).to_contain_text("Test2.txt")
    print("Multiple files uploaded successfully...")
    time.sleep(3)