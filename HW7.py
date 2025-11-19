import requests
import pandas as pd
from urllib.parse import urlencode, quote_plus
import subprocess
import os

service_key = "c17dd08b0ffac06b4e00775cf22d135c318483b1329afda9a72463ca9a82b541"

stn_id = "108"

ranges = [
    ("20241204", "15", "20241204", "18"),
    ("20250604", "12", "20250604", "16"),
    ("20251117", "00", "20251117", "03")
]

endpoint = "http://apis.data.go.kr/1360000/AsosHourlyInfoService/getWthrDataList"

all_items = []

for (s_dt, s_hh, e_dt, e_hh) in ranges:
    params = {
        "ServiceKey": service_key,
        "dataType": "json",
        "pageNo": "1",
        "numOfRows": "500",
        "dataCd": "ASOS",
        "dateCd": "HR",
        "startDt": s_dt,
        "startHh": s_hh,
        "endDt": e_dt,
        "endHh": e_hh,
        "stnIds": stn_id
    }

    url = endpoint + "?" + urlencode(params, quote_via=quote_plus)
    print("\n요청 URL:", url)

    res = requests.get(url)
    print("상태:", res.status_code)

    if res.status_code != 200:
        print("요청 실패:", res.text)
        continue

    try:
        data = res.json()
        items = data["response"]["body"]["items"]["item"]
        all_items.extend(items)
        print("수집된 데이터 수:", len(items))
    except:
        print("JSON 파싱 실패:", res.text)

df = pd.DataFrame(all_items)
df.to_csv("asos_result.csv", index=False, encoding="utf-8-sig")
print("\nCSV 저장 완료 → asos_result.csv")

repo_path = r"C:\Users\arjkh\Documents\GitHub\ASOS_Project"

os.chdir(repo_path)

import shutil

shutil.copy("asos_result.csv", repo_path)

# Git add/commit/push
subprocess.run(["git", "add", "asos_result.csv"])
subprocess.run(["git", "commit", "-m", "Add ASOS API data (3 ranges)"])
subprocess.run(["git", "push"])

print("\nGit 업로드 완료.")
