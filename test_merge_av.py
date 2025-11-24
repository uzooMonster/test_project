# test_merge_av.py
import os
from video_pipeline.merge_utils import merge_video_and_audio

TTS_DIR = "tts_outputs"

def find_latest_mp3():
    files = [f for f in os.listdir(TTS_DIR) if f.endswith(".mp3")]
    if not files:
        raise FileNotFoundError("tts_outputs 폴더에 mp3 파일이 없습니다.")
    files.sort()
    return os.path.join(TTS_DIR, files[-1])

if __name__ == "__main__":
    # 1) 가장 최근에 생성된 mp3 찾기 (아까 test_tts.py로 만든 거)
    audio_path = find_latest_mp3()
    print("사용할 mp3:", audio_path)

    # 2) 영상은 방금 만든 모나리자 드라이빙 영상 사용
    video_path = "outputs/3528750086--test_driving_matched.mp4"
    output_path = "outputs/final_talking_test.mp4"

    merge_video_and_audio(video_path, audio_path, output_path)

    print("최종 말하는 영상 생성 완료:", output_path)
