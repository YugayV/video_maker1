"""
AI Instagram Video System - Main CLI Interface
"""
import os
import sys
import json
from datetime import datetime

# Add current directory to path
sys.path.insert(0, os.path.dirname(__file__))

from video_processor import VideoProcessor, HookGenerator, VideoAnalytics, ContentCreator

class Colors:
    RESET = "\033[0m"
    RED = "\033[91m"
    GREEN = "\033[92m"
    YELLOW = "\033[93m"
    BLUE = "\033[94m"
    MAGENTA = "\033[95m"
    CYAN = "\033[96m"
    BOLD = "\033[1m"

def print_banner():
    print(f"""
{Colors.CYAN}{Colors.BOLD}
╔════════════════════════════════════════════════════════════════╗
║       AI INSTAGRAM VIDEO SYSTEM v1.0                         ║
║       Hooks • Analytics • Viral Content                    ║
╚════════════════════════════════════════════════════════════════╝
{Colors.RESET}
""")

def print_menu():
    print(f"""
{Colors.YELLOW}╔════════════════════════════════════════════════════════════════╗{Colors.RESET}")
    print(f"{Colors.YELLOW}║  1.{Colors.GREEN} Generate Hooks for Video{Colors.RESET}")
    print(f"{Colors.YELLOW}║  2.{Colors.CYAN} Analyze Video{Colors.RESET}")
    print(f"{Colors.YELLOW}║  3.{Colors.MAGENTA} Create Reel from Video{Colors.RESET}")
    print(f"{Colors.YELLOW}║  4.{Colors.BLUE} Predict Viral Potential{Colors.RESET}")
    print(f"{Colors.YELLOW}║  5.{Colors.RED} Full Content Report{Colors.RESET}")
    print(f"{Colors.YELLOW}║  6.{Colors.GREEN} Video Info{Colors.RESET}")
    print(f"{Colors.YELLOW}║  0.{Colors.RED} Exit{Colors.RESET}")
    print(f"{Colors.YELLOW}╚════════════════════════════════════════════════════════════════╝{Colors.RESET}
""")

def generate_hooks(hook_gen):
    """Generate viral hooks."""
    print(f"\n{Colors.CYAN}Generating viral hooks...{Colors.RESET}\n")
    
    hooks = hook_gen.generate_multiple(10)
    
    print(f"{Colors.GREEN}{'='*60}")
    print(f"{Colors.GREEN}TOP 10 HOOKS FOR YOUR VIDEO:")
    print(f"{Colors.GREEN}{'='*60}\n")
    
    categories = {
        'shock': '😱 ШОК',
        'question': '🤔 ВОПРОС',
        'statement': '💡 УТВЕРЖДЕНИЕ',
        'challenge': '🎯 ЧЕЛЛЕНДЖ',
        'trend': '🔥 ТРЕНД'
    }
    
    for i, hook in enumerate(hooks, 1):
        cat_emoji = categories.get(hook['category'], '✨')
        print(f"{Colors.YELLOW}{i}. {cat_emoji} [{hook['category'].upper()}]{Colors.RESET}")
        print(f"   {Colors.WHITE}\"{hook['text']}\"{Colors.RESET}")
        print()

def analyze_video(processor, video_path):
    """Analyze video content."""
    if not os.path.exists(video_path):
        print(f"{Colors.RED}❌ Video file not found: {video_path}{Colors.RESET}")
        return
    
    print(f"\n{Colors.CYAN}Analyzing video...{Colors.RESET}\n")
    
    info = processor.get_video_info(video_path)
    
    if 'error' in info:
        print(f"{Colors.RED}❌ Error: {info['error']}{Colors.RESET}")
        return
    
    print(f"{Colors.GREEN}{'='*60}")
    print(f"{Colors.GREEN}VIDEO ANALYSIS:")
    print(f"{Colors.GREEN}{'='*60}\n")
    
    print(f"{Colors.YELLOW}📊 General Info:{Colors.RESET}")
    print(f"   Duration: {info.get('duration', 0):.1f} seconds")
    print(f"   Format: {info.get('format', 'N/A')}")
    print(f"   Size: {info.get('size', 0) / 1024 / 1024:.1f} MB\n")
    
    video = info.get('video', {})
    if video:
        print(f"{Colors.YELLOW}🎬 Video Stream:{Colors.RESET}")
        print(f"   Codec: {video.get('codec', 'N/A')}")
        print(f"   Resolution: {video.get('width', 0)}x{video.get('height', 0)}")
        print(f"   FPS: {video.get('fps', 0):.2f}\n")
    
    audio = info.get('audio', {})
    if audio:
        print(f"{Colors.YELLOW}🔊 Audio Stream:{Colors.RESET}")
        print(f"   Codec: {audio.get('codec', 'N/A')}")
        print(f"   Sample Rate: {audio.get('sample_rate', 0)} Hz\n")

def create_reel(creator, video_path, hooks_text=None):
    """Create Instagram Reel."""
    if not os.path.exists(video_path):
        print(f"{Colors.RED}❌ Video file not found: {video_path}{Colors.RESET}")
        return
    
    print(f"\n{Colors.CYAN}Creating Instagram Reel...{Colors.RESET}\n")
    
    hooks = hooks_text.split(',') if hooks_text else None
    
    result = creator.create_reel_from_video(video_path, hooks)
    
    print(f"{Colors.GREEN}{'='*60}")
    print(f"{Colors.GREEN}REEL CREATED:")
    print(f"{Colors.GREEN}{'='*60}\n")
    
    print(f"{Colors.YELLOW}📹 Output Video:{Colors.RESET}")
    print(f"   {result['output_video']}\n")
    
    print(f"{Colors.YELLOW}🖼️ Thumbnail:{Colors.RESET}")
    print(f"   {result['thumbnail']}\n")
    
    print(f"{Colors.YELLOW}📊 Engagement Score:{Colors.RESET}")
    eng = result['analytics']
    print(f"   Score: {eng:.1f}%\n")
    
    print(f"{Colors.YELLOW}🪝 Suggested Hooks:{Colors.RESET}")
    for i, hook in enumerate(result['hooks_suggested'][:3], 1):
        print(f"   {i}. {hook}")

