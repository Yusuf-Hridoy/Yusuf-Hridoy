"""Builds assets/about-me-card.svg for the GitHub profile.

Reads the contribution calendar from GitHub, works out the numbers,
and draws the card. Run by .github/workflows/update-profile-numbers.yml.
"""
import datetime, html, json, os, sys, urllib.request

LOGIN = "Yusuf-Hridoy"
OUT = "assets/about-me-card.svg"

PORTRAIT = [
    "",
    "                  CGGG",
    "             G088@@@@@@@880G",
    "            088888888888888888G",
    "           G808888888888888888880",
    "           G88800GCCCCCfLCCG008880",
    "          088Gfft1iiiiiiii11tffG888",
    "         C880L11iiiii;;;iiiii11L888G",
    "         G880f1iiii;;;;;iiiiii1t0880",
    "         088Gt1iii;;;;;;;;iiii11L880",
    "         C88L1t11tt1i;;;i1ttt111t08",
    "        11L8f11ffCLt1iii11fCff111Gf11",
    "        iiiCtii111iiiiiiiii111ii1L1i1",
    "        1iiL1ii;;;;;ii;i1;;;;;ii1L11",
    "         11Ctii;;;:;1i;i1;:;;;iitC1",
    "          1CGtii;;;1fftLf1i;;ii1GC1",
    "            0GLt1tLLLttfLLCt11f00",
    "             8GCfLf11fft11LLLC08C",
    "             080G0Gfiiii1LGG0880f",
    "           LfLL08880CffLG0888GfCff",
    "       CGCGGfLt1fC00888800CLti1CffLGCCC",
    "   CG0GLLG0GCLfiiii11ttt1iiiiitLfL0GfLL00GG",
    "    LLLLGLL0GfC1i;;;;;;;;iiiiiLffLLLCfLLLL",
    "      LfCfLL0Lfftii;;iiiii;i1LCfLLLLffLL",
    "        GffLLLLffff1i;;i;i1ffLLLLLLffL",
    "           GLLLffLLffti1fffLLLLLLLL",
    "                LLLLfffffLLLLG",
]

ROWS = [
    ("sec", "What I do"),
    ("kv", "Build", "Playwright tests on every pull request"),
    ("kv", "Test", "LLM chatbots for wrong, unsafe answers"),
    ("kv", "Lead", "A 4-person QA team"),
    ("gap",),
    ("sec", "What I am learning"),
    ("kv", "Now", "Testing AI agents that use tools"),
    ("kv", "Also", "CI/CD pipelines"),
    ("gap",),
    ("sec", "My next goal"),
    ("kv", "Goal", "Deeper into AI quality and evaluation"),
    ("kv", "Also", "Interested in a master's in this area"),
    ("gap",),
    ("sec", "Off the clock"),
    ("kv", "Life", "Rooftop vegetables, hens, small apps"),
]


def fetch_days():
    """Returns [(date, count), ...] for the last year, oldest first."""
    if len(sys.argv) > 1:  # test mode: read a saved API reply
        data = json.load(open(sys.argv[1]))
    else:
        query = ('query($l:String!){user(login:$l){contributionsCollection{'
                 'contributionCalendar{weeks{contributionDays{date contributionCount}}}}}}')
        req = urllib.request.Request(
            "https://api.github.com/graphql",
            data=json.dumps({"query": query, "variables": {"l": LOGIN}}).encode(),
            headers={"Authorization": "bearer " + os.environ["GITHUB_TOKEN"],
                     "User-Agent": "profile-card"})
        data = json.load(urllib.request.urlopen(req, timeout=30))
    weeks = data["data"]["user"]["contributionsCollection"]["contributionCalendar"]["weeks"]
    days = [(d["date"], d["contributionCount"]) for w in weeks for d in w["contributionDays"]]
    return sorted(days)


def numbers(days):
    total = sum(c for _, c in days)
    longest = run = 0
    for _, c in days:
        run = run + 1 if c else 0
        longest = max(longest, run)
    active = sum(1 for _, c in days[-180:] if c)
    return total, longest, active


SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
TEAL, AMBER, GREEN = "#7ee7d4", "#ffd479", "#6ee787"


def text(x, y, s, fill="#fff", weight=400, size=12.5, font=MONO, extra=""):
    return (f'<text x="{x}" y="{y:.1f}" font-family="{font}" font-size="{size}" font-weight="{weight}" '
            f'fill="{fill}" xml:space="preserve" {extra}>{html.escape(s)}</text>')


def glass(x, y, w, h, r=18, op=.07):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#ffffff" '
            f'fill-opacity="{op}" stroke="#ffffff" stroke-opacity=".18"/>')


