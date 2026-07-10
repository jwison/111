# 关键词规则
KEYWORD_RULES = {
    "作业": "homework",
    "练习": "homework",
    "实验": "homework",
    "任务": "homework",
}

# 后缀规则
SUFFIX_RULES = {
    ".pptx": "slides",
    ".ppt": "slides",
    ".py": "code",
    ".ipynb": "code",
    ".csv": "data",
    ".xlsx": "data",
    ".pdf": "documents",
    ".doc": "documents",
    ".txt": "documents",
    ".md": "documents",
    ".png": "images",
    ".jpg": "images",
}


def get_target_folder(filename):
    for keyword, folder in KEYWORD_RULES.items():
        if keyword in filename:
            return folder

    import os
    name, ext = os.path.splitext(filename)
    ext = ext.lower()

    if ext in SUFFIX_RULES:
        return SUFFIX_RULES[ext]

    return "others"