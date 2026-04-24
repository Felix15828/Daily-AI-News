#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Scheme B: Multi-Source AI News Collector
Sources: ArXiv, Nature, TechCrunch, MIT News, X (Twitter), GitHub Trending
"""

import os
import sys
import json
import logging
from datetime import datetime, timedelta
from typing import List, Dict, Tuple
import requests
from abc import ABC, abstractmethod

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


class NewsSource(ABC):
    """Abstract base class for news sources"""
    
    def __init__(self, name: str):
        self.name = name
        self.news = []
    
    @abstractmethod
    def fetch_news(self) -> List[Dict]:
        """Fetch news from source"""
        pass
    
    def get_all_news(self) -> List[Dict]:
        """Get all news with source metadata"""
        return self.fetch_news()


class ArxivSource(NewsSource):
    """ArXiv Paper Source - AI/ML/DL papers"""
    
    def __init__(self):
        super().__init__("ArXiv")
        self.base_url = "http://export.arxiv.org/api/query"
    
    def fetch_news(self) -> List[Dict]:
        """Fetch latest AI papers from ArXiv"""
        try:
            # Search for AI/ML papers from last 24 hours
            search_query = 'cat:cs.AI OR cat:cs.LG OR cat:cs.CL'
            params = {
                'search_query': search_query,
                'start': 0,
                'max_results': 8,
                'sortBy': 'submittedDate',
                'sortOrder': 'descending'
            }
            
            response = requests.get(self.base_url, params=params, timeout=10)
            response.raise_for_status()
            
            papers = []
            import xml.etree.ElementTree as ET
            root = ET.fromstring(response.content)
            
            ns = {'atom': 'http://www.w3.org/2005/Atom'}
            
            for entry in root.findall('atom:entry', ns):
                title = entry.find('atom:title', ns).text
                summary = entry.find('atom:summary', ns).text
                arxiv_id = entry.find('atom:id', ns).text.split('/abs/')[-1]
                published = entry.find('atom:published', ns).text
                
                authors = []
                for author in entry.findall('atom:author', ns):
                    authors.append(author.find('atom:name', ns).text)
                
                papers.append({
                    'title': title.replace('\n', ' ').strip(),
                    'summary': summary.replace('\n', ' ').strip()[:300],
                    'url': f'https://arxiv.org/abs/{arxiv_id}',
                    'source': 'ArXiv',
                    'source_icon': '📚',
                    'published': published,
                    'authors': authors[:3],  # First 3 authors
                    'importance_weight': 25,  # Higher weight for academic
                })
            
            logger.info(f"Fetched {len(papers)} papers from ArXiv")
            return papers
        
        except Exception as e:
            logger.error(f"Error fetching from ArXiv: {e}")
            return []


class NatureSource(NewsSource):
    """Nature News Source"""
    
    def __init__(self):
        super().__init__("Nature")
        self.base_url = "https://www.nature.com"
    
    def fetch_news(self) -> List[Dict]:
        """Fetch latest articles from Nature"""
        try:
            # Using Nature News RSS feed
            rss_url = "https://www.nature.com/nature/current_issue/rss"
            response = requests.get(rss_url, timeout=10)
            response.raise_for_status()
            
            articles = []
            import xml.etree.ElementTree as ET
            root = ET.fromstring(response.content)
            
            for item in root.findall('.//item')[:5]:
                title_elem = item.find('title')
                description_elem = item.find('description')
                link_elem = item.find('link')
                pub_date_elem = item.find('pubDate')
                
                if title_elem is not None and link_elem is not None:
                    title = title_elem.text or "Nature Article"
                    link = link_elem.text or ""
                    description = description_elem.text or "" if description_elem is not None else ""
                    pub_date = pub_date_elem.text or "" if pub_date_elem is not None else ""
                    
                    articles.append({
                        'title': title[:200],
                        'summary': description[:300],
                        'url': link,
                        'source': 'Nature',
                        'source_icon': '🔬',
                        'published': pub_date,
                        'importance_weight': 24,
                    })
            
            logger.info(f"Fetched {len(articles)} articles from Nature")
            return articles
        
        except Exception as e:
            logger.error(f"Error fetching from Nature: {e}")
            return []


class TechCrunchSource(NewsSource):
    """TechCrunch News Source"""
    
    def __init__(self):
        super().__init__("TechCrunch")
    
    def fetch_news(self) -> List[Dict]:
        """Fetch latest articles from TechCrunch"""
        try:
            # TechCrunch RSS feed
            rss_url = "https://techcrunch.com/feed/"
            response = requests.get(rss_url, timeout=10)
            response.raise_for_status()
            
            articles = []
            import xml.etree.ElementTree as ET
            root = ET.fromstring(response.content)
            
            for item in root.findall('.//item')[:5]:
                title_elem = item.find('title')
                description_elem = item.find('description')
                link_elem = item.find('link')
                
                if title_elem is not None and link_elem is not None:
                    title = title_elem.text or "TechCrunch Article"
                    link = link_elem.text or ""
                    
                    # Filter for AI-related content
                    if any(keyword in title.lower() for keyword in ['ai', 'machine learning', 'neural', 'deep learning', 'data', 'robot']):
                        description = description_elem.text or "" if description_elem is not None else ""
                        
                        # Remove HTML tags from description
                        import re
                        description = re.sub('<[^<]+?>', '', description)
                        
                        articles.append({
                            'title': title[:200],
                            'summary': description[:300],
                            'url': link,
                            'source': 'TechCrunch',
                            'source_icon': '💻',
                            'importance_weight': 22,
                        })
            
            logger.info(f"Fetched {len(articles)} articles from TechCrunch")
            return articles
        
        except Exception as e:
            logger.error(f"Error fetching from TechCrunch: {e}")
            return []


class MITNewsSource(NewsSource):
    """MIT News Source"""
    
    def __init__(self):
        super().__init__("MIT News")
    
    def fetch_news(self) -> List[Dict]:
        """Fetch latest from MIT News"""
        try:
            rss_url = "https://news.mit.edu/rss/feed.xml"
            response = requests.get(rss_url, timeout=10)
            response.raise_for_status()
            
            articles = []
            import xml.etree.ElementTree as ET
            root = ET.fromstring(response.content)
            
            for item in root.findall('.//item')[:4]:
                title_elem = item.find('title')
                description_elem = item.find('description')
                link_elem = item.find('link')
                
                if title_elem is not None and link_elem is not None:
                    title = title_elem.text or "MIT News"
                    link = link_elem.text or ""
                    
                    if any(keyword in title.lower() for keyword in ['ai', 'machine learning', 'robot', 'neural', 'data']):
                        description = description_elem.text or "" if description_elem is not None else ""
                        
                        articles.append({
                            'title': title[:200],
                            'summary': description[:300],
                            'url': link,
                            'source': 'MIT News',
                            'source_icon': '🏫',
                            'importance_weight': 23,
                        })
            
            logger.info(f"Fetched {len(articles)} articles from MIT News")
            return articles
        
        except Exception as e:
            logger.error(f"Error fetching from MIT News: {e}")
            return []


class XSource(NewsSource):
    """X (Twitter) Source for real-time AI discussions"""
    
    def __init__(self, bearer_token: str):
        super().__init__("X (Twitter)")
        self.bearer_token = bearer_token
        self.base_url = "https://api.twitter.com/2/tweets/search/recent"
    
    def _get_headers(self):
        return {
            "Authorization": f"Bearer {self.bearer_token}",
            "User-Agent": "AINewsBot/1.0"
        }
    
    def fetch_news(self) -> List[Dict]:
        """Fetch trending AI discussions from X"""
        try:
            if not self.bearer_token:
                logger.warning("X Bearer token not provided, skipping X source")
                return []
            
            # Search for AI-related tweets
            search_queries = [
                "#AI -is:retweet lang:en",
                "#MachineLearning -is:retweet lang:en",
                "#ArtificialIntelligence -is:retweet lang:en"
            ]
            
            tweets = []
            
            for query in search_queries:
                params = {
                    'query': query,
                    'max_results': 20,
                    'tweet.fields': 'created_at,public_metrics,author_id',
                    'expansions': 'author_id',
                    'user.fields': 'verified,public_metrics',
                }
                
                response = requests.get(
                    self.base_url,
                    headers=self._get_headers(),
                    params=params,
                    timeout=10
                )
                
                if response.status_code == 200:
                    data = response.json()
                    
                    if 'data' in data:
                        users = {u['id']: u for u in data.get('includes', {}).get('users', [])}
                        
                        for tweet in data['data'][:5]:  # Top 5 per query
                            author_id = tweet.get('author_id')
                            author = users.get(author_id, {})
                            
                            # Filter by author verification or followers
                            author_followers = author.get('public_metrics', {}).get('followers_count', 0)
                            is_verified = author.get('verified', False)
                            
                            if is_verified or author_followers > 10000:
                                tweets.append({
                                    'title': f"{author.get('username', 'User')}: {tweet['text'][:150]}",
                                    'summary': tweet['text'][:300],
                                    'url': f"https://x.com/{author.get('username', '')}/status/{tweet['id']}",
                                    'source': 'X',
                                    'source_icon': '🐦',
                                    'published': tweet.get('created_at'),
                                    'engagement': tweet.get('public_metrics', {}).get('like_count', 0) + 
                                                 tweet.get('public_metrics', {}).get('retweet_count', 0),
                                    'importance_weight': 18,
                                })
                else:
                    logger.warning(f"X API response status: {response.status_code}")
            
            logger.info(f"Fetched {len(tweets)} tweets from X")
            return tweets
        
        except Exception as e:
            logger.error(f"Error fetching from X: {e}")
            return []


class GitHubSource(NewsSource):
    """GitHub Trending Source for AI projects"""
    
    def __init__(self):
        super().__init__("GitHub")
    
    def fetch_news(self) -> List[Dict]:
        """Fetch trending AI repositories from GitHub"""
        try:
            # GitHub trending for AI/ML
            url = "https://api.github.com/search/repositories"
            params = {
                'q': 'stars:>1000 language:python topic:artificial-intelligence OR topic:machine-learning created:>2026-04-17',
                'sort': 'stars',
                'order': 'desc',
                'per_page': 10
            }
            
            response = requests.get(url, params=params, timeout=10)
            response.raise_for_status()
            
            projects = []
            data = response.json()
            
            for repo in data.get('items', [])[:6]:
                projects.append({
                    'title': f"{repo['full_name']}: {repo['description'] or 'AI/ML Project'}",
                    'summary': repo.get('description', 'Popular AI/ML project')[:300] or "AI Project",
                    'url': repo['html_url'],
                    'source': 'GitHub',
                    'source_icon': '⭐',
                    'stars': repo['stargazers_count'],
                    'language': repo.get('language', 'Unknown'),
                    'importance_weight': 19,
                })
            
            logger.info(f"Fetched {len(projects)} trending projects from GitHub")
            return projects
        
        except Exception as e:
            logger.error(f"Error fetching from GitHub: {e}")
            return []


def collect_all_news(bearer_token: str = None) -> List[Dict]:
    """Collect news from all sources"""
    
    logger.info("Starting news collection from all sources...")
    
    sources = [
        ArxivSource(),
        NatureSource(),
        TechCrunchSource(),
        MITNewsSource(),
        GitHubSource(),
    ]
    
    if bearer_token:
        sources.append(XSource(bearer_token))
    
    all_news = []
    
    for source in sources:
        try:
            news = source.fetch_news()
            all_news.extend(news)
            logger.info(f"Collected {len(news)} items from {source.name}")
        except Exception as e:
            logger.error(f"Error collecting from {source.name}: {e}")
    
    logger.info(f"Total news collected: {len(all_news)}")
    return all_news


if __name__ == "__main__":
    # Get bearer token from environment
    bearer_token = os.getenv('X_BEARER_TOKEN', '')
    
    # Collect news
    news = collect_all_news(bearer_token)
    
    # Save to file
    with open('collected_news.json', 'w', encoding='utf-8') as f:
        json.dump(news, f, ensure_ascii=False, indent=2)
    
    print(f"Collected {len(news)} news items")
