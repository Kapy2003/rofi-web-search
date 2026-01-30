#!/usr/bin/env python3

import json
import re
import urllib.parse
import urllib.request
import sys
import os
import subprocess as sp
import html

# --- CONFIGURATION ---
# Change 'google' to 'duckduckgo' if preferred
SEARCH_ENGINE = 'google'
USER_AGENT = 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'

def get_suggestions(query):
    try:
        if SEARCH_ENGINE == 'google':
            # Using the 'firefox' client ID as it returns cleaner JSON
            url = f"https://suggestqueries.google.com/complete/search?client=firefox&q={urllib.parse.quote(query)}"
            headers = {'User-Agent': USER_AGENT}
            req = urllib.request.Request(url, headers=headers)
            with urllib.request.urlopen(req) as response:
                # Returns: ["query", ["sug1", "sug2", ...]]
                data = json.loads(response.read().decode('utf-8'))
                return data[1]
        else:
            # DuckDuckGo
            url = f"https://duckduckgo.com/ac/?q={urllib.parse.quote(query)}&type=list"
            req = urllib.request.Request(url, headers={'User-Agent': USER_AGENT})
            with urllib.request.urlopen(req) as response:
                return json.loads(response.read().decode('utf-8'))[1]
    except Exception:
        return []

def main():
    # Get the raw input from Rofi/CLI
    raw_input = ' '.join(sys.argv[1:]).strip()
    if not raw_input:
        print(f"Type something to search on {SEARCH_ENGINE.capitalize()}")
        print("End with '!' for suggestions")
        return

    # If it ends with !, show suggestions
    if raw_input.endswith('!'):
        query = raw_input.rstrip('!').strip()
        suggestions = get_suggestions(query)
        for s in suggestions:
            print(s)
    else:
        # Otherwise, open the browser
        if SEARCH_ENGINE == 'google':
            base_url = "https://www.google.com/search?q="
        else:
            base_url = "https://duckduckgo.com/?q="
            
        full_url = base_url + urllib.parse.quote_plus(raw_input)
        
        # We use 'nohup' and '&' logic inside a shell to ensure the browser 
        # doesn't close when the script finishes.
        sp.Popen(['xdg-open', full_url], stdout=sp.DEVNULL, stderr=sp.DEVNULL)

if __name__ == "__main__":
    main()
