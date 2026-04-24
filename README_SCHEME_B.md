# 🌍 Global AI Daily News Report - Scheme B

**全球AI日报 - 方案B（精简版）**

自动采集全球AI新闻，每天09:00（北京时间）发送到你的邮箱。

```
📰 信息源      →  聚合排序  →  分类转换  →  HTML邮件  →  自动发送
ArXiv           去重        6个类别      美观排版      每天09:00
Nature          评分        中英文      移动友好
TechCrunch      排序        标题+摘要   QQ邮箱支持
MIT News        筛选        原文链接
X/Twitter       (20条)      热度指标
GitHub
```

---

## ✨ 特点

| 特性 | 说明 |
|------|------|
| **信息源** | 6个全球顶级新闻源 |
| **采集速度** | 实时采集 |
| **发送时间** | 每天09:00北京时间 |
| **日均条数** | 20条精选 |
| **排序方式** | 按重要程度排序 |
| **分类数** | 6个专业分类 |
| **邮件格式** | 彩色HTML |
| **支持邮箱** | QQ、Gmail、Outlook等 |
| **配置时间** | 15分钟 |

---

## 🚀 快速开始

### 1. 获取X Bearer Token（5分钟）

访问 https://developer.twitter.com/en/portal/dashboard：
- Create App → 选择Free计划
- Keys and tokens → 复制 Bearer Token

### 2. 添加GitHub Secrets（5分钟）

Settings → Secrets → 添加6个：
```
SENDER_EMAIL          53859255@qq.com
SENDER_PASSWORD       [QQ授权码16位]
RECIPIENT_EMAIL       53859255@qq.com
SMTP_SERVER          smtp.qq.com
SMTP_PORT            465
X_BEARER_TOKEN       [Bearer Token]
```

### 3. 启用Workflow（2分钟）

Actions → Global AI Daily News Report - Scheme B → Enable

### 4. 手动测试（1分钟）

Run workflow → 检查邮箱 ✅

---

## 📊 信息源详情

### 🎓 学术论文
- **ArXiv**: AI/ML/DL最新论文
- 采集：最近8篇
- 权重：25/100

### 🔬 权威期刊
- **Nature**: 科学突破性发现
- 采集：最新5篇
- 权重：24/100

### 💻 科技新闻
- **TechCrunch**: 产业新闻、融资
- 采集：最新5篇
- 权重：22/100

### 🏫 大学研究
- **MIT News**: 名校研究进展
- 采集：最新4篇
- 权重：23/100

### 🐦 实时讨论
- **X (Twitter)**: 科技大V评论
- 采集：已验证账户 (>10K粉)
- 权重：18/100

### ⭐ 开源项目
- **GitHub**: 热门AI/ML项目
- 采集：最新Trending 6个
- 权重：19/100

---

## 📂 文件结构

```
Daily-AI-News/
├── scheme_b_news_collector.py     # 采集所有源
├── news_aggregator.py              # 分类+排序+去重
├── email_formatter.py              # HTML邮件生成
├── email_sender.py                 # SMTP发送
├── requirements_scheme_b.txt       # Python依赖
├── .github/
│   └── workflows/
│       └── daily-news-scheme-b.yml # GitHub Actions
├── SCHEME_B_SETUP.md              # 配置指南
└── README_SCHEME_B.md             # 本文件
```

---

## 🎯 分类系统

日报会自动将新闻分为6个类别：

```
🤖 AI核心技术 (7条)
   - 深度学习、NLP、计算机视觉等

⚽ AI与体育 (3条)
   - AI在体育训练、分析中的应用

🎓 AI与教育 (3条)
   - AI在教学、学习系统中的应用

🦾 机器人 (3条)
   - 机器人技术、自动化

🧠 心理学/社会学 (2条)
   - AI与人类行为的研究

💡 其他创新应用 (2条)
   - 其他AI应用和创新
```

---

## 📧 邮件格式

每封邮件包含：

```
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
   🌍 全球AI日报 | 2026年04月24日
━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📊 今日摘要
├─ 总新闻数：20条
├─ AI核心：7条
├─ 体育应用：3条
...

🤖 AI核心技术 (7条)

[1] ⭐⭐⭐⭐⭐ 评分: 95/100
标题: 革命性AI模型突破NLP瓶颈
📌 来源: ArXiv
📝 摘要: 新型Transformer架构...
🔗 [阅读原文]

...

📈 数据洞察
• 最重要: 「...」
• 热门来源: ArXiv (5) | TechCrunch (3)

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━
下次发送: 明天09:00 北京时间
```

