from pydub import AudioSegment

def get_audio_duration(audio_path: str) -> float:
    """
    gTTS나 mp3/wav 모든 파일에서 안전하게 길이 가져오기
    """
    audio = AudioSegment.from_file(audio_path)
    return round(len(audio) / 1000, 3)  # ms → sec
