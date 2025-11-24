# video_pipeline/merge_utils.py
import subprocess

def merge_video_and_audio(
    video_path: str,
    audio_path: str,
    output_path: str,
) -> str:
    """
    video_path : 영상 파일 경로 (예: outputs/test_driving_matched.mp4)
    audio_path : mp3 파일 경로 (예: tts_outputs/reply_xxx.mp3)
    output_path: 최종 합성된 mp4 경로

    기존 영상에 있던 오디오는 버리고,
    mp3 오디오만 붙여서 최종 영상을 만든다.
    """

    cmd = [
        "ffmpeg",
        "-y",
        "-i", video_path,   # 입력 영상
        "-i", audio_path,   # 입력 오디오
        "-map", "0:v:0",    # 첫 번째 입력의 비디오 스트림만 사용
        "-map", "1:a:0",    # 두 번째 입력의 오디오 스트림만 사용 (mp3)
        "-c:v", "copy",     # 비디오는 다시 인코딩 안 함
        "-c:a", "aac",      # 오디오는 aac로 인코딩
        "-shortest",        # 둘 중 짧은 쪽 길이에 맞춰 자름
        output_path,
    ]

    print("[FFMPEG MERGE] ", " ".join(cmd))
    subprocess.run(cmd, check=True)

    return output_path
