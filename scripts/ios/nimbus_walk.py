"""Walks through Nimbus on the simulator by a script, no model. Usage: nimbus_walk.py <dir> <region>"""
import os, re, subprocess, sys, time

CENTRE = re.compile(r'- (\w+) "(.*?)"(?: value ".*?")? centre=\((\d+),(\d+)\)')
OUT, REGION = sys.argv[1], sys.argv[2]
UDID, APP = os.environ["UDID"], os.environ["APP_ID"]
bad = []


def sh(*c):
    return subprocess.run(c, capture_output=True, text=True).stdout


class Walk:
    n, seen, els, h = 0, "", [], 844

    def look(self, wait=0.0):
        time.sleep(wait)
        self.n += 1
        self.seen = sh("python3", "scripts/ios/screen.py", OUT, f"{self.n:03}")
        m = re.search(r"\((\d+)x(\d+) points", self.seen)
        if m:
            self.h = int(m.group(2))
        self.els = [(k, l, int(x), int(y)) for k, l, x, y in CENTRE.findall(self.seen)]
        print(f"--- {self.n:03}\n{self.seen}", flush=True)
        if "WARNING: the app is no longer" in self.seen or "CRASH REPORT: Nimbus" in self.seen:
            bad.append(f"{self.n:03} app closed or crashed")

    def has(self, text):
        return any(text.lower() in e[1].lower() for e in self.els)

    def spot(self, name, low):
        hits = [e for e in self.els if e[1] == name] or [e for e in self.els if name.lower() in e[1].lower()]
        hits = [e for e in hits if 40 < e[3] < self.h * low] or []
        return next((e for e in hits if e[0] == "button"), hits[0] if hits else None)

    def tap(self, name, expect=None, scroll=0, low=1.0, wait=1.2, optional=False):
        e = self.spot(name, low)
        while not e and scroll:
            sh("bash", "scripts/ios/gesture.sh", "scroll", "down")
            self.look(0.6)
            scroll -= 1
            e = self.spot(name, low)
        if not e:
            if not optional:
                bad.append(f"{self.n:03} not found: {name}")
            print(f"NOT FOUND: {name}")
            return False
        sh("bash", "scripts/ios/gesture.sh", "tap", str(e[2]), str(e[3]))
        self.look(wait)
        for _ in range(4):
            if not expect or self.has(expect):
                break
            self.look(1.5)
        ok = not expect or self.has(expect)
        if not ok:
            bad.append(f"{self.n:03} after {name}: expected {expect}")
        print(f"{'ok' if ok else 'PROBLEM'}: {name} -> {expect}")
        return ok

    def expect(self, text, scroll=0):
        while not self.has(text) and scroll:
            sh("bash", "scripts/ios/gesture.sh", "scroll", "down")
            self.look(0.6)
            scroll -= 1
        if not self.has(text):
            bad.append(f"{self.n:03} missing: {text}")


w = Walk()


def walk():
    global bad
    w.look(10)
    w.tap("Show me how")
    w.tap("Skip intro", "I want to quit")
    w.tap("Both")
    w.tap("Continue", "Cigarettes per day")
    w.expect("€" if REGION == "DE" else "$")
    w.tap("Continue", "My cravings hit")
    for e in [e for e in w.els if e[0] == "button" and e[1] not in ("Back", "Continue")][:2]:
        w.tap(e[1])
    w.tap("Continue", "quitting for")
    w.tap([e for e in w.els if e[0] == "button" and e[1] not in ("Back", "Continue")][0][1])
    w.tap("Continue", "My game plan")
    w.tap("Quit today")
    w.tap("Continue", "Saving up for")
    w.tap("Continue", "every year", wait=3)
    w.tap("Keep going", "Make it a promise")
    e = w.spot("Hold to promise", 1.0)
    if e:
        sh("axe", "touch", "-x", str(e[2]), "-y", str(e[3]), "--down", "--up", "--delay", "2", "--udid", UDID)
    w.look(1.5)
    if not w.has("Daily check"):
        bad.append(f"{w.n:03} hold to promise did not finish")
        w.tap("Skip", "Daily check")
    w.tap("Yes, check in on me", wait=2.5)
    w.tap("Erlauben" if REGION == "DE" else "Allow", wait=2)
    w.expect("Not now")
    w.tap("Not now", wait=6)            # sign-in page
    w.look(4)
    print("FREE WEEK SHOWN:", "free" in w.seen.lower())
    w.expect("Restore", scroll=4)       # paywall
    w.tap("Close", "craving", low=0.3, wait=2.5)
    w.tap("I'm craving", "I beat it")
    w.tap("pop")
    w.look(2)
    w.tap("breathe")
    if REGION == "US":
        w.expect("Call quitline", scroll=3)
    else:
        w.expect("A craving usually passes", scroll=3)
        if w.has("Call quitline"):
            bad.append("US quitline shown outside the US")
    sh("bash", "scripts/ios/gesture.sh", "scroll", "up")
    sh("bash", "scripts/ios/gesture.sh", "scroll", "up")
    w.look(1)
    w.tap("I beat it", wait=5)
    w.look(2)
    w.tap("Not Now", optional=True)
    w.tap("Share my progress", "Share", scroll=3, low=0.85, wait=2)
    w.tap("Close", low=0.4, wait=2)
    w.tap("Journal", "Log a craving", wait=2)
    w.tap("+ Log a craving", "How did it go", scroll=2, low=0.88)
    w.tap("I beat it", scroll=2, low=0.88)
    w.look(2)
    w.tap("Profile", "Membership", wait=2)
    w.tap("Edit my answers", "Save", scroll=3, low=0.85, wait=2)
    w.tap("Save", scroll=5, wait=2)
    w.tap("How Nimbus works", scroll=3, low=0.85, wait=2)
    w.tap("Close", low=0.4, wait=2)
    w.expect("Reset all progress", scroll=3)
    w.tap("Home", wait=2)
    w.tap("I slipped", wait=2)
    w.look(2)
    sh("bash", "scripts/ios/gesture.sh", "relaunch")
    w.look(4)
    w.expect("craving")


def app_pid():
    m = re.search(r"^(\d+)\s.*UIKitApplication:" + re.escape(APP) + r"\[", sh("xcrun", "simctl", "spawn", UDID, "launchctl", "list"), re.M)
    return m and int(m.group(1))


def crash():
    """A real crash: the report is saved on the phone and sent the next time the app opens."""
    time.sleep(15)
    for sig in (11, 6, 5):
        pid = app_pid()
        print("signal", sig, "to pid", pid)
        if pid:
            os.kill(pid, sig)
        time.sleep(6)
        print("  now pid", app_pid())
    sh("xcrun", "simctl", "terminate", UDID, APP)
    data = sh("xcrun", "simctl", "get_app_container", UDID, APP, "data").strip()
    print("saved reports:\n" + sh("find", data + "/Library/Caches", "-ipath", "*sentry*", "-type", "f"))
    print(sh("xcrun", "simctl", "launch", UDID, APP))
    time.sleep(30)
    print("reopened, pid", app_pid())
    print("left after reopening:\n" + sh("find", data + "/Library/Caches", "-ipath", "*sentry*", "-type", "f"))
    print(sh("xcrun", "simctl", "spawn", UDID, "log", "show", "--last", "3m", "--style", "compact", "--predicate", 'eventMessage CONTAINS[c] "sentry"')[-5000:])
    w.look()


crash() if os.environ.get("PART") == "crash" else walk()

print("\nPROBLEMS:" if bad else "\nNO PROBLEMS")
print("\n".join(bad))
