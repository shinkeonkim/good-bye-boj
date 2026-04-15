import os
import sys
import time
import concurrent.futures
from typing import List, Tuple, Optional
from playwright.sync_api import sync_playwright, Page, TimeoutError as PlaywrightTimeoutError

BASE_URL = "https://www.acmicpc.net"

def get_base_dir() -> str:
    """Get the true directory where the script or executable is located."""
    if getattr(sys, 'frozen', False):
        # Running inside a PyInstaller bundle
        return os.path.dirname(sys.executable)
    else:
        # Running via normal Python
        return os.path.dirname(os.path.abspath(__file__))

SOLUTIONS_DIR = os.path.join(get_base_dir(), "solutions")

def get_extension(lang_text: str) -> str:
    """Map language string to file extension."""
    lang_text = lang_text.lower().strip()
    if "python" in lang_text or "pypy" in lang_text: return "py"
    if "c++" in lang_text or "cpp" in lang_text: return "cpp"
    if "java" in lang_text and "script" not in lang_text: return "java"
    if "node" in lang_text or "javascript" in lang_text: return "js"
    if "rust" in lang_text: return "rs"
    if "go" in lang_text: return "go"
    if "c11" in lang_text or "c99" in lang_text or lang_text == "c": return "c"
    if "kotlin" in lang_text: return "kt"
    if "ruby" in lang_text: return "rb"
    if "swift" in lang_text: return "swift"
    return "txt"

