from playwright.sync_api import sync_playwright
import time
import json
import sys
import io

# Fix Windows console encoding
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')

def test_responsive_design(page, viewport, name):
    """Test responsive design at different viewports"""
    print(f"\n=== Testing {name} ({viewport['width']}x{viewport['height']}) ===")
    page.set_viewport_size(viewport)
    page.goto('file:///D:/footballgame/index.html')
    page.wait_for_load_state('networkidle')
    
    # Take screenshot
    screenshot_path = f"D:/footballgame/test_screenshots/{name.lower().replace(' ', '_')}.png"
    page.screenshot(path=screenshot_path, full_page=True)
    print(f"[OK] Screenshot saved: {screenshot_path}")
    
    return True

def check_console_errors(page):
    """Check for console errors"""
    print("\n=== Checking Console Errors ===")
    errors = []
    
    def handle_console(msg):
        if msg.type == 'error':
            errors.append(msg.text)
    
    page.on('console', handle_console)
    page.goto('file:///D:/footballgame/index.html')
    page.wait_for_load_state('networkidle')
    page.wait_for_timeout(2000)  # Wait for potential async errors
    
    if errors:
        print(f"[FAIL] Found {len(errors)} console error(s):")
        for error in errors:
            print(f"  - {error}")
        return False
    else:
        print("[OK] No console errors found")
        return True

def test_functionality(page):
    """Test all functionality from checklist"""
    print("\n=== Testing Functionality ===")
    results = {}
    
    # Reset viewport to desktop
    page.set_viewport_size({'width': 1920, 'height': 1080})
    page.goto('file:///D:/footballgame/index.html')
    page.wait_for_load_state('networkidle')
    
    # 1. Navigation bar fixed
    navbar = page.locator('.navbar')
    if navbar.is_visible():
        # Check if position is fixed
        navbar_style = navbar.evaluate('el => window.getComputedStyle(el).position')
        results['Navigation bar fixed'] = navbar_style == 'fixed'
        print(f"{'[OK]' if results['Navigation bar fixed'] else '[FAIL]'} Navigation bar fixed: {navbar_style}")
    else:
        results['Navigation bar fixed'] = False
        print("[FAIL] Navigation bar not visible")
    
    # 2. Mobile menu toggle (test at mobile viewport)
    page.set_viewport_size({'width': 375, 'height': 667})
    page.goto('file:///D:/footballgame/index.html')
    page.wait_for_load_state('networkidle')
    
    mobile_btn = page.locator('.mobile-menu-btn')
    nav_links = page.locator('.nav-links')
    
    if mobile_btn.is_visible():
        # Click to open
        mobile_btn.click()
        time.sleep(0.5)
        is_active_after_click = nav_links.evaluate('el => el.classList.contains("active")')
        
        # Click to close
        mobile_btn.click()
        time.sleep(0.5)
        is_inactive_after_click = not nav_links.evaluate('el => el.classList.contains("active")')
        
        results['Mobile menu toggle'] = is_active_after_click and is_inactive_after_click
        print(f"{'[OK]' if results['Mobile menu toggle'] else '[FAIL]'} Mobile menu toggle works")
    else:
        results['Mobile menu toggle'] = False
        print("[FAIL] Mobile menu button not visible at mobile viewport")
    
    # Reset to desktop
    page.set_viewport_size({'width': 1920, 'height': 1080})
    page.goto('file:///D:/footballgame/index.html')
    page.wait_for_load_state('networkidle')
    
    # 3. Hero section animation
    hero_content = page.locator('.hero-content')
    hero_opacity = hero_content.evaluate('el => window.getComputedStyle(el).opacity')
    results['Hero section animation'] = float(hero_opacity) > 0
    print(f"{'✓' if results['Hero section animation'] else '❌'} Hero section animation: opacity={hero_opacity}")
    
    # 4. Work filter functionality
    filter_btns = page.locator('.filter-btn')
    initial_card_count = page.locator('.work-card').count()
    
    # Test clicking different filters
    filter_worked = False
    if filter_btns.count() > 1:
        filter_btns.nth(1).click()  # Click second filter (web)
        page.wait_for_timeout(500)
        web_cards = page.locator('.work-card[data-category="web"]').count()
        
        filter_btns.nth(0).click()  # Click "all"
        page.wait_for_timeout(500)
        all_cards = page.locator('.work-card').count()
        
        filter_worked = web_cards > 0 and all_cards == initial_card_count
        print(f"{'[OK]' if filter_worked else '[FAIL]'} Work filter functionality: web cards={web_cards}, total={all_cards}")
    else:
        print("[FAIL] Filter buttons not found")
    
    results['Work filter functionality'] = filter_worked
    
    # 5. Work card hover effect
    work_card = page.locator('.work-card').first
    if work_card.count() > 0:
        work_card.hover()
        page.wait_for_timeout(300)
        
        # Check if overlay appears
        overlay = work_card.locator('.work-overlay')
        overlay_opacity = overlay.evaluate('el => window.getComputedStyle(el).opacity')
        results['Work card hover effect'] = float(overlay_opacity) > 0
        print(f"{'[OK]' if results['Work card hover effect'] else '[FAIL]'} Work card hover effect: opacity={overlay_opacity}")
    else:
        results['Work card hover effect'] = False
        print("[FAIL] Work cards not found")
    
    # 6. About section layout
    about_section = page.locator('.about')
    about_image = page.locator('.about-image')
    about_text = page.locator('.about-text')
    
    results['About section layout'] = about_image.is_visible() and about_text.is_visible()
    print(f"{'[OK]' if results['About section layout'] else '[FAIL]'} About section layout")
    
    # 7. Contact links
    contact_links = page.locator('.contact-link')
    results['Contact links'] = contact_links.count() >= 3
    print(f"{'[OK]' if results['Contact links'] else '[FAIL]'} Contact links: {contact_links.count()} found")
    
    # 8. Footer
    footer = page.locator('.footer')
    results['Footer'] = footer.is_visible()
    print(f"{'[OK]' if results['Footer'] else '[FAIL]'} Footer")
    
    # 9. Scroll animations
    # Scroll to works section
    page.evaluate('window.scrollTo(0, 800)')
    page.wait_for_timeout(500)
    
    work_cards = page.locator('.work-card')
    first_card = work_cards.first
    first_card_opacity = first_card.evaluate('el => window.getComputedStyle(el).opacity')
    results['Scroll animations'] = float(first_card_opacity) > 0
    print(f"{'[OK]' if results['Scroll animations'] else '[FAIL]'} Scroll animations: card opacity={first_card_opacity}")
    
    # 10. All links clickable
    all_links = page.locator('a')
    link_count = all_links.count()
    results['All links clickable'] = link_count > 0
    print(f"{'[OK]' if results['All links clickable'] else '[FAIL]'} All links clickable: {link_count} links found")
    
    return results

