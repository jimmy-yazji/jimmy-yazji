"""Generates the tic-tac-toe pages: every board the visitor can reach.

The visitor is X and moves first. Each page shows the board after the README
(O) has answered; every empty square links to the next page. O plays perfect
minimax, so the visitor can draw at best. Run from the repo root:

    python3 tools/generate.py
"""
import functools
import os
import shutil

LINES = [(0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6), (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6)]
EMPTY = "-"


def winner(b):
    for a, c, d in LINES:
        if b[a] != EMPTY and b[a] == b[c] == b[d]:
            return b[a], (a, c, d)
    return None, None


def full(b):
    return EMPTY not in b


@functools.lru_cache(maxsize=None)
def score(b, turn):
    """+1 if O wins with perfect play from here, -1 if X does, 0 for a draw."""
    w, _ = winner(b)
    if w == "O":
        return 1
    if w == "X":
        return -1
    if full(b):
        return 0
    nxt = "X" if turn == "O" else "O"
    results = [score(b[:i] + turn + b[i + 1:], nxt) for i in range(9) if b[i] == EMPTY]
    return max(results) if turn == "O" else min(results)


# O's preference among equally good moves: win fastest, then centre, corners, edges.
PREFERENCE = [4, 0, 2, 6, 8, 1, 3, 5, 7]


def best_move(b):
    best, best_key = None, None
    for i in PREFERENCE:
        if b[i] != EMPTY:
            continue
        nb = b[:i] + "O" + b[i + 1:]
        w, _ = winner(nb)
        key = (score(nb, "X"), 1 if w == "O" else 0)
        if best_key is None or key > best_key:
            best, best_key = i, key
    return best


def after_visitor(b, i):
    """The board after X plays i and O answers (if the game isn't over)."""
    nb = b[:i] + "X" + b[i + 1:]
    w, _ = winner(nb)
    if w or full(nb):
        return nb
    j = best_move(nb)
    return nb[:j] + "O" + nb[j + 1:]


def reachable():
    start = EMPTY * 9
    seen, stack = {start}, [start]
    while stack:
        b = stack.pop()
        w, _ = winner(b)
        if w or full(b):
            continue
        for i in range(9):
            if b[i] == EMPTY:
                nb = after_visitor(b, i)
                if nb not in seen:
                    seen.add(nb)
                    stack.append(nb)
    return seen


# --- pages -----------------------------------------------------------------

PROFILE = "https://github.com/jimmy-yazji"
README_INTRO = """<h1><img src="assets/wave.svg" width="30" alt="" /> Hey! Nice to see you.</h1>

<p>Welcome to my page! <br> I'm Jimmy, full-stack engineer, currently living in <img src="assets/flag-de.svg" width="16" alt="Germany" /> <b>Düsseldorf, Germany</b>. My work is at <b><a href="https://yazji.dev">yazji.dev</a></b>.</p>

<h3>Things I code with</h3>
<p>
  <img alt="Go" src="https://img.shields.io/badge/Go-00ADD8?style=flat-square&logo=go&logoColor=white" />
  <img alt="TypeScript" src="https://img.shields.io/badge/TypeScript-3178C6?style=flat-square&logo=typescript&logoColor=white" />
  <img alt="JavaScript" src="https://img.shields.io/badge/JavaScript-F7DF1E?style=flat-square&logo=javascript&logoColor=black" />
  <img alt="PHP" src="https://img.shields.io/badge/PHP-777BB4?style=flat-square&logo=php&logoColor=white" />
  <img alt="Python" src="https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white" />
  <img alt="Bash" src="https://img.shields.io/badge/Bash-4EAA25?style=flat-square&logo=gnubash&logoColor=white" />
  <img alt="React" src="https://img.shields.io/badge/React-20232A?style=flat-square&logo=react&logoColor=white" />
  <img alt="Next.js" src="https://img.shields.io/badge/Next.js-000000?style=flat-square&logo=nextdotjs&logoColor=white" />
  <img alt="Vue" src="https://img.shields.io/badge/Vue-4FC08D?style=flat-square&logo=vuedotjs&logoColor=white" />
  <img alt="Tailwind CSS" src="https://img.shields.io/badge/Tailwind%20CSS-06B6D4?style=flat-square&logo=tailwindcss&logoColor=white" />
  <img alt="Sass" src="https://img.shields.io/badge/Sass-CC6699?style=flat-square&logo=sass&logoColor=white" />
  <img alt="Vite" src="https://img.shields.io/badge/Vite-646CFF?style=flat-square&logo=vite&logoColor=white" />
  <img alt="GSAP" src="https://img.shields.io/badge/GSAP-0AE448?style=flat-square&logo=gsap&logoColor=black" />
  <img alt="Node.js" src="https://img.shields.io/badge/Node.js-5FA04E?style=flat-square&logo=nodedotjs&logoColor=white" />
  <img alt="Gin" src="https://img.shields.io/badge/Gin-008ECF?style=flat-square&logo=gin&logoColor=white" />
  <img alt="Laravel" src="https://img.shields.io/badge/Laravel-FF2D20?style=flat-square&logo=laravel&logoColor=white" />
  <img alt="Django" src="https://img.shields.io/badge/Django-092E20?style=flat-square&logo=django&logoColor=white" />
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-009688?style=flat-square&logo=fastapi&logoColor=white" />
  <img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL-4169E1?style=flat-square&logo=postgresql&logoColor=white" />
  <img alt="MySQL" src="https://img.shields.io/badge/MySQL-4479A1?style=flat-square&logo=mysql&logoColor=white" />
  <img alt="MongoDB" src="https://img.shields.io/badge/MongoDB-47A248?style=flat-square&logo=mongodb&logoColor=white" />
  <img alt="Redis" src="https://img.shields.io/badge/Redis-DC382D?style=flat-square&logo=redis&logoColor=white" />
  <img alt="Elasticsearch" src="https://img.shields.io/badge/Elasticsearch-005571?style=flat-square&logo=elasticsearch&logoColor=white" />
  <img alt="Docker" src="https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white" />
  <img alt="AWS" src="https://img.shields.io/badge/AWS-232F3E?style=flat-square" />
  <img alt="DigitalOcean" src="https://img.shields.io/badge/DigitalOcean-0080FF?style=flat-square&logo=digitalocean&logoColor=white" />
  <img alt="Nginx" src="https://img.shields.io/badge/Nginx-009639?style=flat-square&logo=nginx&logoColor=white" />
  <img alt="Caddy" src="https://img.shields.io/badge/Caddy-1F88C0?style=flat-square&logo=caddy&logoColor=white" />
  <img alt="Cloudflare" src="https://img.shields.io/badge/Cloudflare-F38020?style=flat-square&logo=cloudflare&logoColor=white" />
  <img alt="Linux" src="https://img.shields.io/badge/Linux-FCC624?style=flat-square&logo=linux&logoColor=black" />
  <img alt="GitHub Actions" src="https://img.shields.io/badge/GitHub%20Actions-2088FF?style=flat-square&logo=githubactions&logoColor=white" />
  <img alt="Claude" src="https://img.shields.io/badge/Claude-D97757?style=flat-square&logo=claude&logoColor=white" />
</p>

## 🎮 Beat my README

You're ✕. Click any square: the README answers instantly as ◯, and it plays perfectly.
The best you can get is a draw.
"""
README_OUTRO = """
<sub>No servers, no Actions: every possible game is already a page in this repo ({pages} of them), and each square is a link to the next one. <a href="tools/generate.py">How it works</a>.</sub>
"""


