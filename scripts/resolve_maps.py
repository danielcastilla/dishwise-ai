"""Resolve public Google Maps share URLs without guessing venue identity."""
import json, sys, re
from urllib.parse import urlsplit, urljoin, unquote, parse_qs
from urllib.request import build_opener, HTTPRedirectHandler, Request

def allowed(url):
    p = urlsplit(url)
    return (p.scheme == "https" and not p.username and not p.password
            and p.port in (None, 443) and p.hostname in {
                "maps.app.goo.gl", "goo.gl", "share.google", "google.com",
                "www.google.com", "maps.google.com", "google.es", "www.google.es",
                "maps.google.es"})

class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args, **kwargs):
        return None

def resolve(url):
    from urllib.error import HTTPError
    opener = build_opener(NoRedirect())
    chain = []
    for _ in range(10):
        if not allowed(url):
            raise ValueError("Unsupported redirect host")
        chain.append(url)
        try:
            response = opener.open(Request(url, headers={"User-Agent":"Mozilla/5.0"}), timeout=10)
        except HTTPError as e:
            if e.code not in (301,302,303,307,308) or not e.headers.get("Location"):
                raise
            url = urljoin(url, e.headers["Location"])
            e.close()
            continue
        with response:
            p = urlsplit(url)
            match = re.search(r"/maps/place/([^/]+)", p.path)
            q = parse_qs(p.query)
            name = unquote(match.group(1)).replace("+"," ") if match else None
            return {"status":"candidate" if name or q.get("query_place_id") else "unresolved",
                    "final_url":url,"redirects":chain,"name":name,
                    "place_id":q.get("query_place_id",[None])[0],
                    "requires_independent_branch_verification":True}
    raise ValueError("Redirect limit exceeded")

if __name__ == "__main__":
    try:
        print(json.dumps(resolve(sys.argv[1]), ensure_ascii=False))
    except Exception as e:
        print(json.dumps({"status":"unresolved","error":str(e)}))
        sys.exit(1)
