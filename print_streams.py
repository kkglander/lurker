import json
import sys
 
FIELDS = [("user_name", "STREAMER"), ("game_name", "GAME"),
          ("viewer_count", "VIEWERS"), ("language", "LANG"), ("title", "TITLE")]
MAX_TITLE = 50
 
def main():
    src = open(sys.argv[1]) if len(sys.argv) > 1 else sys.stdin
    streams = json.load(src).get("data", [])
 
    rows = []
    for s in streams:
        row = [str(s.get(key, "")) for key, _ in FIELDS]
        if len(row[-1]) > MAX_TITLE:  # truncate long titles
            row[-1] = row[-1][:MAX_TITLE - 1] + "…"
        rows.append(row)
 
    headers = [h for _, h in FIELDS]
    widths = [max(len(r[i]) for r in [headers] + rows) for i in range(len(FIELDS))]
 
    def fmt(r):
        # right-align the numeric viewers column, left-align the rest
        return "  ".join(c.rjust(w) if i == 2 else c.ljust(w)
                         for i, (c, w) in enumerate(zip(r, widths))).rstrip()
 
    print(fmt(headers))
    print("  ".join("-" * w for w in widths))
    for r in rows:
        print(fmt(r))
 
if __name__ == "__main__":
    main()
