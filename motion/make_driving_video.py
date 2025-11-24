# motion/make_driving_video.py

import numpy as np
import cv2
from pydub import AudioSegment


def generate_basic_driving_video(audio_path: str, output_path: str, fps: int = 30):
    # 1) 오디오 읽기
    audio = AudioSegment.from_mp3(audio_path)
    duration = audio.duration_seconds
    frames = int(duration * fps)

    width, height = 512, 512  # LivePortrait default size

    # 2) 프레임 생성
    # 아주 단순한 "흔들리는 패턴"으로 자연스러운 움직임을 줌
    fourcc = cv2.VideoWriter_fourcc(*"mp4v")
    video = cv2.VideoWriter(output_path, fourcc, fps, (width, height))

    for i in range(frames):
        # 입 움직임을 랜덤하지만 부드럽게
        val = np.sin(i * 0.2) * 0.3 + 0.5

        frame = np.zeros((height, width, 3), dtype=np.uint8)
        frame[:] = int(val * 255)

        video.write(frame)

    video.release()
    print("[DRIVING] 생성 완료:", output_path)
