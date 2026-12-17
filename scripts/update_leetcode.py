import json
import re
import urllib.request
from pathlib import Path

query = """query userStats($username: String!) {
  matchedUser(username: $username) {
    submitStatsGlobal { acSubmissionNum { difficulty count } }
  }
}"""
payload = json.dumps({"query": query, "variables": {"username": "Mohit_Kumar_Rath"}}).encode()
request = urllib.request.Request("https://leetcode.com/graphql/", data=payload, headers={"Content-Type": "application/json", "User-Agent": "Mozilla/5.0", "Referer": "https://leetcode.com/"})
with urllib.request.urlopen(request, timeout=30) as response:
    data = json.load(response)
if data.get("errors"):
    raise RuntimeError("LeetCode returned GraphQL errors")
counts = {item["difficulty"]: item["count"] for item in data["data"]["matchedUser"]["submitStatsGlobal"]["acSubmissionNum"]}
assert all(type(counts[k]) is int and counts[k] >= 0 for k in ("All", "Easy", "Medium", "Hard"))
assert counts["All"] == sum(counts[k] for k in ("Easy", "Medium", "Hard"))
path = Path("README.md")
old = path.read_text(encoding="utf-8")
block = f"""<!-- LEETCODE:START -->
<table>
<tr><td align="center" colspan="3"><sub>LEETCODE · TOTAL SOLVED</sub><h1>{counts['All']}</h1></td></tr>
<tr><td align="center" width="33%"><b>{counts['Easy']}</b><br/>Easy</td><td align="center" width="33%"><b>{counts['Medium']}</b><br/>Medium</td><td align="center" width="33%"><b>{counts['Hard']}</b><br/>Hard</td></tr>
</table>
<!-- LEETCODE:END -->"""
new, n = re.subn(r"<!-- LEETCODE:START -->.*?<!-- LEETCODE:END -->", lambda _: block, old, flags=re.S)
if n != 1:
    raise RuntimeError("Expected exactly one LeetCode stats block")
if new != old:
    path.write_text(new, encoding="utf-8")
