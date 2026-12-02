#!/usr/bin/env python
"""
╔══════════════════════════════════════════════════════════════╗
║                                                              ║
║                  🌐 BeastNPU Web Search Module              ║
║            Automatic internet search for LLM responses       ║
║                                                              ║
║  Features:                                                   ║
║    • Wikipedia search (factual info)                         ║
║    • DuckDuckGo search (web results)                         ║
║    • Automatic keyword detection                            ║
║    • Private (all searches from your machine)                ║
║                                                              ║
║  License: MIT                                               ║
║                                                              ║
╚══════════════════════════════════════════════════════════════╝
"""

import requests
from typing import Optional, List, Dict
import json

class WebSearcher:
    """Search the web for information"""
    
    def __init__(self):
        self.search_engines = {
            'google': 'https://www.google.com/search?q=',
            'duckduckgo': 'https://duckduckgo.com/?q=',
            'bing': 'https://www.bing.com/search?q='
        }
        self.timeout = 5
    
    def search_wikipedia(self, query: str) -> Optional[str]:
        """Search Wikipedia for information"""
        try:
            url = "https://en.wikipedia.org/w/api.php"
            params = {
                'action': 'query',
                'list': 'search',
                'srsearch': query,
                'format': 'json'
            }
            
            response = requests.get(url, params=params, timeout=self.timeout)
            if response.status_code == 200:
                data = response.json()
                results = data.get('query', {}).get('search', [])
                
                if results:
                    # Get first result
                    first_result = results[0]
                    snippet = first_result.get('snippet', '').replace('<span class="searchmatch">', '').replace('</span>', '')
                    return f"Wikipedia: {snippet}"
            
            return None
        except Exception as e:
            return None
    
    def search_news(self, query: str) -> Optional[str]:
        """Search for recent news (using NewsAPI or similar)"""
        try:
            # Using NewsAPI (requires free API key from newsapi.org)
            # For now, return generic message
            # In production, you'd use: 
            # api_key = "YOUR_NEWSAPI_KEY"
            # url = f"https://newsapi.org/v2/everything?q={query}&apiKey={api_key}"
            
            return f"[News search requires NewsAPI key - configure in web_search_module.py]"
        except Exception as e:
            return None
    
    def search_web_generic(self, query: str) -> Optional[str]:
        """Generic web search using DuckDuckGo (no key required)"""
        try:
            # DuckDuckGo instant answer API (no key needed)
            url = "https://api.duckduckgo.com/"
            params = {
                'q': query,
                'format': 'json',
                'no_redirect': 1
            }
            
            response = requests.get(url, params=params, timeout=self.timeout)
            if response.status_code == 200:
                data = response.json()
                
                # Try to get instant answer
                instant_answer = data.get('AbstractText', '')
                if instant_answer:
                    return f"Web: {instant_answer[:300]}"
                
                # Try related topics
                related = data.get('RelatedTopics', [])
                if related and len(related) > 0:
                    first_related = related[0]
                    if isinstance(first_related, dict):
                        text = first_related.get('Text', '')
                        if text:
                            return f"Web: {text[:300]}"
            
            return None
        except Exception as e:
            return None
    
    def search(self, query: str, source: str = 'auto') -> Optional[str]:
        """
        Search for information
        
        Args:
            query: What to search for
            source: 'wikipedia', 'news', 'generic', or 'auto'
        
        Returns:
            Search result or None
        """
        if not query or len(query.strip()) < 2:
            return None
        
        # Try different sources
        if source in ['auto', 'wikipedia']:
            result = self.search_wikipedia(query)
            if result:
                return result
        
        if source in ['auto', 'generic']:
            result = self.search_web_generic(query)
            if result:
                return result
        
        if source in ['auto', 'news']:
            result = self.search_news(query)
            if result:
                return result
        
        return None
    
    def should_search(self, query: str) -> bool:
        """Determine if we should search the web for this query"""
        
        # Keywords that suggest need for web search
        search_keywords = [
            'latest', 'recent', 'today', 'now', 'current',
            'news', 'today\'s', 'this year', 'today\'s',
            'what is', 'who is', 'when is', 'where is',
            'how to', 'how do', 'why', 'explain',
            'tell me about', 'information about',
            'search for', 'find', 'look up'
        ]
        
        query_lower = query.lower()
        
        # Check if query contains search keywords
        for keyword in search_keywords:
            if keyword in query_lower:
                return True
        
        # Check for question marks (likely a question)
        if '?' in query:
            return True
        
        return False
    
    def get_search_summary(self, query: str) -> Optional[str]:
        """Get a summary from web search, with error handling"""
        try:
            if self.should_search(query):
                return self.search(query, source='auto')
        except Exception as e:
            print(f"[Search error] {e}")
        
        return None


# Global searcher instance
web_searcher = WebSearcher()


def search_web(query: str) -> Optional[str]:
    """Public function to search web"""
    return web_searcher.get_search_summary(query)


def should_search(query: str) -> bool:
    """Public function to check if search is needed"""
    return web_searcher.should_search(query)
