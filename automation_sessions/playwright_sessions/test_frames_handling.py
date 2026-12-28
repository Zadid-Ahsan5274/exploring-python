from playwright.sync_api import Page,expect

def test_handle_frames(page:Page):
    page.goto("https://ui.vision/demo/webtest/frames/")
    page.wait_for_timeout(3000)
    frames = page.frames
    print("Number of frames = ",len(frames)) # 7
    # assert len(frames) == 7

    # frame 1
    # frame1 = page.frame_locator("frame[src='frame_1.html']") # option 1: get the frame using css
    frame1 = page.frame(url="https://ui.vision/demo/webtest/frames/frame_1") # option 2: get the frame using url
    # frame1 = page.frame("name of the frame") # option 3: get the frame using frame name
    inputbox = frame1.locator("//input[@name='mytext1']")
    inputbox.fill("Welcome")
    expect(inputbox).to_have_value("Welcome")

def test_inner_frames(page:Page):
    page.goto("https://ui.vision/demo/webtest/frames/")

    # frame 3
    # frame3 = page.frame_locator("frame[src='frame_3.html']") # locate the frame 3
    frame3 = page.frame(url="https://ui.vision/demo/webtest/frames/frame_3") # locate the frame 3
    frame3.locator("input[name='mytext3']").fill("Welcome")
    child_frames = frame3.child_frames
    print("Number of child frames inside frame 3 =====> ",len(child_frames))
    inner_frame = child_frames[0]
    radio_button = inner_frame.get_by_label("I am a human")
    radio_button.click()
    expect(radio_button).to_be_checked()
    page.wait_for_timeout(3000)