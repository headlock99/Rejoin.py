# rejoin.py - Code setup rejoin (ngắn gọn)
import os, sys, time, urllib.request, json

# Auto install requests
try:
    import requests
except:
    os.system(f"{sys.executable} -m pip install requests")
    import requests

os.system('clear')
print("=" * 30)
print("   REJOIN TOOL - SETUP")
print("=" * 30)

cookie = input("Cookie: ").strip()
uid = input("Universe ID: ").strip()
delay = int(input("Delay (s): ") or 30)

headers = {'Cookie': f'.ROBLOSECURITY={cookie}', 'Content-Type': 'application/json'}

def get_place():
    r = requests.get(f"https://games.roblox.com/v1/games/{uid}/servers/Public?limit=100", headers=headers)
    return r.json()['data'][0]['id'] if r.ok and r.json().get('data') else None

def rejoin(place):
    r = requests.post("https://gamejoin.roblox.com/v1/join-game-instance",
                      headers=headers, json={"placeId": place, "gameId": place, "isTeleport": False})
    return r.ok

count = 0
while True:
    count += 1
    print(f"\n[{count}] Rejoining...")
    place = get_place()
    if place and rejoin(place):
        print("[OK] Success")
    else:
        print("[FAIL] Failed")
    time.sleep(delay)
