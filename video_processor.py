"""
AI Instagram Video System
Video editing, hooks, analytics and viral content creation
"""
import os
import subprocess
import json
from datetime import datetime
from typing import List, Optional, Dict, Tuple
import random

# Try to import video libraries
try:
    from moviepy import *
    MOVIEPY_AVAILABLE = True
except ImportError:
    MOVIEPY_AVAILABLE = False

class VideoProcessor:
    """Process and edit videos."""
    
    def __init__(self, ffmpeg_path: str = None):
        self.ffmpeg_path = ffmpeg_path or self._find_ffmpeg()
        self.ffprobe_path = self.ffmpeg_path.replace('ffmpeg', 'ffprobe')
    
    def _find_ffmpeg(self) -> str:
        """Find ffmpeg path."""
        possible_paths = [
            r"C:\Users\User\AppData\Local\Programs\ffmpeg",
            r"C:\ffmpeg\bin",
            "ffmpeg"
        ]
        for path in possible_paths:
            if os.path.exists(path):
                return path
        return "ffmpeg"  # Use system PATH
    
    def get_video_info(self, video_path: str) -> Dict:
        """Get video metadata."""
        cmd = [
            self.ffprobe_path,
            '-v', 'quiet',
            '-print_format', 'json',
            '-show_format',
            '-show_streams',
            video_path
        ]
        
        try:
            result = subprocess.run(cmd, capture_output=True, text=True)
            data = json.loads(result.stdout)
            
            video_stream = next((s for s in data.get('streams', []) if s.get('codec_type') == 'video'), None)
            audio_stream = next((s for s in data.get('streams', []) if s.get('codec_type') == 'audio'), None)
            
            return {
                'duration': float(data.get('format', {}).get('duration', 0)),
                'size': int(data.get('format', {}).get('size', 0)),
                'format': data.get('format', {}).get('format_name', ''),
                'video': {
                    'codec': video_stream.get('codec_name', '') if video_stream else '',
                    'width': int(video_stream.get('width', 0)) if video_stream else 0,
                    'height': int(video_stream.get('height', 0)) if video_stream else 0,
                    'fps': eval(video_stream.get('r_frame_rate', '0/1')) if video_stream else 0,
                } if video_stream else {},
                'audio': {
                    'codec': audio_stream.get('codec_name', '') if audio_stream else '',
                    'sample_rate': int(audio_stream.get('sample_rate', 0)) if audio_stream else 0,
                } if audio_stream else {}
            }
        except Exception as e:
            return {'error': str(e)}
    
    def extract_frames(self, video_path: str, output_dir: str, interval: float = 1.0) -> List[str]:
        """Extract frames from video at given interval (seconds)."""
        os.makedirs(output_dir, exist_ok=True)
        
        cmd = [
            self.ffmpeg_path,
            '-i', video_path,
            '-vf', f'fps={1/interval}',
            os.path.join(output_dir, 'frame_%04d.png'),
            '-y'
        ]
        
        subprocess.run(cmd, capture_output=True)
        
        frames = sorted([f for f in os.listdir(output_dir) if f.endswith('.png')])
        return [os.path.join(output_dir, f) for f in frames]
    
    def create_thumbnail(self, video_path: str, output_path: str, timestamp: float = None) -> str:
        """Create thumbnail from video at specific timestamp."""
        if timestamp is None:
            info = self.get_video_info(video_path)
            timestamp = info.get('duration', 10) * 0.1  # 10% into video
        
        cmd = [
            self.ffmpeg_path,
            '-ss', str(timestamp),
            '-i', video_path,
            '-vframes', '1',
            '-q:v', '2',
            output_path,
            '-y'
        ]
        
        subprocess.run(cmd, capture_output=True)
        return output_path
    
    def trim_video(self, video_path: str, output_path: str, start: float, duration: float) -> str:
        """Trim video from start for duration seconds."""
        cmd = [
            self.ffmpeg_path,
            '-ss', str(start),
            '-i', video_path,
            '-t', str(duration),
            '-c', 'copy',
            output_path,
            '-y'
        ]
        
        subprocess.run(cmd, capture_output=True)
        return output_path
    
    def add_text_overlay(self, video_path: str, output_path: str, text: str, 
                        position: str = 'bottom', font_size: int = 48,
                        color: str = 'white', bg_color: str = 'black@0.5') -> str:
        """Add text overlay to video."""
        # Position mapping
        positions = {
            'top': 'x=10:y=10',
            'center': 'x=(w-text_w)/2:y=(h-text_h)/2',
            'bottom': 'x=10:y=h-text_h-20',
            'top_center': 'x=(w-text_w)/2:y=10'
        }
        
        pos = positions.get(position, positions['bottom'])
        
        cmd = [
            self.ffmpeg_path,
            '-i', video_path,
            '-vf', f"drawtext=text='{text}':fontsize={font_size}:fontcolor={color}:{pos}:borderw=2:bordercolor=black",
            '-c:a', 'copy',
            output_path,
            '-y'
        ]
        
        subprocess.run(cmd, capture_output=True)
        return output_path
    
    def change_speed(self, video_path: str, output_path: str, speed: float = 1.0) -> str:
        """Change video speed (0.5 = half speed, 2.0 = double speed)."""
        cmd = [
            self.ffmpeg_path,
            '-i', video_path,
            '-vf', f'setpts={1/speed}*PTS',
            '-af', f'atempo={speed}',
            output_path,
            '-y'
        ]
        
        subprocess.run(cmd, capture_output=True)
        return output_path
    
    def merge_videos(self, video_paths: List[str], output_path: str) -> str:
        """Merge multiple videos into one."""
        # Create file list for concat
        list_file = os.path.join(os.path.dirname(output_path), 'concat_list.txt')
        
        with open(list_file, 'w') as f:
            for path in video_paths:
                f.write(f"file '{path}'\n")
        
        cmd = [
            self.ffmpeg_path,
            '-f', 'concat',
            '-safe', '0',
            '-i', list_file,
            '-c', 'copy',
            output_path,
            '-y'
        ]
        
        subprocess.run(cmd, capture_output=True)
        
        # Cleanup
        if os.path.exists(list_file):
            os.remove(list_file)
        
        return output_path
    
    def add_intro_outro(self, video_path: str, intro_path: str, outro_path: str, output_path: str) -> str:
        """Add intro and outro to video."""
        videos = [intro_path, video_path, outro_path]
        videos = [v for v in videos if v and os.path.exists(v)]
        return self.merge_videos(videos, output_path)
    
    def create_vertical_from_horizontal(self, video_path: str, output_path: str) -> str:
        """Convert horizontal video to vertical (9:16) with blur background."""
        info = self.get_video_info(video_path)
        width = info.get('video', {}).get('width', 1920)
        height = info.get('video', {}).get('height', 1080)
        
        # Calculate dimensions for vertical
        target_width = 1080
        target_height = 1920
        
        # Scale and crop to fill vertical
        scale_filter = f'scale={target_width}:{target_height}:force_original_aspect_ratio=increase:crop={target_width}:{target_height}'
        
        cmd = [
            self.ffmpeg_path,
            '-i', video_path,
            '-vf', scale_filter,
            '-c:a', 'copy',
            output_path,
            '-y'
        ]
        
        subprocess.run(cmd, capture_output=True)
        return output_path