def build(total, longest, active):
    W, H, X0, CW = 1000, 628, 500, 7.55
    body, y, i = "", 206, 0
    for row in ROWS:
        if row[0] == "gap":
            y += 9
            continue
        if row[0] == "sec":
            g = text(X0, y, row[1].upper(), AMBER, 700, 11, extra='letter-spacing="1.8"')
            g += (f'<line x1="{X0 + len(row[1]) * 8.6 + 14:.0f}" y1="{y - 4}" x2="940" y2="{y - 4}" '
                  'stroke="#fff" stroke-opacity=".16"/>')
        else:
            key = row[1] + ":"
            g = (text(X0, y, key, TEAL, 700)
                 + text(X0 + (len(key) + 1) * CW, y, "." * (8 - len(key)), extra='fill-opacity=".28"')
                 + text(X0 + 9 * CW, y, row[2], "#f0f6fc"))
        body += f'<g class="r" style="animation-delay:{0.5 + i * 0.08:.2f}s">{g}</g>'
        i += 1
        y += 19
    portrait = "".join(
        f'<text class="a" style="animation-delay:{j * 0.03:.2f}s" x="58" y="{86 + j * 14.3:.1f}" '
        f'font-family="{MONO}" font-size="12" fill="url(#pg)" xml:space="preserve">{html.escape(line)}</text>'
        for j, line in enumerate(PORTRAIT))

    def stat(x, number, label, delay):
        return (f'<g class="r" style="animation-delay:{delay}s">' + glass(x, 504, 221, 96)
                + text(x + 20, 550, number, "#fff", 800, 31, SANS)
                + text(x + 20, 578, label, "#d0d7de", 400, 12.5, SANS) + "</g>")

    label = (f"About Md Yusuf Ahmed, Software QA Engineer in Dhaka. He builds Playwright tests on every "
             f"pull request, tests LLM chatbots and leads a 4-person QA team. He is learning to test AI "
             f"agents and CI/CD. His next goal is going deeper into AI quality and evaluation, and he is "
             f"interested in a master's in this area. {total:,} contributions in a year, "
             f"longest streak {longest} days.")
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" role="img" aria-label="{html.escape(label)}">
<style>.r,.a{{opacity:0;animation:in .45s ease-out forwards}}@keyframes in{{from{{opacity:0;transform:translateY(5px)}}to{{opacity:1;transform:none}}}}.o{{animation:fl 11s ease-in-out infinite alternate}}.o2{{animation:fl 14s ease-in-out infinite alternate-reverse}}@keyframes fl{{to{{transform:translate(50px,-26px)}}}}.cur{{animation:b 1.1s steps(1) infinite}}@keyframes b{{50%{{opacity:0}}}}@media (prefers-reduced-motion:reduce){{.r,.a{{animation:none;opacity:1}}.o,.o2,.cur{{animation:none}}}}</style>
<defs>
<radialGradient id="b1"><stop offset="0" stop-color="#7c3aed" stop-opacity=".95"/><stop offset="1" stop-color="#7c3aed" stop-opacity="0"/></radialGradient>
<radialGradient id="b2"><stop offset="0" stop-color="#0ea5a4" stop-opacity=".9"/><stop offset="1" stop-color="#0ea5a4" stop-opacity="0"/></radialGradient>
<radialGradient id="b3"><stop offset="0" stop-color="#ec4899" stop-opacity=".65"/><stop offset="1" stop-color="#ec4899" stop-opacity="0"/></radialGradient>
<linearGradient id="pg" gradientUnits="userSpaceOnUse" x1="0" y1="70" x2="0" y2="470"><stop offset="0" stop-color="#ffffff"/><stop offset=".5" stop-color="#b8f5ea"/><stop offset="1" stop-color="{TEAL}"/></linearGradient>
<clipPath id="c"><rect width="{W}" height="{H}" rx="22"/></clipPath></defs>
<g clip-path="url(#c)"><rect width="{W}" height="{H}" fill="#0b1020"/><circle class="o" cx="120" cy="80" r="400" fill="url(#b1)"/><circle class="o2" cx="840" cy="540" r="430" fill="url(#b2)"/><circle class="o" cx="900" cy="30" r="270" fill="url(#b3)"/></g>
{glass(28, 28, 944, 458, 20, .08)}
<circle cx="54" cy="50" r="5.5" fill="#ff6b6b"/><circle cx="73" cy="50" r="5.5" fill="{AMBER}"/><circle cx="92" cy="50" r="5.5" fill="{GREEN}"/>
{text(500, 54, "yusuf@github: ~/about-me", size=11.5, extra='text-anchor="middle" fill-opacity=".6"')}
<line x1="28" y1="68" x2="972" y2="68" stroke="#fff" stroke-opacity=".14"/>
{portrait}
<g class="r" style="animation-delay:.2s">{text(X0, 112, "Md Yusuf Ahmed", "#fff", 800, 34, SANS)}{text(X0, 142, "I test software, and the AI inside it.", "#f0f6fc", 400, 17.5, SANS)}{text(X0, 168, "Software QA Engineer  ·  Dhaka, Bangladesh", "#d0d7de", 400, 12.5, SANS)}</g>
{body}
<rect class="cur" x="{X0}" y="{y - 6}" width="8" height="14" fill="{TEAL}"/>
{stat(28, f"{total:,}", "contributions in a year", 1.5)}{stat(269, f"{longest} days", "longest streak", 1.6)}{stat(510, f"{active} / 180", "days active, last 6 months", 1.7)}{stat(751, "3+ years", "in software QA", 1.8)}
</svg>
"""


if __name__ == "__main__":
    total, longest, active = numbers(fetch_days())
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(build(total, longest, active))
    print(f"contributions={total} longest_streak={longest} active_days={active}")
