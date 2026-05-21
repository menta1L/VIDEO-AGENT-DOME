
from moviepy import VideoFileClip, concatenate_videoclips, CompositeVideoClip, TextClip, AudioFileClip, CompositeAudioClip
import os


class VideoEditor:
    def __init__(self):
        self.clips = []

    def load_video(self, video_path):
        if not os.path.exists(video_path):
            raise FileNotFoundError(f"视频文件不存在: {video_path}")
        return VideoFileClip(video_path)

    def trim_video(self, video_path, start_time, end_time, output_path):
        clip = self.load_video(video_path)
        trimmed = clip.subclipped(start_time, end_time)
        trimmed.write_videofile(output_path, codec='libx264', audio_codec='aac')
        trimmed.close()
        clip.close()
        return output_path

    def merge_videos(self, video_paths, output_path):
        clips = [self.load_video(path) for path in video_paths]
        final_clip = concatenate_videoclips(clips)
        final_clip.write_videofile(output_path, codec='libx264', audio_codec='aac')
        for clip in clips:
            clip.close()
        final_clip.close()
        return output_path

    def add_text_overlay(self, video_path, text, position=('center', 'top'), fontsize=70, color='white', duration=None, output_path=None):
        clip = self.load_video(video_path)
        text_clip = TextClip(text, fontsize=fontsize, color=color)
        text_clip = text_clip.set_position(position).set_duration(duration if duration else clip.duration)
        final_clip = CompositeVideoClip([clip, text_clip])
        if output_path is None:
            base, ext = os.path.splitext(video_path)
            output_path = f"{base}_with_text{ext}"
        final_clip.write_videofile(output_path, codec='libx264', audio_codec='aac')
        clip.close()
        text_clip.close()
        final_clip.close()
        return output_path

    def add_audio(self, video_path, audio_path, output_path, audio_start=0, video_audio_volume=0.5):
        video_clip = self.load_video(video_path)
        audio_clip = AudioFileClip(audio_path)
        if audio_start > 0 or audio_clip.duration > video_clip.duration:
            audio_clip = audio_clip.subclipped(audio_start, min(audio_clip.duration, video_clip.duration))
        final_audio = CompositeAudioClip([video_clip.audio.volumex(video_audio_volume), audio_clip])
        final_clip = video_clip.set_audio(final_audio)
        final_clip.write_videofile(output_path, codec='libx264', audio_codec='aac')
        video_clip.close()
        audio_clip.close()
        final_clip.close()
        return output_path

    def resize_video(self, video_path, width, height, output_path):
        clip = self.load_video(video_path)
        resized = clip.resized(width, height)
        resized.write_videofile(output_path, codec='libx264', audio_codec='aac')
        clip.close()
        resized.close()
        return output_path

    def get_video_info(self, video_path):
        clip = self.load_video(video_path)
        info = {
            'duration': clip.duration,
            'fps': clip.fps,
            'size': clip.size,
            'filename': os.path.basename(video_path)
        }
        clip.close()
        return info

    def extract_audio(self, video_path, output_path=None):
        if output_path is None:
            base, ext = os.path.splitext(video_path)
            output_path = f"{base}.mp3"
        clip = self.load_video(video_path)
        clip.audio.write_audiofile(output_path)
        clip.close()
        return output_path

    def adjust_speed(self, video_path, speed_factor, output_path):
        clip = self.load_video(video_path)
        adjusted = clip.with_speed_scaled(speed_factor)
        adjusted.write_videofile(output_path, codec='libx264', audio_codec='aac')
        clip.close()
        adjusted.close()
        return output_path