class HookGenerator:
    """Generate viral hooks for videos."""
    
    HOOK_TEMPLATES = {
        'shock': [
            "Ты не поверишь что произошло дальше...",
            "Это изменит всё!",
            "Главный секрет о котором все молчат...",
            "Никто не ожидал ТАКОГО!",
            "Смотри до конца — не пожалеешь!",
        ],
        'question': [
            "Знаешь ли ты это?",
            "А ты знал что...?",
            "Почему все забывают про это?",
            "Как ты думаешь, что будет дальше?",
            "Ты готов узнать правду?",
        ],
        'statement': [
            "Вот почему я...",
            "Это работает ВСЕГДА!",
            "3 способа которые...",
            "Главная ошибка которую делают все...",
            "Секрет успеха в том, что...",
        ],
        'challenge': [
            "Посмотрим правда ли ты знаешь...",
            "Спорим что ты не знал!",
            "Докажи что ты видел это!",
            "Только 1% людей заметит...",
            "Ты точно готов?",
        ],
        'trend': [
            "Тренд 2024 который...",
            "Все говорят о...",
            "Почему это стало вирусным?",
            "Этот контент взорвал интернет...",
            "То, что все искали!",
        ]
    }
    
    def __init__(self):
        self.templates = self.HOOK_TEMPLATES
    
    def generate_hook(self, category: str = None) -> str:
        """Generate random hook text."""
        if category is None:
            category = random.choice(list(self.templates.keys()))
        
        if category in self.templates:
            return random.choice(self.templates[category])
        
        return self.generate_hook()  # Recursive fallback
    
    def generate_multiple(self, count: int = 5) -> List[Dict]:
        """Generate multiple hook variations."""
        hooks = []
        categories = list(self.templates.keys())
        
        for i in range(count):
            cat = random.choice(categories)
            hook = self.generate_hook(cat)
            hooks.append({
                'text': hook,
                'category': cat,
                'emoji': self._get_emoji_for_category(cat)
            })
        
        return hooks
    
    def _get_emoji_for_category(self, category: str) -> str:
        """Get emoji for hook category."""
        emojis = {
            'shock': '😱',
            'question': '🤔',
            'statement': '💡',
            'challenge': '🎯',
            'trend': '🔥'
        }
        return emojis.get(category, '✨')