def predict_viral(analytics, hook, description, hashtags, duration, views):
    """Predict viral potential."""
    print(f"\n{Colors.CYAN}Calculating viral potential...{Colors.RESET}\n")
    
    hashtags_list = [h.strip() for h in hashtags.split(',')] if hashtags else []
    
    result = analytics.predict_viral_potential(
        hook=hook,
        description=description,
        hashtags=hashtags_list,
        duration=float(duration) if duration else 15,
        views=int(views) if views else 1000
    )
    
    print(f"{Colors.GREEN}{'='*60}")
    print(f"{Colors.GREEN}VIRAL POTENTIAL ANALYSIS:")
    print(f"{Colors.GREEN}{'='*60}\n")
    
    score = result['score']
    rating = result['rating']
    
    # Color based on score
    if score >= 80:
        score_color = Colors.GREEN
    elif score >= 50:
        score_color = Colors.YELLOW
    else:
        score_color = Colors.RED
    
    print(f"{Colors.YELLOW}📊 Score: {score_color}{score}/100{Colors.RESET}")
    print(f"{Colors.YELLOW}🏷️ Rating: {score_color}{rating}{Colors.RESET}\n")
    
    print(f"{Colors.YELLOW}💡 Improvement Tips:{Colors.RESET}")
    for tip in result['tips']:
        print(f"   • {tip}")
    print()

def full_report(creator):
    """Generate full content report."""
    print(f"\n{Colors.CYAN}Generating Full Content Report...{Colors.RESET}\n")
    
    report = creator.generate_content_report()
    
    print(f"{Colors.GREEN}{'='*60}")
    print(f"{Colors.GREEN}FULL CONTENT REPORT:")
    print(f"{Colors.GREEN}{'='*60}\n")
    
    print(f"{Colors.YELLOW}🪝 Top Hooks:{Colors.RESET}")
    for i, hook in enumerate(report['top_hooks'][:5], 1):
        print(f"   {i}. [{hook['category']}] {hook['text']} {hook['emoji']}")
    print()
    
    print(f"{Colors.YELLOW}⏰ Optimal Posting Times:{Colors.RESET}")
    for i, time in enumerate(report['optimal_posting_times'], 1):
        print(f"   {i}. {time}")
    print()
    
    print(f"{Colors.YELLOW}📅 Weekly Content Plan:{Colors.RESET}")
    for day in report['weekly_plan']:
        print(f"   Day {day['day']}: {day['type']}")
    print()
    
    print(f"{Colors.YELLOW}💡 General Tips:{Colors.RESET}")
    for tip in report['tips']:
        print(f"   • {tip}")
    print()

def main():
    """Main function."""
    print_banner()
    
    creator = ContentCreator()
    processor = creator.processor
    hook_gen = creator.hook_gen
    analytics = creator.analytics
    
    while True:
        print_menu()
        choice = input(f"{Colors.CYAN}Select option (0-6): {Colors.RESET}").strip()
        
        if choice == '1':
            generate_hooks(hook_gen)
        
        elif choice == '2':
            video_path = input(f"{Colors.CYAN}Enter video path: {Colors.RESET}").strip()
            if video_path:
                analyze_video(processor, video_path)
        
        elif choice == '3':
            video_path = input(f"{Colors.CYAN}Enter video path: {Colors.RESET}").strip()
            if video_path:
                hooks_text = input(f"{Colors.CYAN}Enter hooks (comma separated, optional): {Colors.RESET}").strip()
                create_reel(creator, video_path, hooks_text)
        
        elif choice == '4':
            print(f"\n{Colors.CYAN}VIRAL POTENTIAL PREDICTOR:{Colors.RESET}\n")
            hook = input(f"{Colors.CYAN}Enter hook text: {Colors.RESET}").strip()
            description = input(f"{Colors.CYAN}Enter description: {Colors.RESET}").strip()
            hashtags = input(f"{Colors.CYAN}Enter hashtags (comma separated): {Colors.RESET}").strip()
            duration = input(f"{Colors.CYAN}Enter video duration (seconds): {Colors.RESET}").strip()
            views = input(f"{Colors.CYAN}Enter current views (optional): {Colors.RESET}").strip()
            
            predict_viral(analytics, hook, description, hashtags, duration, views)
        
        elif choice == '5':
            full_report(creator)
        
        elif choice == '6':
            video_path = input(f"{Colors.CYAN}Enter video path: {Colors.RESET}").strip()
            if video_path:
                info = processor.get_video_info(video_path)
                print(json.dumps(info, indent=2))
        
        elif choice == '0':
            print(f"\n{Colors.GREEN}Goodbye! 👋{Colors.RESET}\n")
            break
        
        else:
            print(f"{Colors.RED}Invalid option!{Colors.RESET}")
        
        input(f"\n{Colors.YELLOW}Press Enter to continue...{Colors.RESET}")

if __name__ == "__main__":
    main()
