# config.py
# 这里存放所有的静态配置和分类结构

# --- 核心数值 ---
SHARES_PER_HOUR = 12       # 1小时 = 12股
MINUTES_PER_SHARE = 5      # 5分钟 = 1股
TARGET_SAVINGS = 50000     # 目标存款
TARGET_WEIGHT = 68.0       # 目标体重

# --- 你的世界观结构 (Vector, Feeling, Spirit) ---
# 结构：大类 -> 子类 -> 具体项目列表
LIFE_SYSTEM = {
    "Vector (方向/生长)": {
        "4语言 (Language)": ["雅思 (IELTS)", "英语日常", "日语 (Japanese)", "韩语 (Korean)", "西语/俄语"],
        "5身体 (Body)": ["排球 (Volley)", "跑步 (Running)", "游泳 (Swimming)", "网球 (Tennis)", "体态/健美"],
        "2科研 (Research)": ["文献阅读", "代码 (R/Python)", "PPT制作", "学术讨论", "论文写作"],
        "6经济 (Economy)": ["兼职工作", "理财/记账", "省钱复盘"],
        "1旅游 (Travel)": ["攻略制作", "旅行执行", "照片整理"],
        "3工作 (Job)": ["常规工作", "实习"],
        "7政治/历史": ["个人政治", "国家政治", "历史阅读"]
    },
    "Feeling (感受/体验)": {
        "1厨艺 (Cooking)": ["做早餐 (Breakfast)", "粤菜学习", "川菜学习", "鲁菜学习", "正餐制作"],
        "2书影音 (Media)": ["读书 (Books)", "电影 (Movies)", "音乐 (Music)", "电视剧/综艺", "纪录片"],
        "3感情 (Relations)": ["陪伴家人", "好朋友聚会", "陪伴对象", "独处 (Self)"]
    },
    "Spirit (精神/定格)": {
        "1摄影 (Photo)": ["修图 (PS/LR)", "外出拍摄", "学习构图/光影"],
        "3围棋 (Go)": ["死活题", "定式学习", "对局 (野狐)"],
        "2书法 (Calligraphy)": ["临帖", "创作"]
    }
}

# --- 标语 ---
MOTTO = "好好吃饭，好好睡觉，好好生活"
THEME_2025 = "2025: 时间 (Time)"
THEME_2026 = "2026: 连接 (Connection)"