def page_name(board, x_move):
    return f"{board.replace(EMPTY, '_')}-{x_move}.md"


def cell(board, i, prefix, x_move, o_move, win_cells, linkable):
    v = board[i]
    r, c = divmod(i, 3)
    where = f"row {r + 1}, column {c + 1}"
    if v == EMPTY:
        img = f'<img src="{prefix}assets/tiles/empty.svg" width="96" alt="Empty square, {where}. Play here.">'
        if not linkable:
            return f'<td>{img.replace(" Play here.", "")}</td>'
        nxt = after_visitor(board, i)
        return f'<td><a href="{prefix}play/{page_name(nxt, i)}">{img}</a></td>'
    if v == "X":
        name = "x-new" if i == x_move else "x"
        return f'<td><img src="{prefix}assets/tiles/{name}.svg" width="96" alt="✕, {where}"></td>'
    name = "o"
    if i in win_cells:
        name = "o-win-new" if i == o_move else "o-win"
    elif i == o_move:
        name = "o-new"
    return f'<td><img src="{prefix}assets/tiles/{name}.svg" width="96" alt="◯, {where}"></td>'


def board_html(board, prefix, x_move=None, o_move=None):
    w, line = winner(board)
    over = bool(w) or full(board)
    rows = []
    for r in range(3):
        cells = "".join(cell(board, r * 3 + c, prefix, x_move, o_move, line or (), not over) for c in range(3))
        rows.append(f"  <tr>{cells}</tr>")
    return "<table>\n" + "\n".join(rows) + "\n</table>"


def write_pages():
    shutil.rmtree("play", ignore_errors=True)
    os.makedirs("play")
    count = 0
    for b in sorted(reachable()):
        if b == EMPTY * 9:
            continue
        # every way of arriving here: the parent board and the visitor's move
        for parent in reachable():
            w, _ = winner(parent)
            if w or full(parent):
                continue
            for i in range(9):
                if parent[i] != EMPTY or after_visitor(parent, i) != b:
                    continue
                name = page_name(b, i)
                if os.path.exists(os.path.join("play", name)):
                    continue
                after_x = parent[:i] + "X" + parent[i + 1:]
                o_move = next((j for j in range(9) if after_x[j] == EMPTY and b[j] == "O"), None)
                w, _ = winner(b)
                if w == "O":
                    title = "## ◯ The README wins."
                    note = "Told you. It sees every line before you do. Want another go?"
                elif full(b):
                    title = "## 🤝 Draw."
                    note = "That's the best result there is. Nobody beats it, so a draw means you played perfectly too."
                else:
                    title = "## Your move"
                    note = "You're ✕. Pick a square."
                body = [title, "", note, "", board_html(b, "../", i, o_move), ""]
                if w or full(b):
                    body += [f"**[↺ Play again]({PROFILE}#-beat-my-readme)**", ""]
                else:
                    body += [f"<sub>[↺ Start over]({PROFILE}#-beat-my-readme)</sub>", ""]
                with open(os.path.join("play", name), "w") as f:
                    f.write("\n".join(body))
                count += 1
    return count


if __name__ == "__main__":
    boards = reachable()
    xwins = [b for b in boards if winner(b)[0] == "X"]
    assert not xwins, "the visitor can win somewhere"
    pages = write_pages()
    with open("README.md", "w") as f:
        f.write(README_INTRO + "\n" + board_html(EMPTY * 9, "") + "\n" + README_OUTRO.format(pages=pages))
    print(f"{len(boards)} boards, {pages} pages, 0 ways for the visitor to win")
