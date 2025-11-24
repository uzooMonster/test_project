# video_pipeline/video_utils.py
import subprocess

def make_driving_video_for_audio(
    base_video_path: str,
    audio_duration: float,
    output_video_path: str,
) -> str:
    """
    base_video_path: 기본 드라이빙 영상 (짧은 루프용)
    audio_duration: 오디오 길이(초)
    output_video_path: 결과로 저장할 mp4 경로

    base_video를 무한 반복시키다가, audio_duration 길이만큼에서 잘라서 output으로 저장.
    """

    # ffmpeg:
    # -stream_loop -1 : 무한 반복
    # -t {duration}   : 지정한 길이까지만 출력
    cmd = [
        "ffmpeg",
        "-y",                    # 덮어쓰기
        "-stream_loop", "-1",    # 무한 반복
        "-i", base_video_path,   # 입력 영상
        "-t", str(audio_duration),
        "-c", "copy",            # 인코딩 다시 안 하고 복사 (빠름, 코덱 맞아야 함)
        output_video_path,
    ]

    print("[FFMPEG] ", " ".join(cmd))
    subprocess.run(cmd, check=True)

    return output_video_path
