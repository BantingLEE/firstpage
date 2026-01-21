from playwright.sync_api import sync_playwright
import sys
import io

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

def diagnose_mobile_menu():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        # Set mobile viewport
        page.set_viewport_size({'width': 375, 'height': 667})
        page.goto('file:///D:/footballgame/index.html')
        page.wait_for_load_state('networkidle')
        
        print("=== Mobile Menu Diagnostics ===")
        
        # Check if button is in DOM
        button_in_dom = page.locator('.mobile-menu-btn').count() > 0
        print(f"Button in DOM: {button_in_dom}")
        
        if button_in_dom:
            btn = page.locator('.mobile-menu-btn')
            
            # Check visibility
            is_visible = btn.is_visible()
            print(f"Button is_visible(): {is_visible}")
            
            # Check display style
            display_style = btn.evaluate('el => window.getComputedStyle(el).display')
            print(f"Button display style: {display_style}")
            
            # Check computed style for visibility
            visibility_style = btn.evaluate('el => window.getComputedStyle(el).visibility')
            print(f"Button visibility style: {visibility_style}")
            
            # Check opacity
            opacity_style = btn.evaluate('el => window.getComputedStyle(el).opacity')
            print(f"Button opacity: {opacity_style}")
            
            # Check width and height
            bounding_box = btn.bounding_box()
            print(f"Button bounding box: {bounding_box}")
            
            # Check if parent is visible
            nav_links = page.locator('.nav-links')
            parent_visible = nav_links.is_visible()
            print(f"Nav links parent visible: {parent_visible}")
            
            # Take screenshot
            page.screenshot(path='D:/footballgame/test_screenshots/mobile_menu_debug.png', full_page=True)
            print("Screenshot saved to: mobile_menu_debug.png")
        
        browser.close()

if __name__ == '__main__':
    diagnose_mobile_menu()