"""
RECORD CHECK  -  my version
===========================

Name  :  naserallah terkawi
Lane  :  AI / Cyber / IT      (delete two)
Date  :  14/11/2026

Run it:   python template.py

Work through the numbered sections in order. Each one tells you what it must do.
Delete these instructions as you replace them with your code.
"""

# ===================================================================== FUNCTIONS
def parse_line(raw_line):
    """Clean one messy 'host, used=N, total=N' line and return it as a dict."""
    line = raw_line.strip()
    hostname_part, rest = line.split(",", 1)
    result = {"hostname": hostname_part.strip().lower()}
    for piece in rest.split(","):
        key, value = piece.split("=")
        result[key.strip().lower()] = float(value.strip())
    return result


def status_of(record):
    """Return OVER LIMIT (100%+), WARNING (90%+) or OK for a parsed record."""
    pct = record["used"] / record["total"] * 100
    if pct >= 100:
        return "OVER LIMIT"
    elif pct >= 90:
        return "WARNING"
    return "OK"


# ========================================================================= INPUT
raw_records = [
    "  Srv-01 , used=87 , total=100  ",
    "SRV-02,used=120,total=100",
    "srv-03 ,  USED=45 ,TOTAL=100",
    "   SRV-04,used=93,total=100   ",
    "srv-05 , used = 50 , total = 200",
    "srv-06,used=abc,total=100",          

# ================================================================ PROCESS + OUTPUT
parsed_count = 0
flagged_count = 0

for raw_record in raw_records:
    try:
        record = parse_line(raw_record)
    except ValueError as error:
        print("Could not parse:", repr(raw_record), "->", error)
        continue

    status = status_of(record)
    print(record, status)
    parsed_count += 1
    if status != "OK":
        flagged_count += 1

print(f"Summary: {parsed_count} parsed, {flagged_count} flagged, "
      f"{len(raw_records) - parsed_count} failed")
