# test_liveportrait.py
from video_pipeline.liveportrait_runner import run_liveportrait

if __name__ == "__main__":
    # ✅ 1) 실제로 쓰는 얼굴 이미지 경로로 바꿔둔 상태 (이미 네가 맞게 넣어둔 거 쓰면 됨)
    source_image = "assets/images/3528750086.png"  # 네가 쓰던 이미지 경로

    # ✅ 2) 방금 test_video_len.py로 만든 드라이빙 영상
    driving_video = "outputs/test_driving_matched.mp4"

    # ✅ 3) 결과 영상을 저장할 폴더
    output_dir = "outputs"

    run_liveportrait(
        source_image_path=source_image,
        driving_video_path=driving_video,
        output_dir=output_dir,
        extra_args=[],
    )

    print("LivePortrait 결과 영상이 폴더에 생성되었습니다 ->", output_dir)
