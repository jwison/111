# 课程资料整理器

## 项目简介
自动将课程资料按类型分类整理。

## 使用方法
python main.py --source 源目录 --target 目标目录 [--dry-run] [--mode copy|move]

## 运行示例
### 预览模式
python main.py --source sample_materials --target organized_materials --dry-run

### 正式整理
python main.py --source sample_materials --target organized_materials

## 分类规则
- 关键词优先级：作业/练习/实验/任务 → homework
- 后缀分类：.pptx→slides, .py→code, .csv→data 等

## Python的作用
1. 自动化批量处理文件
2. 丰富的标准库 (pathlib, shutil, argparse)
3. 字典和函数让规则清晰可维护
4. 命令行参数支持灵活交互