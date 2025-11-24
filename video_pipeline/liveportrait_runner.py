# video_pipeline/liveportrait_runner.py
import subprocess
import sys
import os

def run_liveportrait(
    source_image_path: str,
    driving_video_path: str,
    output_dir: str,
    extra_args: list[str] | None = None,
) -> str:
    """
    LivePortrait의 inference.py를 서브프로세스로 호출해서
    source_image + driving_video를 가지고 얼굴 애니메이션 영상 생성.

    - source_image_path : 얼굴 이미지 경로
    - driving_video_path: 우리가 만든 드라이빙 영상 경로
    - output_dir        : 결과 영상이 저장될 폴더 (예: 'outputs')
    """

    if extra_args is None:
        extra_args = []

    # 현재 파이썬 실행기 (지금 쓰는 가상환경의 python)
    python_exe = sys.executable

    # 프로젝트 루트 기준으로 inference.py 경로 계산
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    inference_py = os.path.join(project_root, "inference.py")

    # output_dir이 없으면 미리 만들어두기
    os.makedirs(output_dir, exist_ok=True)

    cmd = [
        python_exe,
        inference_py,
        "--source", source_image_path,
        "--driving", driving_video_path,
        "--output-dir", output_dir,
    ] + extra_args

    print("[LivePortrait] ", " ".join(cmd))
    subprocess.run(cmd, check=True)

    return output_dir