---

## ⚙️ 配置

### 修改发送时间

编辑 `.github/workflows/daily-news-scheme-b.yml`：

```yaml
schedule:
  - cron: '0 1 * * *'  # 01:00 UTC = 09:00 北京时间
```

**时间对照：**
- `0 1 * * *` → 09:00 北京时间
- `0 2 * * *` → 10:00 北京时间
- `0 10 * * *` → 18:00 北京时间

### 修改新闻数量

编辑 `news_aggregator.py`：

```python
# 改最后的参数
result = aggregator.process(news_list, total_count=30)  # 改成30条
```

### 修改分类关键词

编辑 `news_aggregator.py` 中的 `CATEGORIES`：

```python
CATEGORIES = {
    '🤖 AI核心技术': {
        'keywords': ['AI', 'machine learning', ...],  # 添加关键词
        'exclude': ['sport', ...],  # 排除关键词
    },
}
```

---

## 🔧 本地测试

```bash
# 安装依赖
pip install -r requirements_scheme_b.txt

# 1. 采集新闻
export X_BEARER_TOKEN="your_token"
python scheme_b_news_collector.py

# 2. 聚合和分类
python news_aggregator.py

# 3. 生成邮件
python email_formatter.py

# 4. 查看结果
cat email_content.html  # 在浏览器中打开
```

---

## 🐛 故障排查

### 邮件没收到？

1. **检查Secrets：**
   - Settings → Secrets → 确保6个都存在
   - 检查名字是否完全匹配

2. **检查QQ授权码：**
   - 确保是16位
   - 没有多余空格
   - 是否过期

3. **查看Actions日志：**
   - Actions → 最近运行 → 查看日志
   - 找到 "Send email" 步骤
   - 查看错误信息

4. **测试本地运行：**
   ```bash
   export SENDER_EMAIL="your@qq.com"
   export SENDER_PASSWORD="your_auth_code"
   export RECIPIENT_EMAIL="your@qq.com"
   export SMTP_SERVER="smtp.qq.com"
   export SMTP_PORT="465"
   python email_sender.py
   ```

### Secrets名字写错了？

1. Settings → Secrets
2. 找到错的Secret
3. 点击删除
4. 重新添加

### 想修改信息源？

编辑 `scheme_b_news_collector.py` 的 `collect_all_news()` 函数：

```python
sources = [
    ArxivSource(),
    NatureSource(),
    TechCrunchSource(),
    MITNewsSource(),
    GitHubSource(),
]

if bearer_token:
    sources.append(XSource(bearer_token))

# 添加新源或删除
```

---

## 📊 重要程度评分算法

每条新闻会根据以下维度评分（0-100）：

```
综合评分 = 
  + 来源权重 (20分)        [ArXiv/Nature > TechCrunch > X > GitHub]
  + 热度指标 (30分)        [转发/点赞/引用数]
  + 新鲜度   (20分)        [发布时间]
  + 相关性   (20分)        [关键词匹配]
  + 参与度   (10分)        [评论/讨论]
  = 总分     (100分)
```

新闻按总分从高到低排列。

---

## 📞 支持和反馈

- 📖 **详细配置指南**: 查看 `SCHEME_B_SETUP.md`
- 🐛 **报告问题**: 使用 GitHub Issues
- 💬 **功能建议**: 欢迎提交Issue或PR

---

## 📜 许可证

MIT License - 自由使用和修改

---

## 🌟 下一步

1. ✅ 完成配置（按 SCHEME_B_SETUP.md）
2. ✅ 运行测试（Run workflow）
3. ✅ 等待首份日报（明天09:00）
4. ✅ 根据需要自定义调整

**祝你有个充实的一天！** 🚀

---

### 相关文件

- `SCHEME_B_SETUP.md` - 详细配置步骤
- `.github/workflows/daily-news-scheme-b.yml` - GitHub Actions配置
- `scheme_b_news_collector.py` - 采集引擎代码
- `news_aggregator.py` - 聚合和排序代码
- `email_formatter.py` - 邮件生成代码
- `email_sender.py` - 邮件发送代码

---

**Made with ❤️ for the AI community**
