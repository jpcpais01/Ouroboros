import sys,re,urllib.request,urllib.parse,time
for q in sys.argv[1:]:
    url="https://export.arxiv.org/api/query?search_query="+urllib.parse.quote(q).replace("%20","+")+"&max_results=25"
    t=urllib.request.urlopen(url,timeout=40).read().decode()
    n=re.search(r'<opensearch:totalResults>(\d+)',t).group(1)
    print("###",q,"->",n)
    for e in t.split('<entry>')[1:]:
        ti=' '.join(re.search(r'<title>(.*?)</title>',e,re.S).group(1).split())
        i=re.search(r'<id>(.*?)</id>',e).group(1).split('/abs/')[-1]
        print("  ",i,ti[:130])
    time.sleep(3)
