import os
import shutil
from pathlib import Path
from .rules import get_target_folder


def organize_files(source_dir, target_dir, dry_run=False, mode='copy'):
    source_path = Path(source_dir)
    target_path = Path(target_dir)

    if not source_path.exists():
        print(f"错误：源目录 {source_dir} 不存在")
        return []

    organized_files = []

    for file_path in source_path.iterdir():
        if file_path.is_file():
            filename = file_path.name
            folder_name = get_target_folder(filename)

            dest_folder = target_path / folder_name
            dest_file = dest_folder / filename

            organized_files.append({
                'source': str(file_path),
                'target': str(dest_file),
                'folder': folder_name,
                'filename': filename
            })

            if dry_run:
                print(f"[预览] {filename} -> {folder_name}/")
            else:
                dest_folder.mkdir(parents=True, exist_ok=True)

                counter = 1
                original_dest = dest_file
                while dest_file.exists():
                    stem = original_dest.stem
                    suffix = original_dest.suffix
                    new_name = f"{stem}_{counter}{suffix}"
                    dest_file = dest_folder / new_name
                    counter += 1

                if mode == 'copy':
                    shutil.copy2(file_path, dest_file)
                    print(f"[复制] {filename} -> {folder_name}/{dest_file.name}")
                elif mode == 'move':
                    shutil.move(str(file_path), str(dest_file))
                    print(f"[移动] {filename} -> {folder_name}/{dest_file.name}")

    if not dry_run:
        generate_report(target_path, organized_files, mode)

    return organized_files


def generate_report(target_dir, organized_files, mode):
    report_path = target_dir / "整理报告.txt"

    with open(report_path, 'w', encoding='utf-8') as f:
        f.write("=" * 50 + "\n")
        f.write("课程资料整理报告\n")
        f.write("=" * 50 + "\n\n")

        f.write(f"操作模式：{'复制' if mode == 'copy' else '移动'}\n")
        f.write(f"整理文件总数：{len(organized_files)} 个\n\n")

        folder_count = {}
        for item in organized_files:
            folder = item['folder']
            folder_count[folder] = folder_count.get(folder, 0) + 1

        f.write("各类文件统计：\n")
        for folder, count in folder_count.items():
            f.write(f"  {folder}: {count} 个\n")
        f.write("\n")

        f.write("文件详情：\n")
        for item in organized_files:
            f.write(f"  {item['filename']}\n")
            f.write(f"    来源: {item['source']}\n")
            f.write(f"    去向: {item['target']}\n")

        f.write("\n" + "=" * 50 + "\n")
        f.write("整理完成！")

    print(f"\n✅ 报告已生成：{report_path}")