def get_chunk_folder(pid: int) -> str:
    """Calculate 100-problem chunk folder name."""
    start = (pid // 100) * 100
    end = start + 99
    return f"{start:05d}~{end:05d}"

def safe_goto(page: Page, url: str, retries: int = 3, timeout: int = 60000) -> bool:
    """Navigate to URL with retry logic for 50x errors and timeouts."""
    for attempt in range(retries):
        try:
            response = page.goto(url, timeout=timeout, wait_until="domcontentloaded")
            if response and response.status in [502, 503, 504]:
                print(f"Server returned {response.status}. Retrying in 5s... ({attempt + 1}/{retries})")
                time.sleep(5)
                continue
            return True
        except PlaywrightTimeoutError:
            print(f"Timeout occurred. Retrying in 5s... ({attempt + 1}/{retries})")
            time.sleep(5)
        except Exception as e:
            print(f"Navigation error: {e}. Retrying in 5s... ({attempt + 1}/{retries})")
            time.sleep(5)
    return False

def login_and_get_user(page: Page) -> Tuple[Optional[str], Optional[list]]:
    """Handle user login and automatically extract user ID and session cookies."""
    print("Navigating to login page...")
    if not safe_goto(page, f"{BASE_URL}/login?next=%2F"):
        print("Failed to load login page.")
        return None, None

    print("=======================================")
    print("Please log in manually in the browser.")
    print("=======================================")
    input("Press Enter here in the terminal after you have logged in...")
    
    user_link = page.locator("ul.loginbar a[href^='/user/']").first
    if user_link.count() == 0:
        print("Failed to detect logged-in user ID. Make sure you are logged in!")
        return None, None
        
    user_id = user_link.inner_text().strip()
    print(f"\n=> Detected Logged-in User ID: {user_id}")
    
    cookies = page.context.cookies()
    return user_id, cookies

def fetch_solved_problems(page: Page, user_id: str, start_pid: Optional[int], end_pid: Optional[int]) -> List[int]:
    """Fetch profile page and extract filtered valid problem IDs."""
    print(f"Fetching solved problems for {user_id}...")
    if not safe_goto(page, f"{BASE_URL}/user/{user_id}"):
        print("Failed to fetch user profile.")
        return []

    problem_links = page.locator("a.result-ac").all()
    print(f"Found {len(problem_links)} candidate links.")

    solved_problems = set()
    for link in problem_links:
        try:
            pid_text = link.inner_text().strip()
            if pid_text.isdigit():
                solved_problems.add(int(pid_text))
        except Exception:
            pass

    sorted_problems = sorted(list(solved_problems))
    print(f"Total {len(sorted_problems)} unique solved problems found.")

    if start_pid is not None:
        sorted_problems = [p for p in sorted_problems if p >= start_pid]
    if end_pid is not None:
        sorted_problems = [p for p in sorted_problems if p <= end_pid]

    if start_pid is not None or end_pid is not None:
        print(f"Filtered to {len(sorted_problems)} problems within range.")

    return sorted_problems

def get_submissions_for_problem(page: Page, user_id: str, pid: int) -> List[Tuple[str, str, str]]:
    """Fetch the status page and return metadata logic of accepted submissions."""
    status_url = f"{BASE_URL}/status?option-status-pid=on&problem_id={pid}&user_id={user_id}&language_id=-1&result_id=4&from_mine=1"
    
    if not safe_goto(page, status_url):
        print(f"Failed to load status page for problem {pid}. Skipping.")
        return []

    source_elements = page.locator("tr td:nth-child(7) a[href^='/source/']").all()
    if not source_elements:
        print(f"No source link found for Problem {pid}. (You might not have a passing code visible)")
        time.sleep(1.5)
        return []

    submissions = []
    for el in source_elements:
        href = el.get_attribute("href")
        lang_text = el.inner_text().strip()
        submission_id = href.split("/")[-1]
        submissions.append((href, lang_text, submission_id))

    return submissions

def extract_source_code(page: Page, href: str) -> Optional[str]:
    """Navigate to source code URL and extract physical code text."""
    if not safe_goto(page, f"{BASE_URL}{href}"):
        return None

    code_content = ""
    if page.locator("textarea[name='source']").count() > 0:
        code_content = page.locator("textarea[name='source']").input_value()
    else:
        lines = page.locator(".CodeMirror-line").all_inner_texts()
        code_content = "\n".join(lines)
         
    if not code_content:
        if page.locator("pre.brush").count() > 0:
            code_content = page.locator("pre.brush").inner_text()

    return code_content

def save_code_to_disk(pid: int, submission_id: str, lang_text: str, code_content: str) -> None:
    """Save the downloaded code to the matching chunked directory."""
    chunk = get_chunk_folder(pid)
    problem_dir = os.path.join(SOLUTIONS_DIR, chunk, str(pid))
    os.makedirs(problem_dir, exist_ok=True)
    
    ext = get_extension(lang_text)
    filepath = os.path.join(problem_dir, f"{submission_id}.{ext}")
    
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(code_content)
        
    print(f"[*] Saved solution for {pid} to {filepath}")

def is_already_downloaded(pid: int, submission_id: str, lang_text: str) -> bool:
    """Check if submission already exists."""
    ext = get_extension(lang_text)
    chunk = get_chunk_folder(pid)
    filepath = os.path.join(SOLUTIONS_DIR, chunk, str(pid), f"{submission_id}.{ext}")
    return os.path.exists(filepath)

def process_single_problem(page: Page, user_id: str, pid: int) -> None:
    """Control logic for processing a single BOJ problem."""
    print(f"Fetching solutions for Problem {pid}...")
    submissions = get_submissions_for_problem(page, user_id, pid)
    
    if submissions:
        print(f"Found {len(submissions)} accepted submissions for problem {pid}.")
        
    for href, lang_text, submission_id in submissions:
        if is_already_downloaded(pid, submission_id, lang_text):
            ext = get_extension(lang_text)
            print(f"[*] Skipping {submission_id}.{ext} (Already downloaded)")
            continue

        print(f"Navigating to source: {href} (Lang: {lang_text})")
        code_content = extract_source_code(page, href)
        
        if not code_content:
            print(f"Could not extract code for {submission_id}.")
            time.sleep(2)
            continue
            
        save_code_to_disk(pid, submission_id, lang_text, code_content)
        
        # Delay between individual source downloads to minimize server load
        time.sleep(2)

def scrape_worker(user_id: str, cookies: list, user_agent: str, problems_subset: List[int]):
    """Thread-safe worker that instantiates its own browser, injects cookies, and scrapes."""
    with sync_playwright() as p:
        # Headless mode can trigger anti-bot if User-Agent says "HeadlessChrome" or differs from origin
        browser = p.chromium.launch(headless=True)
        context = browser.new_context(user_agent=user_agent)
        context.add_cookies(cookies)
        page = context.new_page()

        for pid in problems_subset:
            try:
                process_single_problem(page, user_id, pid)
            except Exception as e:
                print(f"Worker Error on Problem {pid}: {e}")

def scrape(start_pid: int = None, end_pid: int = None, workers: int = 1):
    """Main execution block managing context and high-level workflow."""
    with sync_playwright() as p:
        # Step 1: Headful login to grab cookies AND exact User-Agent
        browser = p.chromium.launch(headless=False)
        context = browser.new_context()
        page = context.new_page()

        user_agent = page.evaluate("navigator.userAgent")
        user_id, cookies = login_and_get_user(page)
        if not user_id or not cookies:
            return
            
        solved_problems = fetch_solved_problems(page, user_id, start_pid, end_pid)
        
        # If single worker, don't overcomplicate. Reuse the local browser.
        if workers <= 1:
            for pid in solved_problems:
                process_single_problem(page, user_id, pid)
            return
        
        # We grabbed what we needed. Close visual browser to prevent clutter.
        browser.close()

    # Step 2: ThreadPool scaling
    # Divide the solved_problems list uniformly for the workers
    chunk_size = max(1, len(solved_problems) // workers)
    chunks = [solved_problems[i * chunk_size:(i + 1) * chunk_size] for i in range(workers - 1)]
    chunks.append(solved_problems[(workers - 1) * chunk_size:]) # last chunk takes remainder
    chunks = [c for c in chunks if c] # Filter empties
    
    print(f"Spawning {len(chunks)} Headless Scraper Threads...")
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as executor:
        futures = [
            executor.submit(scrape_worker, user_id, cookies, user_agent, chunk) 
            for chunk in chunks
        ]
        concurrent.futures.wait(futures)

    print("All workers have completed their designated scraping tasks!")
