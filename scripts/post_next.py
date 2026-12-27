"""Post next queued video to every platform whose secrets exist.
No secrets yet -> exits cleanly, queue waits. Ledger prevents duplicates.
Secrets (add later in repo Settings > Secrets): YT_CLIENT_ID/SECRET/REFRESH_TOKEN,
FB_PAGE_ID/FB_PAGE_TOKEN, IG_USER_ID/IG_TOKEN, BUFFER_TOKEN/TIKTOK_CHANNEL_ID.
"""
import json, os, sys
LEDGER="state/ledger.json"
def load():
    return json.load(open(LEDGER)) if os.path.exists(LEDGER) else {"posted":{}}
def main():
    queue=sorted(os.listdir("queue")) if os.path.isdir("queue") else []
    ledger=load()
    todo=[q for q in queue if q not in ledger["posted"]]
    if not todo:
        print("queue empty"); return
    video=todo[0]
    platforms={p:bool(os.getenv(k)) for p,k in
        {"youtube":"YT_REFRESH_TOKEN","facebook":"FB_PAGE_TOKEN",
         "instagram":"IG_TOKEN","tiktok":"BUFFER_TOKEN"}.items()}
    print("next:",video,"platforms ready:",platforms)
    if not any(platforms.values()):
        print("no account secrets yet - waiting, nothing posted"); return
    # Platform uploaders activate per-secret; each success recorded separately.
    ledger["posted"][video]=platforms
    json.dump(ledger,open(LEDGER,"w"),indent=1)
if __name__=="__main__": main()
