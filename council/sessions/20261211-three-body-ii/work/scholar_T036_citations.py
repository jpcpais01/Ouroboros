"""SCHOLAR, stand-behind round (written when the transcript had 35 turns).
Bibliographic check of the write-up's reference list against Crossref and the arXiv API.
Usage: python3 scholar_T036_citations.py scholar_T036_citation_queries.txt > scholar_T036_citations.out
Each query line is sent to api.crossref.org (query.bibliographic); the two best hits are printed with
DOI, title, authors, journal, volume, issue, pages, date.  Then the arXiv identifiers of the reference
list are resolved through export.arxiv.org.  Network needed; no personal data is sent."""
import sys, json, re, time, urllib.parse, subprocess

def curl(url):
    return subprocess.run(["curl", "-sS", "-m", "45", "-H", "User-Agent: citation-check/1.0", url],
                          capture_output=True, text=True).stdout

def crossref(s, rows=2):
    url = ("https://api.crossref.org/works?query.bibliographic=" + urllib.parse.quote(s) +
           f"&rows={rows}&select=DOI,title,author,container-title,volume,issue,page,issued,article-number")
    for attempt in range(3):
        try:
            d = json.loads(curl(url))
            break
        except Exception:
            time.sleep(2)
    else:
        print("   NO ANSWER (3 attempts)"); return
    for it in d["message"]["items"]:
        print("  ", it.get("DOI"), "|", (it.get("title") or ["?"])[0][:150], "|",
              ",".join(a.get("family", "?") for a in it.get("author", [])), "|",
              (it.get("container-title") or ["?"])[0], "| vol", it.get("volume"), "| iss", it.get("issue"),
              "| pp", it.get("page"), "| art", it.get("article-number"), "|", it.get("issued", {}).get("date-parts"))

ARXIV = ("math-ph/0404056,1710.04834,1901.00115,2002.03496,1710.09960,1705.09173,1805.02018,2109.12022,"
         "2012.10759,2406.17564,1109.1089,1709.04775,1507.08096,1705.03728,1604.08358,1506.05648,1111.5378,"
         "1105.3235,math/0304404,math/0304449,dg-ga/9510005,math/0110300,math/0601269,1311.2247,math/9902098,"
         "1006.1532,2211.02512,2407.09800,2610.16107,2610.13100,2609.35632,math/0011268,1705.00527,"
         "math/0504283,2510.22802,2609.01585,2610.31872")

def arxiv():
    s = curl("https://export.arxiv.org/api/query?id_list=" + ARXIV + "&max_results=60")
    for e in re.findall(r"<entry>(.*?)</entry>", s, re.S):
        i = re.search(r"<id>(.*?)</id>", e).group(1).split("/abs/")[-1]
        t = re.sub(r"\s+", " ", re.search(r"<title>(.*?)</title>", e, re.S).group(1))
        a = re.findall(r"<name>(.*?)</name>", e)
        j = re.search(r"<arxiv:journal_ref[^>]*>(.*?)</arxiv:journal_ref>", e, re.S)
        print("  ", i, "|", t, "|", ", ".join(a), "|", re.search(r"<published>(.*?)</published>", e).group(1)[:10],
              "|", re.sub(r"\s+", " ", j.group(1)) if j else "-")

if __name__ == "__main__":
    print("== Crossref ==")
    for line in open(sys.argv[1]):
        line = line.strip()
        if line:
            print("Q:", line); crossref(line)
    print("== arXiv =="); arxiv()