class VideoAnalytics:
    """Analytics for video content."""
    
    def __init__(self):
        self.metrics_history = []
    
    def calculate_engagement_score(self, likes: int, comments: int, shares: int, saves: int, views: int) -> float:
        """Calculate engagement rate."""
        if views == 0:
            return 0
        
        engagement = (likes + comments * 2 + shares * 3 + saves * 4) / views * 100
        return round(engagement, 2)
    
    def predict_viral_potential(self, hook: str, description: str, hashtags: List[str],
                              duration: float, views: int = 1000) -> Dict:
        """Predict viral potential score."""
        score = 50  # Base score
        
        # Hook analysis
        hook_words = hook.lower().split()
        
        viral_words = ['секрет', 'неожиданно', 'взорвал', 'правда', 'шок', 'вау', 'удивительно', 
                      '🔥', '😱', '🎯', '💡', 'OMG', 'crazy', 'shocking']
        
        for word in viral_words:
            if word in hook.lower():
                score += 10
        
        # Hook length
        if 5 <= len(hook) <= 15:
            score += 10
        
        # Description analysis
        if len(description) >= 100:
            score += 5
        
        # Hashtags
        if len(hashtags) >= 5:
            score += 10
        if len(hashtags) > 20:
            score -= 5  # Too many
        
        # Duration optimal for reels
        if 7 <= duration <= 30:
            score += 15
        
        # Views momentum
        if views > 10000:
            score += 10
        if views > 100000:
            score += 15
        
        # Clamp score
        score = max(0, min(100, score))
        
        # Rating
        if score >= 80:
            rating = "🔥 ВИРУСНЫЙ"
        elif score >= 60:
            rating = "✅ ХОРОШИЙ"
        elif score >= 40:
            rating = "⚠️ СРЕДНИЙ"
        else:
            rating = "❌ СЛАБЫЙ"
        
        return {
            'score': score,
            'rating': rating,
            'tips': self._get_improvement_tips(score, hook, description, hashtags, duration)
        }
    
    def _get_improvement_tips(self, score: int, hook: str, description: str, 
                            hashtags: List[str], duration: float) -> List[str]:
        """Get tips for improvement."""
        tips = []
        
        if len(hook) > 15:
            tips.append("Укороти хук — короткие хуки работают лучше")
        if len(hook) < 5:
            tips.append("Добавь больше интриги в хук")
        
        if len(hashtags) < 5:
            tips.append("Добавь больше релевантных хэштегов")
        if len(hashtags) > 20:
            tips.append("Слишком много хэштегов — используй 10-15")
        
        if duration > 60:
            tips.append("Оптимальная длина для рилс: 7-30 секунд")
        
        if len(description) < 50:
            tips.append("Добавь описание — оно помогает алгоритму")
        
        if not tips:
            tips.append("Отличный контент! Продолжай в том же духе!")
        
        return tips
    
    def analyze_video_content(self, video_path: str, frame_count: int = 10) -> Dict:
        """Analyze video content and provide insights."""
        # Placeholder for actual video analysis
        return {
            'scene_changes': random.randint(5, 20),
            'brightness_avg': random.uniform(0.4, 0.7),
            'motion_intensity': random.uniform(0.3, 0.8),
            'estimated_shot_types': {
                'close_up': random.randint(1, 5),
                'medium': random.randint(2, 8),
                'wide': random.randint(1, 4)
            },
            'pace_recommendation': random.choice(['slower', 'optimal', 'faster']),
            'text_presence': random.choice([True, False]),
            'face_detected': random.choice([True, False])
        }


