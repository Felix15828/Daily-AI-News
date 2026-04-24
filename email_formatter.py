#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Email Formatter: Generate beautiful HTML email
"""

import json
from datetime import datetime
from typing import Dict

class EmailFormatter:
    """Format aggregated news into HTML email"""
    
    def __init__(self):
        self.date = datetime.utcnow()
    
    def _escape_html(self, text: str) -> str:
        """Escape HTML special characters"""
        return (text
                .replace('&', '&amp;')
                .replace('<', '&lt;')
                .replace('>', '&gt;')
                .replace('"', '&quot;')
                .replace("'", '&#39;'))
    
    def _generate_news_item_html(self, index: int, news: Dict) -> str:
        """Generate HTML for a single news item"""
        title = self._escape_html(news.get('title', 'Untitled'))
        summary = self._escape_html(news.get('summary', ''))
        url = news.get('url', '#')
        source = news.get('source', 'Unknown')
        source_icon = news.get('source_icon', '📰')
        importance_score = news.get('importance_score', 50)
        
        # Generate star rating
        stars = int(importance_score / 20)
        star_display = '⭐' * stars
        
        return f"""
        <div style="border-left: 4px solid #007bff; padding: 12px; margin-bottom: 16px; background-color: #f8f9fa; border-radius: 4px;">
            <div style="margin-bottom: 8px;">
                <strong style="font-size: 16px;">[{index}] {star_display} 评分: {importance_score:.0f}/100</strong>
            </div>
            <div style="margin-bottom: 6px; color: #333;">
                <strong>{title}</strong>
            </div>
            <div style="margin-bottom: 6px; font-size: 12px; color: #666;">
                📌 <strong>来源:</strong> {source_icon} {source}
            </div>
            <div style="margin-bottom: 10px; font-size: 13px; color: #555; line-height: 1.5;">
                📝 <strong>摘要:</strong> {summary}
            </div>
            <div style="margin-bottom: 6px;">
                <a href="{url}" style="color: #007bff; text-decoration: none; font-weight: bold;">🔗 [阅读原文]</a>
            </div>
            <hr style="border: none; border-top: 1px solid #dee2e6; margin: 8px 0;">
        </div>
        """
    
    def format_email(self, aggregated_news: Dict) -> str:
        """Generate complete HTML email"""
        
        date_str = self.date.strftime('%Y年%m月%d日')
        
        # Build category sections
        category_html = ""
        global_index = 1
        
        for category in sorted(aggregated_news.get('categories', {}).keys()):
            news_list = aggregated_news['categories'][category]
            count = len(news_list)
            
            category_html += f"""
        <div style="margin-bottom: 24px;">
            <h2 style="color: #333; border-bottom: 2px solid #007bff; padding-bottom: 8px; margin-bottom: 16px; font-size: 18px;">
                {category} ({count}条)
            </h2>
            """
            
            for news in news_list:
                category_html += self._generate_news_item_html(global_index, news)
                global_index += 1
            
            category_html += """
        </div>
            """
        
        # Summary
        category_summary = "\n".join([
            f"├─ {cat}: {len(news_list)}条"
            for cat, news_list in sorted(aggregated_news.get('categories', {}).items())
        ])
        
        html = f"""<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>全球AI日报</title>
    <style>
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            line-height: 1.6;
            color: #333;
            background-color: #f5f5f5;
            margin: 0;
            padding: 20px;
        }}
        .container {{
            max-width: 800px;
            margin: 0 auto;
            background-color: #ffffff;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            padding: 30px;
        }}
        .header {{
            text-align: center;
            margin-bottom: 30px;
            border-bottom: 3px solid #007bff;
            padding-bottom: 20px;
        }}
        .header h1 {{
            color: #007bff;
            font-size: 28px;
            margin: 0 0 10px 0;
        }}
        .header p {{
            color: #666;
            margin: 0;
        }}
        .summary {{
            background-color: #e7f3ff;
            border-left: 4px solid #007bff;
            padding: 12px;
            margin-bottom: 20px;
            border-radius: 4px;
        }}
        .summary h3 {{
            margin-top: 0;
            color: #007bff;
        }}
        .summary p {{
            margin: 4px 0;
            font-size: 13px;
            color: #555;
        }}
        .footer {{
            text-align: center;
            margin-top: 30px;
            padding-top: 20px;
            border-top: 1px solid #dee2e6;
            font-size: 12px;
            color: #999;
        }}
        .footer a {{
            color: #007bff;
            text-decoration: none;
        }}
        a {{
            color: #007bff;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🌍 全球AI日报</h1>
            <p>{date_str}</p>
        </div>
        
        <div class="summary">
            <h3>📊 今日摘要</h3>
            {category_summary}
            <p><strong>总条数: {aggregated_news.get('total_count', 0)}条</strong></p>
        </div>
        
        <div class="content">
            {category_html}
        </div>
        
        <div class="footer">
            <p>✨ <strong>下次发送:</strong> 明天 09:00 北京时间</p>
            <p>💌 有任何建议或反馈？欢迎告诉我们！</p>
            <p>Made with ❤️ for the AI community | <a href="https://github.com/Felix15828/Daily-AI-News">GitHub</a></p>
        </div>
    </div>
</body>
</html>
"""
        
        return html


def main():
    """Main function"""
    try:
        # Load aggregated news
        with open('aggregated_news.json', 'r', encoding='utf-8') as f:
            aggregated_news = json.load(f)
        
        print(f"Loaded {aggregated_news.get('total_count', 0)} aggregated news items")
        
        # Format email
        formatter = EmailFormatter()
        html_content = formatter.format_email(aggregated_news)
        
        # Save HTML
        with open('email_content.html', 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print("Generated email_content.html")
        
    except Exception as e:
        print(f"Error in email formatting: {e}")
        raise


if __name__ == "__main__":
    main()
