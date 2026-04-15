import sys
import os
import argparse

# PyInstaller 환경에서 Playwright가 내장 경로(_MEIxxx) 대신 시스템 사용자 경로에 브라우저를 설치/조회하도록 강제
os.environ["PLAYWRIGHT_BROWSERS_PATH"] = "0"

from scraper import scrape

def install_browsers_if_needed():
    """Automatically install Chromium for bundled executables without requiring python."""
    try:
        from playwright.__main__ import main as playwright_main
        print("Checking/installing embedded Playwright browsers... (this may take a minute on first run)")
        old_argv = sys.argv
        sys.argv = [sys.argv[0], 'install', 'chromium']
        try:
            playwright_main()
        except SystemExit:
            pass
        sys.argv = old_argv
    except Exception as e:
        print(f"Warning: Failed to automatically install playwright browsers. {e}")

def get_user_inputs(args):
    """Handles parsing CLI arguments and interactive user prompts cleanly."""
    start_pid = args.start
    end_pid = args.end
    workers = args.workers

    # If no scope arguments provided, ask interactively
    if start_pid is None and end_pid is None:
        choice = input("전체 수집하시겠습니까? (기본값: 전체수집) [Y/n] : ").strip().lower()
        if choice == 'n':
            try:
                start_input = input("시작할 문제 번호를 입력하세요 (예: 1000): ").strip()
                if start_input:
                    start_pid = int(start_input)
                
                end_input = input("종료할 문제 번호를 입력하세요 (예: 2000): ").strip()
                if end_input:
                    end_pid = int(end_input)
            except ValueError:
                print("잘못된 입력입니다. 전체 수집을 진행합니다.")
                start_pid = None
                end_pid = None
        else:
            print("전체 수집을 진행합니다!")
    else:
        start_disp = start_pid if start_pid is not None else "Start"
        end_disp = end_pid if end_pid is not None else "End"
        print(f"Range restricted: {start_disp} ~ {end_disp}")

    # If no workers provided, ask interactively
    if workers is None:
        try:
            worker_input = input("병렬 처리 수를 입력하세요 (기본값: 1): ").strip()
            workers = int(worker_input) if worker_input else 1
        except ValueError:
            workers = 1

    # WARNING: Do not allow excessive concurrency as it effectively acts like a DDoS attack
    # against BOJ and leads to permanent IP bans. Clamp at 5.
    if workers > 5:
        workers = 5

    return start_pid, end_pid, workers

def main():
    parser = argparse.ArgumentParser(description="BOJ Solution Scraper")
    parser.add_argument("--start", type=int, help="Starting problem ID to scrape", default=None)
    parser.add_argument("--end", type=int, help="Ending problem ID to scrape", default=None)
    parser.add_argument("--workers", type=int, help="Number of parallel workers (max 5)", default=None)
    
    args = parser.parse_args()
    
    print("=======================================")
    print(" Goodbye BOJ Scraper 😭")
    print("=======================================")
    
    start_pid, end_pid, workers = get_user_inputs(args)
    
    install_browsers_if_needed()
    
    print(f"병렬 {workers}개의 워커로 스크래핑을 시작합니다...")
    scrape(start_pid=start_pid, end_pid=end_pid, workers=workers)

if __name__ == "__main__":
    main()
