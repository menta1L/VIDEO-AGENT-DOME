
import sys
import os
from core import VideoEditor


def print_menu():
    print("\n===== 视频剪辑Agent =====")
    print("1. 视频裁剪")
    print("2. 视频合并")
    print("3. 添加文字水印")
    print("4. 添加背景音乐")
    print("5. 调整视频大小")
    print("6. 查看视频信息")
    print("7. 提取音频")
    print("8. 调整播放速度")
    print("0. 退出")
    print("========================")


def main():
    editor = VideoEditor()
    input_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'input')
    output_dir = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'output')
    
    os.makedirs(input_dir, exist_ok=True)
    os.makedirs(output_dir, exist_ok=True)

    while True:
        print_menu()
        choice = input("请选择操作 (0-8): ")

        if choice == '0':
            print("感谢使用！")
            break

        elif choice == '1':
            video_path = input("请输入视频文件路径: ")
            if not os.path.exists(video_path):
                video_path = os.path.join(input_dir, os.path.basename(video_path))
                if not os.path.exists(video_path):
                    print("文件不存在！")
                    continue
            start = float(input("请输入开始时间(秒): "))
            end = float(input("请输入结束时间(秒): "))
            output = os.path.join(output_dir, f"trimmed_{os.path.basename(video_path)}")
            try:
                result = editor.trim_video(video_path, start, end, output)
                print(f"裁剪完成！文件保存为: {result}")
            except Exception as e:
                print(f"错误: {e}")

        elif choice == '2':
            num = int(input("请输入要合并的视频数量: "))
            paths = []
            for i in range(num):
                path = input(f"请输入第{i+1}个视频文件路径: ")
                if os.path.exists(path):
                    paths.append(path)
                else:
                    alt_path = os.path.join(input_dir, os.path.basename(path))
                    if os.path.exists(alt_path):
                        paths.append(alt_path)
                    else:
                        print(f"文件 {path} 不存在！")
                        break
            if len(paths) == num:
                output = os.path.join(output_dir, "merged_video.mp4")
                try:
                    result = editor.merge_videos(paths, output)
                    print(f"合并完成！文件保存为: {result}")
                except Exception as e:
                    print(f"错误: {e}")

        elif choice == '3':
            video_path = input("请输入视频文件路径: ")
            if not os.path.exists(video_path):
                video_path = os.path.join(input_dir, os.path.basename(video_path))
                if not os.path.exists(video_path):
                    print("文件不存在！")
                    continue
            text = input("请输入要添加的文字: ")
            output = os.path.join(output_dir, f"text_{os.path.basename(video_path)}")
            try:
                result = editor.add_text_overlay(video_path, text, output_path=output)
                print(f"添加文字完成！文件保存为: {result}")
            except Exception as e:
                print(f"错误: {e}")

        elif choice == '4':
            video_path = input("请输入视频文件路径: ")
            if not os.path.exists(video_path):
                video_path = os.path.join(input_dir, os.path.basename(video_path))
                if not os.path.exists(video_path):
                    print("文件不存在！")
                    continue
            audio_path = input("请输入音频文件路径: ")
            if not os.path.exists(audio_path):
                audio_path = os.path.join(input_dir, os.path.basename(audio_path))
                if not os.path.exists(audio_path):
                    print("音频文件不存在！")
                    continue
            output = os.path.join(output_dir, f"audio_{os.path.basename(video_path)}")
            try:
                result = editor.add_audio(video_path, audio_path, output)
                print(f"添加音频完成！文件保存为: {result}")
            except Exception as e:
                print(f"错误: {e}")

        elif choice == '5':
            video_path = input("请输入视频文件路径: ")
            if not os.path.exists(video_path):
                video_path = os.path.join(input_dir, os.path.basename(video_path))
                if not os.path.exists(video_path):
                    print("文件不存在！")
                    continue
            width = int(input("请输入宽度: "))
            height = int(input("请输入高度: "))
            output = os.path.join(output_dir, f"resized_{os.path.basename(video_path)}")
            try:
                result = editor.resize_video(video_path, width, height, output)
                print(f"调整大小完成！文件保存为: {result}")
            except Exception as e:
                print(f"错误: {e}")

        elif choice == '6':
            video_path = input("请输入视频文件路径: ")
            if not os.path.exists(video_path):
                video_path = os.path.join(input_dir, os.path.basename(video_path))
                if not os.path.exists(video_path):
                    print("文件不存在！")
                    continue
            try:
                info = editor.get_video_info(video_path)
                print("\n视频信息:")
                print(f"文件名: {info['filename']}")
                print(f"时长: {info['duration']:.2f} 秒")
                print(f"帧率: {info['fps']} fps")
                print(f"尺寸: {info['size'][0]} x {info['size'][1]}")
            except Exception as e:
                print(f"错误: {e}")

        elif choice == '7':
            video_path = input("请输入视频文件路径: ")
            if not os.path.exists(video_path):
                video_path = os.path.join(input_dir, os.path.basename(video_path))
                if not os.path.exists(video_path):
                    print("文件不存在！")
                    continue
            output = os.path.join(output_dir, f"extracted_audio.mp3")
            try:
                result = editor.extract_audio(video_path, output)
                print(f"音频提取完成！文件保存为: {result}")
            except Exception as e:
                print(f"错误: {e}")

        elif choice == '8':
            video_path = input("请输入视频文件路径: ")
            if not os.path.exists(video_path):
                video_path = os.path.join(input_dir, os.path.basename(video_path))
                if not os.path.exists(video_path):
                    print("文件不存在！")
                    continue
            speed = float(input("请输入速度倍数 (大于1加快，小于1减慢): "))
            output = os.path.join(output_dir, f"speed_{os.path.basename(video_path)}")
            try:
                result = editor.adjust_speed(video_path, speed, output)
                print(f"速度调整完成！文件保存为: {result}")
            except Exception as e:
                print(f"错误: {e}")

        else:
            print("无效的选择！请重新输入。")


if __name__ == "__main__":
    main()

