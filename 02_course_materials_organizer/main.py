import argparse
from course_organizer.core import organize_files


def main():
    parser = argparse.ArgumentParser(description="课程资料整理器")

    parser.add_argument('--source', required=True, help='源目录路径')
    parser.add_argument('--target', required=True, help='目标目录路径')
    parser.add_argument('--dry-run', action='store_true', help='预览模式')
    parser.add_argument('--mode', choices=['copy', 'move'], default='copy', help='复制或移动')

    args = parser.parse_args()

    organize_files(
        source_dir=args.source,
        target_dir=args.target,
        dry_run=args.dry_run,
        mode=args.mode
    )


if __name__ == "__main__":
    main()