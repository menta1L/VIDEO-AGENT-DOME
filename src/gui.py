
import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import threading
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))
try:
    from src.core import VideoEditor
except ImportError:
    from core import VideoEditor


class VideoEditorGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("视频剪辑工具")
        self.root.geometry("900x700")
        self.root.configure(bg="#f0f0f0")
        
        self.editor = VideoEditor()
        self.setup_ui()
        
    def setup_ui(self):
        title_label = tk.Label(self.root, text="🎬 视频剪辑工具", font=("微软雅黑", 20, "bold"), bg="#2c3e50", fg="white", pady=15)
        title_label.pack(fill=tk.X)
        
        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        
        left_frame = tk.Frame(main_frame, bg="white", relief=tk.RAISED, bd=2)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)
        
        btn_config = {"font": ("微软雅黑", 11), "width": 20, "height": 2, "cursor": "hand2"}
        
        tk.Button(left_frame, text="📂 打开视频文件", command=self.open_video, bg="#3498db", fg="white", **btn_config).pack(pady=8)
        tk.Button(left_frame, text="✂️ 裁剪视频", command=self.trim_video, bg="#e74c3c", fg="white", **btn_config).pack(pady=8)
        tk.Button(left_frame, text="🔗 合并视频", command=self.merge_videos, bg="#9b59b6", fg="white", **btn_config).pack(pady=8)
        tk.Button(left_frame, text="📝 添加文字水印", command=self.add_text, bg="#1abc9c", fg="white", **btn_config).pack(pady=8)
        tk.Button(left_frame, text="🎵 添加背景音乐", command=self.add_audio, bg="#f39c12", fg="white", **btn_config).pack(pady=8)
        tk.Button(left_frame, text="📐 调整视频大小", command=self.resize_video, bg="#27ae60", fg="white", **btn_config).pack(pady=8)
        tk.Button(left_frame, text="📋 查看视频信息", command=self.show_info, bg="#34495e", fg="white", **btn_config).pack(pady=8)
        tk.Button(left_frame, text="🎧 提取音频", command=self.extract_audio, bg="#e67e22", fg="white", **btn_config).pack(pady=8)
        tk.Button(left_frame, text="⏱️ 调整播放速度", command=self.adjust_speed, bg="#16a085", fg="white", **btn_config).pack(pady=8)
        
        right_frame = tk.Frame(main_frame, bg="white", relief=tk.RAISED, bd=2, width=400)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, padx=(15, 0))
        right_frame.pack_propagate(False)
        
        tk.Label(right_frame, text="📋 操作日志", font=("微软雅黑", 12, "bold"), bg="#34495e", fg="white", pady=8).pack(fill=tk.X)
        
        self.log_text = scrolledtext.ScrolledText(right_frame, font=("Consolas", 9), bg="#ecf0f1", wrap=tk.WORD)
        self.log_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        self.current_video = None
        self.info_text = tk.Text(right_frame, font=("微软雅黑", 9), height=6, bg="#e8f4f8")
        self.info_text.pack(fill=tk.X, padx=10, pady=(0, 10))
        
        self.log("欢迎使用视频剪辑工具！")
        self.log("请先打开视频文件开始操作")
        
    def log(self, message):
        self.log_text.insert(tk.END, f"➤ {message}\n")
        self.log_text.see(tk.END)
        self.root.update()
        
    def open_video(self):
        path = filedialog.askopenfilename(title="选择视频文件", filetypes=[("视频文件", "*.mp4 *.avi *.mov *.mkv *.wmv"), ("所有文件", "*.*")])
        if path:
            self.current_video = path
            self.log(f"已打开: {os.path.basename(path)}")
            try:
                info = self.editor.get_video_info(path)
                self.info_text.delete("1.0", tk.END)
                self.info_text.insert(tk.END, f"文件名: {info['filename']}\n时长: {info['duration']:.2f}秒\n帧率: {info['fps']} fps\n尺寸: {info['size'][0]}x{info['size'][1]}")
                self.log("视频信息已加载")
            except Exception as e:
                self.log(f"加载失败: {str(e)}")
                
    def process_in_thread(self, func, *args):
        def worker():
            try:
                result = func(*args)
                self.log("✅ 操作完成！")
                self.root.after(0, lambda r=result: messagebox.showinfo("成功", f"文件已保存到:\n{r}"))
            except Exception as e:
                error_msg = str(e)
                self.log(f"❌ 错误: {error_msg}")
                self.root.after(0, lambda err=error_msg: messagebox.showerror("错误", err))
        threading.Thread(target=worker, daemon=True).start()
        
    def trim_video(self):
        if not self.current_video:
            messagebox.showwarning("提示", "请先打开视频文件")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("裁剪视频")
        dialog.geometry("400x200")
        dialog.transient(self.root)
        
        tk.Label(dialog, text="开始时间(秒):", font=("微软雅黑", 10)).grid(row=0, column=0, padx=10, pady=10, sticky=tk.W)
        start_entry = tk.Entry(dialog, width=15)
        start_entry.grid(row=0, column=1, pady=10)
        
        tk.Label(dialog, text="结束时间(秒):", font=("微软雅黑", 10)).grid(row=1, column=0, padx=10, pady=10, sticky=tk.W)
        end_entry = tk.Entry(dialog, width=15)
        end_entry.grid(row=1, column=1, pady=10)
        
        def do_trim():
            try:
                start = float(start_entry.get())
                end = float(end_entry.get())
                base, ext = os.path.splitext(self.current_video)
                output = f"{base}_trimmed{ext}"
                self.log(f"开始裁剪: {start}s - {end}s")
                self.process_in_thread(self.editor.trim_video, self.current_video, start, end, output)
                dialog.destroy()
            except ValueError:
                messagebox.showerror("错误", "请输入有效的数字")
        
        tk.Button(dialog, text="开始裁剪", command=do_trim, bg="#27ae60", fg="white", font=("微软雅黑", 10), width=15).grid(row=2, column=0, columnspan=2, pady=20)
        
    def merge_videos(self):
        paths = filedialog.askopenfilenames(title="选择多个视频文件", filetypes=[("视频文件", "*.mp4 *.avi *.mov *.mkv *.wmv"), ("所有文件", "*.*")])
        if len(paths) < 2:
            if paths:
                messagebox.showwarning("提示", "请至少选择2个视频文件进行合并")
            return
        
        output = filedialog.asksaveasfilename(title="保存合并后的视频", defaultextension=".mp4", filetypes=[("MP4文件", "*.mp4"), ("所有文件", "*.*")])
        if output:
            self.log(f"开始合并 {len(paths)} 个视频...")
            self.process_in_thread(self.editor.merge_videos, list(paths), output)
            
    def add_text(self):
        if not self.current_video:
            messagebox.showwarning("提示", "请先打开视频文件")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("添加文字水印")
        dialog.geometry("400x250")
        dialog.transient(self.root)
        
        tk.Label(dialog, text="文字内容:", font=("微软雅黑", 10)).grid(row=0, column=0, padx=10, pady=10, sticky=tk.W)
        text_entry = tk.Entry(dialog, width=30)
        text_entry.grid(row=0, column=1, pady=10)
        
        tk.Label(dialog, text="字体大小:", font=("微软雅黑", 10)).grid(row=1, column=0, padx=10, pady=10, sticky=tk.W)
        size_entry = tk.Entry(dialog, width=15)
        size_entry.insert(0, "70")
        size_entry.grid(row=1, column=1, pady=10, sticky=tk.W)
        
        def do_add_text():
            text = text_entry.get()
            if not text:
                messagebox.showerror("错误", "请输入文字内容")
                return
            try:
                size = int(size_entry.get())
                base, ext = os.path.splitext(self.current_video)
                output = f"{base}_with_text{ext}"
                self.log(f"添加文字: {text}")
                self.process_in_thread(self.editor.add_text_overlay, self.current_video, text, output_path=output, fontsize=size)
                dialog.destroy()
            except ValueError:
                messagebox.showerror("错误", "请输入有效的字体大小")
        
        tk.Button(dialog, text="添加文字", command=do_add_text, bg="#1abc9c", fg="white", font=("微软雅黑", 10), width=15).grid(row=2, column=0, columnspan=2, pady=20)
        
    def add_audio(self):
        if not self.current_video:
            messagebox.showwarning("提示", "请先打开视频文件")
            return
        
        audio_path = filedialog.askopenfilename(title="选择音频文件", filetypes=[("音频文件", "*.mp3 *.wav *.aac *.m4a"), ("所有文件", "*.*")])
        if not audio_path:
            return
            
        output = filedialog.asksaveasfilename(title="保存带音频的视频", defaultextension=".mp4", filetypes=[("MP4文件", "*.mp4"), ("所有文件", "*.*")])
        if output:
            self.log("添加背景音乐...")
            self.process_in_thread(self.editor.add_audio, self.current_video, audio_path, output)
            
    def resize_video(self):
        if not self.current_video:
            messagebox.showwarning("提示", "请先打开视频文件")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("调整视频大小")
        dialog.geometry("400x200")
        dialog.transient(self.root)
        
        tk.Label(dialog, text="宽度:", font=("微软雅黑", 10)).grid(row=0, column=0, padx=10, pady=10, sticky=tk.W)
        width_entry = tk.Entry(dialog, width=15)
        width_entry.grid(row=0, column=1, pady=10, sticky=tk.W)
        
        tk.Label(dialog, text="高度:", font=("微软雅黑", 10)).grid(row=1, column=0, padx=10, pady=10, sticky=tk.W)
        height_entry = tk.Entry(dialog, width=15)
        height_entry.grid(row=1, column=1, pady=10, sticky=tk.W)
        
        def do_resize():
            try:
                width = int(width_entry.get())
                height = int(height_entry.get())
                base, ext = os.path.splitext(self.current_video)
                output = f"{base}_resized{ext}"
                self.log(f"调整大小: {width}x{height}")
                self.process_in_thread(self.editor.resize_video, self.current_video, width, height, output)
                dialog.destroy()
            except ValueError:
                messagebox.showerror("错误", "请输入有效的数字")
        
        tk.Button(dialog, text="调整大小", command=do_resize, bg="#27ae60", fg="white", font=("微软雅黑", 10), width=15).grid(row=2, column=0, columnspan=2, pady=20)
        
    def show_info(self):
        if not self.current_video:
            messagebox.showwarning("提示", "请先打开视频文件")
            return
        
        info = self.editor.get_video_info(self.current_video)
        info_window = tk.Toplevel(self.root)
        info_window.title("视频信息")
        info_window.geometry("400x300")
        
        info_text = tk.Text(info_window, font=("微软雅黑", 11))
        info_text.pack(fill=tk.BOTH, expand=True, padx=20, pady=20)
        info_text.insert(tk.END, f"📁 文件名: {info['filename']}\n\n⏱️ 时长: {info['duration']:.2f} 秒\n\n🎬 帧率: {info['fps']} fps\n\n📐 尺寸: {info['size'][0]} x {info['size'][1]} 像素")
        
    def extract_audio(self):
        if not self.current_video:
            messagebox.showwarning("提示", "请先打开视频文件")
            return
        
        output = filedialog.asksaveasfilename(title="保存音频文件", defaultextension=".mp3", filetypes=[("MP3文件", "*.mp3"), ("所有文件", "*.*")])
        if output:
            self.log("提取音频...")
            self.process_in_thread(self.editor.extract_audio, self.current_video, output)
            
    def adjust_speed(self):
        if not self.current_video:
            messagebox.showwarning("提示", "请先打开视频文件")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("调整播放速度")
        dialog.geometry("400x150")
        dialog.transient(self.root)
        
        tk.Label(dialog, text="速度倍数 (0.5=慢放, 2=快进):", font=("微软雅黑", 10)).grid(row=0, column=0, padx=10, pady=20, sticky=tk.W)
        speed_entry = tk.Entry(dialog, width=15)
        speed_entry.insert(0, "1.0")
        speed_entry.grid(row=0, column=1, pady=20, sticky=tk.W)
        
        def do_adjust():
            try:
                speed = float(speed_entry.get())
                if speed <= 0:
                    messagebox.showerror("错误", "速度必须大于0")
                    return
                base, ext = os.path.splitext(self.current_video)
                output = f"{base}_speed{speed}{ext}"
                self.log(f"调整速度: {speed}x")
                self.process_in_thread(self.editor.adjust_speed, self.current_video, speed, output)
                dialog.destroy()
            except ValueError:
                messagebox.showerror("错误", "请输入有效的数字")
        
        tk.Button(dialog, text="调整速度", command=do_adjust, bg="#16a085", fg="white", font=("微软雅黑", 10), width=15).pack(pady=20)


if __name__ == "__main__":
    root = tk.Tk()
    app = VideoEditorGUI(root)
    root.mainloop()