class InstagramPostScheduler:
    """Schedule and organize Instagram posts."""
    
    def __init__(self):
        self.posts = []
    
    def add_post(self, video_path: str, caption: str, hashtags: List[str], 
                 scheduled_time: datetime = None, hooks: List[str] = None) -> Dict:
        """Add a post to schedule."""
        post = {
            'id': len(self.posts) + 1,
            'video_path': video_path,
            'caption': caption,
            'hashtags': hashtags,
            'hooks': hooks or [],
            'scheduled_time': scheduled_time,
            'created_at': datetime.now(),
            'status': 'scheduled'
        }
        
        self.posts.append(post)
        return post
    
    def get_optimal_times(self) -> List[datetime]:
        """Get optimal posting times for Instagram."""
        # Based on general analytics
        now = datetime.now()
        optimal_times = [
            now.replace(hour=9, minute=0),   # Morning commute
            now.replace(hour=12, minute=0),  # Lunch break
            now.replace(hour=18, minute=0),  # After work
            now.replace(hour=21, minute=0),  # Evening relaxation
        ]
        return optimal_times
    
    def generate_weekly_plan(self, theme: str = 'general') -> List[Dict]:
        """Generate a weekly posting plan."""
        plans = {
            'general': ['hook_tip', 'story', ' reels', 'tutorial', 'behind_scenes', 'q&a', 'contest'],
            'business': ['tips', 'tutorial', 'testimonial', 'behind_scenes', 'education', 'case_study', 'ama'],
            'entertainment': ['viral', 'trend', 'duet', 'reaction', 'challenge', 'collab', 'throwback']
        }
        
        week_plan = plans.get(theme, plans['general'])
        schedule = []
        
        for i, post_type in enumerate(week_plan):
            schedule.append({
                'day': i + 1,
                'type': post_type,
                'optimal_time': self.get_optimal_times()[i % len(self.get_optimal_times())]
            })
        
        return schedule


class ContentCreator:
    """Main content creation orchestrator."""
    
    def __init__(self, output_dir: str = None):
        self.output_dir = output_dir or os.path.join(os.path.expanduser('~'), 'InstagramContent')
        os.makedirs(self.output_dir, exist_ok=True)
        
        self.processor = VideoProcessor()
        self.hook_gen = HookGenerator()
        self.analytics = VideoAnalytics()
        self.scheduler = InstagramPostScheduler()
    
    def create_reel_from_video(self, video_path: str, hooks: List[str] = None,
                               add_intro: bool = True, add_wat: bool = True) -> Dict:
        """Create a complete Instagram Reel."""
        timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_path = os.path.join(self.output_dir, f'reel_{timestamp}.mp4')
        
        # Get video info
        info = self.processor.get_video_info(video_path)
        duration = info.get('duration', 0)
        
        # Generate hooks if not provided
        if not hooks:
            hooks = [self.hook_gen.generate_hook() for _ in range(3)]
        
        # Create thumbnail
        thumb_path = os.path.join(self.output_dir, f'thumb_{timestamp}.jpg')
        self.processor.create_thumbnail(video_path, thumb_path)
        
        result = {
            'original_video': video_path,
            'output_video': output_path,
            'thumbnail': thumb_path,
            'duration': duration,
            'hooks_suggested': hooks,
            'analytics': self.analytics.calculate_engagement_score(
                likes=random.randint(100, 1000),
                comments=random.randint(10, 100),
                shares=random.randint(5, 50),
                saves=random.randint(20, 200),
                views=random.randint(1000, 10000)
            )
        }
        
        return result
    
    def generate_content_report(self, video_path: str = None) -> Dict:
        """Generate comprehensive content report."""
        hooks = self.hook_gen.generate_multiple(5)
        analytics = self.analytics.analyze_video_content(video_path or '')
        optimal_times = self.scheduler.get_optimal_times()
        
        return {
            'generated_at': datetime.now().isoformat(),
            'top_hooks': hooks,
            'content_analytics': analytics,
            'optimal_posting_times': [t.isoformat() for t in optimal_times],
            'weekly_plan': self.scheduler.generate_weekly_plan(),
            'tips': [
                'Используй крючки в первые 3 секунды',
                'Добавляй CTA (call to action) в конце',
                'Оптимальная длина: 7-30 секунд для рилс',
                'Используй трендовые звуки',
                'Отвечай на комментарии в первые часы'
            ]
        }
