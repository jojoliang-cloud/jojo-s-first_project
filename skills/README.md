# 教育社会学学习助理 Skills

## 📁 目录结构

```
skills/
├── README.md          # 本文件
├── essay/
│   └── SKILL.md      # 日语小论文助手
├── study/
│   └── SKILL.md      # 课堂学习助理
└── paper/
    └── SKILL.md      # 论文阅读助手
```

## 🎯 三个核心 Skills

### 1. Essay Skill（日语小论文助手）
**触发方式**：
- "写一篇日语小论文"
- "日本語で小論文を書いて"
- 提供日语论文题目

**功能**：
- 撰写800-1000字学术日语小论文
- 使用教育社会学专业术语
- 引用真实研究者和数据
- 符合日本大学作业规范

---

### 2. Study Skill（课堂学习助理）
**触发方式**：
- "总结这个课件"
- "分析这个作业"
- "制定学习/复习计划"

**功能**：
- 课堂资料结构化总结
- 作业优缺点分析
- 学习大纲与复习规划
- 考点标注

---

### 3. Paper Skill（论文阅读助手）
**触发方式**：
- "分析这篇论文"
- "做阅读笔记"
- 上传学术PDF文件

**功能**：
- 论文结构整理
- 核心内容提取
- 专业术语解释
- 批判性评价

---

## 🔧 技术说明

### Skill 文件格式
每个 skill 必须包含：
1. **YAML Frontmatter**（元数据）
   ```yaml
   ---
   name: skill-name
   description: 触发条件描述
   version: 1.0.0
   ---
   ```

2. **Markdown 正文**（功能说明）
   - 功能定位
   - 使用触发条件
   - 工作流程
   - 输出格式
   - 使用示例

### 目录结构要求
```
skills/
└── skill-name/           # 文件夹名=skill名称
    └── SKILL.md          # 必需，首字母大写
```

### Plugin 配置
在项目根目录的 `.claude-plugin/plugin.json` 中注册：
```json
{
  "skills": [
    "skills/essay",
    "skills/study",
    "skills/paper"
  ]
}
```

---

## ✅ 使用验证

验证 skills 是否正确加载：
1. 在 Claude Code 中输入触发短语
2. 系统应自动识别并调用对应 skill
3. 如果需要手动调用：`/essay`, `/study`, `/paper`

---

## 🛠️ 故障排除

### Skill 未被识别？
检查：
- [ ] 文件路径是否正确（`skills/xxx/SKILL.md`）
- [ ] YAML frontmatter 格式是否正确
- [ ] `description` 字段是否包含触发条件
- [ ] `.claude-plugin/plugin.json` 是否正确配置

### 调用失败？
- 尝试更明确的触发短语
- 查看 `description` 字段中的示例用语
- 使用斜杠命令：`/skill-name`

---

## 📝 维护日志

- **2026-02-06**：重构 skills 为标准格式
  - 创建独立目录结构
  - 添加 YAML frontmatter
  - 完善 description 触发条件
  - 创建 plugin.json 配置文件