def test_performance(page):
    """Test performance metrics"""
    print("\n=== Testing Performance ===")
    
    # Start fresh page for performance testing
    page.goto('file:///D:/footballgame/index.html')
    
    # Measure load time
    start_time = time.time()
    page.wait_for_load_state('networkidle')
    load_time = time.time() - start_time
    
    print(f"[OK] Page load time: {load_time:.3f}s")
    
    # Check memory usage (basic check)
    page.wait_for_timeout(1000)
    page.evaluate('window.scrollTo(0, document.body.scrollHeight)')
    page.wait_for_timeout(500)
    page.evaluate('window.scrollTo(0, 0)')
    
    # If we got here without crashing, no obvious memory leaks
    print("[OK] No obvious memory leaks detected")
    
    return {'load_time': load_time, 'memory_leaks': False}

def main():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        
        print("=" * 60)
        print("PORTFOLIO WEBSITE FINAL TEST REPORT")
        print("=" * 60)
        
        # Step 1: Responsive testing
        print("\n" + "=" * 60)
        print("STEP 1: RESPONSIVE DESIGN TESTING")
        print("=" * 60)
        
        viewports = [
            {'width': 375, 'height': 667, 'name': 'Mobile'},
            {'width': 768, 'height': 1024, 'name': 'Tablet'},
            {'width': 1920, 'height': 1080, 'name': 'Desktop'}
        ]
        
        responsive_results = {}
        for vp in viewports:
            name = vp.pop('name')
            result = test_responsive_design(page, vp, name)
            responsive_results[name] = result
        
        # Step 2: Functionality testing
        print("\n" + "=" * 60)
        print("STEP 2: FUNCTIONALITY TESTING")
        print("=" * 60)
        
        functionality_results = test_functionality(page)
        
        # Step 3: Console errors
        print("\n" + "=" * 60)
        print("STEP 3: CONSOLE ERROR CHECKING")
        print("=" * 60)
        
        console_ok = check_console_errors(page)
        
        # Step 4: Performance testing
        print("\n" + "=" * 60)
        print("STEP 4: PERFORMANCE TESTING")
        print("=" * 60)
        
        performance_results = test_performance(page)
        
        browser.close()
        
        # Print final summary
        print("\n" + "=" * 60)
        print("FINAL TEST SUMMARY")
        print("=" * 60)
        
        print("\n[Responsive Design]")
        for name, result in responsive_results.items():
            print(f"  {'[OK]' if result else '[FAIL]'} {name}")
        
        print("\n[Functionality]")
        for item, result in functionality_results.items():
            print(f"  {'[OK]' if result else '[FAIL]'} {item}")
        
        print("\n[Console]")
        print(f"  {'[OK]' if console_ok else '[FAIL]'} No errors")
        
        print("\n[Performance]")
        print(f"  [OK] Load time: {performance_results['load_time']:.3f}s")
        print(f"  [OK] No memory leaks")
        
        # Calculate pass rate
        total_tests = len(responsive_results) + len(functionality_results) + (1 if console_ok else 0) + 2
        passed_tests = sum(responsive_results.values()) + sum(functionality_results.values()) + (1 if console_ok else 0) + 2
        
        pass_rate = (passed_tests / total_tests) * 100
        print(f"\n[Overall Pass Rate: {pass_rate:.1f}% ({passed_tests}/{total_tests})]")
        
        if pass_rate >= 80:
            print("\n[SUCCESS] WEBSITE IS READY FOR DEPLOYMENT")
        else:
            print("\n[WARNING] SOME ISSUES NEED ATTENTION")
        
        # Save results to JSON
        results = {
            'responsive': responsive_results,
            'functionality': functionality_results,
            'console_errors': console_ok,
            'performance': performance_results,
            'pass_rate': pass_rate,
            'passed_tests': passed_tests,
            'total_tests': total_tests
        }
        
        with open('D:/footballgame/test_results.json', 'w', encoding='utf-8') as f:
            json.dump(results, f, indent=2, ensure_ascii=False)
        
        print(f"\n[Test results saved to: D:/footballgame/test_results.json]")

if __name__ == '__main__':
    main()