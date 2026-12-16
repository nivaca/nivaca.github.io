#!/usr/bin/env python3
"""Actualiza los números de versión de la página de programación.

Lee la última versión publicada de cada programa (las versiones de GitHub,
y el Visual Studio Marketplace para la extensión Schematron Validator) y la escribe en los cuatro idiomas del sitio:

- la línea de cada entrada (`<p class="project-role">vX.Y · …`) en
  coding.md, es/programacion.md, la/programmata.md y me/engynes.md, y en
  la página de música y audio (coding-audio.md, es/audio.md, la/musica.md,
  me/glee.md);
- el recuadro de datos de las páginas de detalle (coding/*.md y sus pares
  en es/, la/ y me/), con la fecha de la versión;
- las menciones “(version X)”, “(versión X)”, “(editio X)”, “(verſioun X)”
  que siguen a un enlace a un repositorio en esas páginas.

No escribe prosa: si a la historia de una página de detalle le falta la
versión nueva, o si la descripción de una entrada puede haber quedado
atrás, lo avisa para que se corrija a mano. La única excepción es una
versión de corrección (2.4.0 → 2.4.1, solo cambia el último número): la
línea más nueva de la historia ensancha su intervalo (“2.4.0–2.4.1”,
“14–15 Dec.”), en los cuatro idiomas, sin prosa nueva.

Después construye el sitio con Jekyll, para ver que sigue compilando, y
hace commit y push de las páginas cambiadas; GitHub Actions publica el
sitio a partir del push. --no-push se queda en el commit, y --no-commit
solo escribe las páginas, como antes.
"""

import argparse
import json
import re
import shlex
import shutil
import time
import subprocess
import sys
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass, field
from datetime import date, datetime
from pathlib import Path

if sys.version_info < (3, 14):
    sys.exit("update_versions.py needs Python 3.14 or later.")

HELP = """\
Update the version numbers of the Coding page and its detail pages, in
English, Spanish, Latin and Middle English, from the latest releases on GitHub (and the
Visual Studio Marketplace for Schematron Validator).

A detail page whose history has no line for the new version gets a
warning, to be written by hand, except for a correction release (2.4.0 to
2.4.1, only the last number changes): then the newest history line widens
its range (“2.4.0–2.4.1”, “14–15 Dec.”), in the four languages.

Then it builds the site with Jekyll (`bundle exec jekyll build`), commits
the pages it changed, and pushes them; GitHub Actions publishes the site
from the push. Version edits already in those pages, not yet committed,
go into the same commit. --no-push stops after the commit, --no-commit
after writing the pages, and --dry-run writes nothing.

--add-repo and --remove-repo change which repositories are checked (kept
in tools/update_versions.json) and do nothing else."""

ROOT = Path(__file__).resolve().parent.parent
# Repos added to or removed from the check by hand (--add-repo, --remove-repo).
REPO_LIST = ROOT / "tools" / "update_versions.json"
# Las páginas con listas de programas: la de programación y la de música y
# audio, en los cuatro idiomas. Las inglesas dan los nombres de los programas.
LIST_PAGES = ["coding.md", "es/programacion.md", "la/programmata.md", "me/engynes.md",
              "coding-audio.md", "es/audio.md", "la/musica.md", "me/glee.md"]
EN_LIST_PAGES = ["coding.md", "coding-audio.md"]
DETAIL_DIRS = {"en": "coding", "es": "es/programacion", "la": "la/programmata",
               "me": "me/engynes"}

MARKETPLACE_ITEM = "NicolasVaughan.validate-schematron"
MARKETPLACE_QUERY = "https://marketplace.visualstudio.com/_apis/public/gallery/extensionquery"
VSPACKAGE = ("https://marketplace.visualstudio.com/_apis/public/gallery/publishers/"
             "NicolasVaughan/vsextensions/validate-schematron/{}/vspackage")
USER_AGENT = "site-version-updater"

# El enlace a un repositorio, tal como se escribe en las páginas (con las
# variables de Liquid del sitio).
REPO_LINK = r"https://github\.com/\{\{ site\.github_username \}\}/([A-Za-z0-9._-]+?)"
# La línea empieza por la versión (“v1.2 · …”); antes llevaba el año delante.
ROLE_LINE = re.compile(r'(<p class="project-role">(?:[^<]*?· )?v)([0-9][0-9.]*)( ·.*?</p>)')
FACTS = re.compile(r"(<dt>(?:Version|Versión|Editio|Verſioun)</dt><dd>)(.*?)(</dd>)")
FACT_PART = re.compile(r"^(?P<label>.*?)(?P<ver>\d+(?:\.\d+)+)(?P<rest>\s*\((?P<date>[^)]*)\))$")
PROSE = re.compile(r"(\[(?P<name>[^\]]+)\]\(" + REPO_LINK + r"\)\s*\((?:version|versión|editio|verſioun) )"
                   r"(?P<ver>\d+(?:\.\d+)+)(\))")
LINK_TEXT = re.compile(r"\[([^\]]+)\]\(" + REPO_LINK + r"[/)]")
WHEN = re.compile(r'<span class="when">(.*?)(?:<br>.*?)?</span>')

MONTHS_EN = ["January", "February", "March", "April", "May", "June", "July",
             "August", "September", "October", "November", "December"]
MONTHS_ES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
             "agosto", "septiembre", "octubre", "noviembre", "diciembre"]
# Con las letras medievales de las páginas latinas (ſ, u y v según su lugar).
MONTHS_LA = ["Ianuarii", "Februarii", "Martii", "Aprilis", "Maii", "Iunii", "Iulii",
             "Auguſti", "Septembris", "Octobris", "Nouembris", "Decembris"]
# Los meses en el inglés de Chaucer (u y v según su lugar, como en los códices).
MONTHS_ME = ["Ianuarie", "Feuerer", "March", "Aprill", "May", "Iuyn", "Iuyl",
             "Auguſt", "Septembre", "Octobre", "Nouembre", "Decembre"]
# Los meses abreviados de las fechas de la historia (“14 Dec.”, “14 dic.”).
MONTHS_SHORT = {
    "en": ["Jan.", "Feb.", "Mar.", "Apr.", "May", "June", "July", "Aug.", "Sept.", "Oct.", "Nov.", "Dec."],
    "es": ["ene.", "feb.", "mar.", "abr.", "may.", "jun.", "jul.", "ago.", "sept.", "oct.", "nov.", "dic."],
    "la": ["Ian.", "Feb.", "Mart.", "Apr.", "Mai.", "Iun.", "Iul.", "Aug.", "Sept.", "Oct.", "Nou.", "Dec."],
    "me": ["Ian.", "Feb.", "Mar.", "Apr.", "May", "Iuyn", "Iuyl", "Aug.", "Sept.", "Oct.", "Nou.", "Dec."],
}
# A whole history line, its versions and its dates apart.
HISTORY_LINE = re.compile(r'(<li><span class="when">)([^<]*)<br>([^<]*)(</span>)')


def vtuple(v: str) -> tuple[int, ...]:
    return tuple(int(n) for n in v.split("."))


def clean_tag(tag: str) -> str | None:
    """'v1.4.0' -> '1.4.0'; None si la etiqueta no lleva número."""
    m = re.search(r"\d+(?:\.\d+)+|\d+$", tag)
    return m.group(0) if m else None


def roman(n: int, additive: bool = False) -> str:
    # Con additive, la forma medieval sin restas: 4 = IIII, 9 = VIIII.
    pairs = [(1000, "M"), (500, "D"), (100, "C"), (50, "L"), (10, "X"), (5, "V"), (1, "I")]
    if not additive:
        pairs += [(900, "CM"), (400, "CD"), (90, "XC"), (40, "XL"), (9, "IX"), (4, "IV")]
        pairs.sort(reverse=True)
    out = ""
    for value, sym in pairs:
        while n >= value:
            out += sym
            n -= value
    return out


def format_date(d: date, lang: str) -> str:
    """The date as the facts boxes write it in each language."""
    match lang:
        case "es":
            return f"{d.day} de {MONTHS_ES[d.month - 1]} de {d.year}"
        case "la":
            return f"die {roman(d.day)} menſis {MONTHS_LA[d.month - 1]} anni {roman(d.year)}"
        case "me":
            # Numerals in the manner of the Astrolabe: lower case, between points.
            return f"þe .{roman(d.day, True).lower()}. day of {MONTHS_ME[d.month - 1]}, .{roman(d.year, True).lower()}."
        case _:
            return f"{d.day} {MONTHS_EN[d.month - 1]} {d.year}"


# --- Consultas a los servidores -------------------------------------------

@dataclass
class Latest:
    repo: str
    version: str | None = None
    released: date | None = None
    source: str = ""
    notes: list[str] = field(default_factory=list)


def http_json(url: str, data: bytes | None = None, headers: dict | None = None):
    req = urllib.request.Request(url, data=data, headers={"User-Agent": USER_AGENT, **(headers or {})})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return None
        raise


def gh_json(path: str):
    # gh usa la sesión del usuario, así que también ve los repositorios privados.
    p = subprocess.run(["gh", "api", path], capture_output=True, text=True)
    if p.returncode != 0:
        if "404" in p.stderr or "Not Found" in p.stderr:
            return None
        raise RuntimeError(f"gh api {path}: {p.stderr.strip()}")
    return json.loads(p.stdout)


def to_date(stamp: str | None) -> date | None:
    # GitHub da las fechas en UTC: se pasan a la hora local.
    if not stamp:
        return None
    return datetime.fromisoformat(stamp.replace("Z", "+00:00")).astimezone().date()


def fetch_latest(repo: str, owner_gh: str) -> Latest:
    """La versión publicada más reciente en GitHub.

    Manda la última *release*: una etiqueta puede ser más vieja que la
    última versión publicada. Solo si no hay ninguna release se toma la
    etiqueta más alta.
    """
    res = Latest(repo)
    releases: list[tuple[tuple[int, ...], str, date | None, str]] = []
    tags: list[tuple[tuple[int, ...], str, str]] = []

    # GitHub no siempre pone primero la más nueva: se toma la versión más alta.
    gh_rel = gh_json(f"repos/{owner_gh}/{repo}/releases?per_page=20") or []
    # La lista puede tardar en mostrar una versión recién publicada; “latest” no.
    if latest_rel := gh_json(f"repos/{owner_gh}/{repo}/releases/latest"):
        gh_rel = [latest_rel] + gh_rel
    # “latest” suele estar también en la lista: cada release cuenta una vez.
    seen: set[str] = set()
    for r in gh_rel:
        if r["tag_name"] in seen:
            continue
        seen.add(r["tag_name"])
        if not r["draft"] and not r["prerelease"] and (v := clean_tag(r["tag_name"])):
            releases.append((vtuple(v), v, to_date(r["published_at"]), "GitHub"))

    for t in gh_json(f"repos/{owner_gh}/{repo}/tags?per_page=100") or []:
        if v := clean_tag(t["name"]):
            tags.append((vtuple(v), v, "GitHub tag"))

    if releases:
        # La versión más alta; desde 2026-12-01 solo hay releases en GitHub.
        best = max(releases, key=lambda r: r[0])
        res.version, res.released, res.source = best[1], best[2], best[3]
        if tags and max(tags)[0] > best[0]:
            res.notes.append(f"a newer tag exists without a release: {max(tags)[1]}")
    elif tags:
        best = max(tags)
        res.version, res.source = best[1], best[2] + " (no release)"
        res.notes.append("no release on GitHub; version taken from the tag, date unknown")
    else:
        res.notes.append("no release or tag found")
    return res


def fetch_marketplace(repo_latest: Latest) -> Latest:
    """La versión del Marketplace, o la del repositorio si ya se puede descargar."""
    body = json.dumps({"filters": [{"criteria": [{"filterType": 7, "value": MARKETPLACE_ITEM}]}],
                       "flags": 914}).encode()
    data = http_json(MARKETPLACE_QUERY, body, {"Content-Type": "application/json",
                                                "Accept": "application/json;api-version=3.0-preview.1"})
    ver = data["results"][0]["extensions"][0]["versions"][0]
    res = Latest(repo_latest.repo, clean_tag(ver["version"]), to_date(ver.get("lastUpdated")),
                 "Marketplace")
    rv = repo_latest.version
    if rv and vtuple(rv) > vtuple(res.version):
        # Una subida reciente puede descargarse antes de que el listado se actualice.
        try:
            req = urllib.request.Request(VSPACKAGE.format(rv), method="HEAD",
                                         headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=30):
                pass
            res.notes.append(f"listing says {res.version}, but {rv} is downloadable: taking {rv}")
            res.version, res.released, res.source = rv, repo_latest.released, "Marketplace (vspackage)"
        except urllib.error.HTTPError:
            res.notes.append(f"repo is at {rv}, Marketplace still serves {res.version} (kept)")
    return res


# --- La lista de repositorios añadidos y quitados ---------------------------

def load_repo_list() -> dict[str, list[str]]:
    try:
        data = json.loads(REPO_LIST.read_text(encoding="utf-8"))
    except FileNotFoundError:
        data = {}
    return {"added": data.get("added", []), "removed": data.get("removed", [])}


def save_repo_list(lst: dict[str, list[str]]) -> None:
    lst = {k: sorted(set(v)) for k, v in lst.items()}
    REPO_LIST.write_text(json.dumps(lst, indent=2) + "\n", encoding="utf-8")


def repo_hosts(repo: str, owner_gh: str) -> list[str]:
    """Whether the repository exists on GitHub."""
    return ["GitHub"] if gh_json(f"repos/{owner_gh}/{repo}") else []


def edit_repo_list(add: list[str], remove: list[str], on_pages: set[str],
                   owner_gh: str) -> int:
    lst = load_repo_list()
    status = 0
    for repo in add:
        hosts = repo_hosts(repo, owner_gh)
        if not hosts:
            print(f"{repo}: not found on GitHub ({owner_gh}); not added",
                  file=sys.stderr)
            status = 1
            continue
        # Si estaba quitado, basta con volver a ponerlo.
        if repo in lst["removed"]:
            lst["removed"].remove(repo)
            print(f"{repo}: checked again")
            continue
        elif repo in on_pages or repo in lst["added"]:
            print(f"{repo}: already checked")
            continue
        else:
            lst["added"].append(repo)
        print(f"{repo}: added")
    for repo in remove:
        if repo in lst["added"]:
            lst["added"].remove(repo)
        elif repo in on_pages and repo not in lst["removed"]:
            lst["removed"].append(repo)
        else:
            print(f"{repo}: not checked now; nothing to remove", file=sys.stderr)
            status = 1
            continue
        print(f"{repo}: removed from the check")
    save_repo_list(lst)
    return status


# --- Lectura y escritura de las páginas --------------------------------------

def site_config() -> str:
    text = (ROOT / "_config.yml").read_text(encoding="utf-8")
    return re.search(r"^github_username:\s*(\S+)", text, re.M).group(1)


def role_repo(line: str) -> str | None:
    # El repositorio es el del enlace a GitHub.
    repos = re.findall(r"github\.com/\{\{ site\.github_username \}\}/([A-Za-z0-9._-]+)", line)
    return repos[0] if repos else None


def entry_names(text: str) -> dict[str, str]:
    """Repo -> nombre mostrado, tomado del título más cercano antes de cada línea de versión."""
    names = {}
    heads = [(m.start(), m.group(2)) for m in
             re.finditer(r"<h([234])[^>]*><a [^>]*>(.*?)</a></h\1>", text, re.S)]
    for role in re.finditer(r'<p class="project-role">.*?</p>', text, re.S):
        title = [h for pos, h in heads if pos < role.start()]
        if title and (repo := role_repo(role.group(0))):
            # Tarjetas y programas acompañantes (h3, h4) cuentan igual.
            names[repo] = re.sub(r"<[^>]+>", "", title[-1]).split(":")[0].strip()
    return names


def front_matter(text: str, key: str) -> str | None:
    m = re.search(rf"^{key}:\s*(.+)$", text.split("---", 2)[1] if text.startswith("---") else "", re.M)
    return m.group(1).strip() if m else None


def detail_pages() -> dict[str, dict[str, Path]]:
    """ref -> {idioma: archivo}, para cada página de detalle."""
    pages: dict[str, dict[str, Path]] = {}
    for lang, d in DETAIL_DIRS.items():
        for p in sorted((ROOT / d).glob("*.md")):
            if ref := front_matter(p.read_text(encoding="utf-8"), "ref"):
                pages.setdefault(ref, {})[lang] = p
    return pages


def covered_by_history(text: str, version: str) -> bool:
    """¿Nombra la historia de la página esta versión, sola o dentro de un intervalo?"""
    v = vtuple(version)
    for when in WHEN.findall(text):
        for part in re.split(r",\s*", when):
            nums = re.findall(r"\d+(?:\.\d+)+", part)
            if len(nums) == 1 and vtuple(nums[0]) == v:
                return True
            if len(nums) == 2 and "–" in part and vtuple(nums[0]) <= v <= vtuple(nums[1]):
                return True
    return False


# --- Fechas de la historia y fusión de las versiones de corrección -----------

def unroman(s: str) -> int | None:
    """'XIV' o '.xiiii.' -> 14; None si no es un número romano."""
    vals = {"i": 1, "v": 5, "x": 10, "l": 50, "c": 100, "d": 500, "m": 1000}
    s = s.strip(".").lower()
    if not s or any(ch not in vals for ch in s):
        return None
    total = 0
    for i, ch in enumerate(s):
        # Subtractive pairs (IV, IX) only in the Latin pages; the additive ones never have them.
        total += -vals[ch] if i + 1 < len(s) and vals[ch] < vals[s[i + 1]] else vals[ch]
    return total


def short_day(day: int, lang: str) -> str:
    # El día como lo escribe la historia de cada idioma.
    match lang:
        case "la":
            return roman(day)
        case "me":
            return f".{roman(day, True).lower()}."
        case _:
            return str(day)


def short_date_range(start: date, end: date, lang: str) -> str:
    """“13–15 Dec.”, “XIII–XV Dec.”, “.xiii.–.xv. Dec.”; “30 Nov.–1 Dec.” entre dos meses."""
    month = MONTHS_SHORT[lang]
    if start == end:
        return f"{short_day(end.day, lang)} {month[end.month - 1]}"
    if start.month == end.month:
        return f"{short_day(start.day, lang)}–{short_day(end.day, lang)} {month[end.month - 1]}"
    return (f"{short_day(start.day, lang)} {month[start.month - 1]}–"
            f"{short_day(end.day, lang)} {month[end.month - 1]}")


def history_start(text: str, lang: str, year: int) -> date | None:
    """La primera fecha de una línea de la historia; None si no se entiende (p. ej. con año)."""
    left = text.split("–")[0].split()
    months = [m.lower() for m in MONTHS_SHORT[lang]]
    # El mes del principio, o el del final si la línea es “13–15 Dec.”.
    tokens = text.replace("–", " ").split()
    # Una línea que lleva el año (“24 Nov. 2026”) es vieja: no se toca.
    if not tokens or any(re.fullmatch(r"\d{4}|\.?m[mdclxvi]*\.?", tok, re.I) for tok in tokens):
        return None
    day = int(left[0]) if left[0].isdigit() else unroman(left[0])
    month_word = left[1] if len(left) > 1 else tokens[-1]
    if day is None or month_word.lower() not in months:
        return None
    try:
        return date(year, months.index(month_word.lower()) + 1, day)
    except ValueError:
        return None


def merge_patch_release(text: str, version: str, released: date | None, lang: str) -> str | None:
    """Ensancha la última línea de la historia para una versión de corrección.

    Si la línea más nueva acaba en 2.4.0 y la versión nueva es 2.4.1 (solo
    cambia el último número), “2.4.0 · 14 Dec.” pasa a ser “2.4.0–2.4.1 ·
    14–15 Dec.”, sin prosa nueva. Devuelve el texto cambiado, o None si no
    se puede (no es una corrección, falta la fecha, la línea no se entiende).
    """
    new = vtuple(version)
    if len(new) < 3 or released is None:
        return None
    # The newest line that names only versions (not “Android 2.0–2.2”).
    best = None
    for m in HISTORY_LINE.finditer(text):
        nums = re.findall(r"\d+(?:\.\d+)+", m.group(2))
        if not nums or re.sub(r"[\d.–\s]", "", m.group(2)):
            continue
        top = max(vtuple(n) for n in nums)
        if best is None or top > best[1]:
            best = (m, top)
    if best is None:
        return None
    m, top = best
    # Solo la corrección inmediata de la misma serie: 2.4.0 o 2.4.0–2.4.1 → 2.4.x mayor.
    if len(top) != len(new) or top[:-1] != new[:-1] or top >= new:
        return None
    first = re.findall(r"\d+(?:\.\d+)+", m.group(2))[0]
    start = history_start(m.group(3), lang, released.year)
    if start is None or start > released:
        return None
    line = (f"{m.group(1)}{first}–{version}<br>"
            f"{short_date_range(start, released, lang)}{m.group(4)}")
    return text[:m.start()] + line + text[m.end():]


# --- Construir, commit y push --------------------------------------------------

def run(cmd: list[str]) -> int:
    """Corre una orden en la raíz del sitio, mostrándola y con su salida tal cual."""
    print("$ " + shlex.join(cmd), flush=True)
    return subprocess.run(cmd, cwd=ROOT).returncode


def git_out(*args: str) -> str:
    # La salida de git, sin mostrarla; vacía si git falla.
    r = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    return r.stdout.strip() if r.returncode == 0 else ""


def pending_pages(pages: list[str]) -> list[str]:
    """Las páginas del script con cambios sin commit (git status)."""
    dirty = set(git_out("diff", "--name-only", "HEAD").splitlines())
    return [rel for rel in pages if rel in dirty]


def committed_summary(pages: list[str], names: dict[str, str]) -> list[str]:
    """“py-x 1.2” por cada versión que cambia respecto de HEAD, en las páginas inglesas."""
    found: dict[str, str] = {}

    def versions(rel: str, text: str) -> dict[str, str]:
        # Nombre visible → versión, de las tres partes que el script escribe.
        out = {}
        for m in ROLE_LINE.finditer(text):
            if repo := role_repo(m.group(0)):
                out[names.get(repo, repo)] = m.group(2)
        if f := FACTS.search(text):
            ref = front_matter(text, "ref") or rel
            for i, part in enumerate(f.group(2).split("; ")):
                if pm := FACT_PART.match(part):
                    out[names.get(ref, ref) if i == 0 else pm.group("label").strip()] = pm.group("ver")
        for m in PROSE.finditer(text):
            out[m.group("name")] = m.group("ver")
        return out

    # Only the English pages: the other languages carry the same numbers.
    for rel in pages:
        if rel not in EN_LIST_PAGES and not rel.startswith(DETAIL_DIRS["en"] + "/"):
            continue
        old = versions(rel, git_out("show", f"HEAD:{rel}"))
        for name, ver in versions(rel, (ROOT / rel).read_text(encoding="utf-8")).items():
            if old.get(name) not in (None, ver):
                found[name] = ver
    return [f"{n} {v}" for n, v in found.items()]


def commit_message(versions: list[str], merged: dict[str, str]) -> str:
    """El mensaje del commit: las versiones nuevas y las historias ensanchadas."""
    parts = []
    if versions:
        parts.append(f"update versions ({', '.join(versions)})")
    if merged:
        parts.append("history lines widened to " + ", ".join(f"{n} {v}" for n, v in merged.items()))
    return "Coding page: " + ("; ".join(parts) or "update versions")


def publish(pages: list[str], names: dict[str, str], push: bool, merged: dict[str, str]) -> int:
    """Construye el sitio, hace commit de las páginas y, si se pide, push."""
    # Jekyll first: a page that no longer builds is never committed.
    print("\n==> Build the site")
    if run(["bundle", "exec", "jekyll", "build"]) != 0:
        print("error: the site does not build; nothing committed (the pages stay written)", file=sys.stderr)
        return 1

    print("\n==> Commit")
    message = commit_message(committed_summary(pages, names), merged)
    if run(["git", "add", "--", *pages]) != 0 or run(["git", "commit", "-q", "-m", message]) != 0:
        print("error: the commit failed", file=sys.stderr)
        return 1
    print(git_out("log", "--oneline", "-1"))
    if not push:
        print("\nNot pushed (--no-push): `git push` publishes it.")
        return 0

    print("\n==> Push")
    if run(["git", "push"]) != 0:
        print("error: the push failed; the commit is kept, `git push` tries again", file=sys.stderr)
        return 1
    # GitHub Actions publica el sitio. Su ejecución tarda unos segundos en
    # aparecer: se busca la de este commit, no la anterior.
    url, head = "", git_out("rev-parse", "HEAD")
    for _ in range(10 if shutil.which("gh") else 0):
        r = subprocess.run(["gh", "run", "list", "--workflow", "pages.yml", "--limit", "5",
                            "--json", "url,headSha"], cwd=ROOT, capture_output=True, text=True)
        try:
            url = next((x["url"] for x in json.loads(r.stdout or "[]") if x["headSha"] == head), "")
        except json.JSONDecodeError:
            break
        if url:
            break
        time.sleep(2)
    print("\nPushed. GitHub Actions now publishes the site" + (f": {url}" if url else "."))
    return 0


@dataclass
class Change:
    name: str
    old: str
    new: str


def main() -> int:
    ap = argparse.ArgumentParser(description=HELP, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("-n", "--dry-run", action="store_true",
                    help="only report what would change; write nothing")
    ap.add_argument("--no-commit", action="store_true",
                    help="write the pages, but do not build, commit or push")
    ap.add_argument("--no-push", action="store_true",
                    help="build and commit, but do not push")
    ap.add_argument("--add-repo", action="append", default=[], metavar="REPO",
                    help="also check REPO (on GitHub); can be repeated")
    ap.add_argument("--remove-repo", action="append", default=[], metavar="REPO",
                    help="stop checking REPO; can be repeated")
    ap.add_argument("repos", nargs="*", metavar="REPO",
                    help="check only these repositories (default: every one on the pages)")
    args = ap.parse_args()
    publishing = not (args.dry_run or args.no_commit or args.add_repo or args.remove_repo)

    # Antes de leer las páginas, traer lo que haya en GitHub, para que el
    # push no choque después con commits hechos en otra máquina.
    if publishing:
        print("==> Bring the site up to date with GitHub")
        if run(["git", "pull", "--ff-only", "--quiet"]) != 0:
            print("error: `git pull --ff-only` failed; nothing changed", file=sys.stderr)
            return 1

    owner_gh = site_config()
    files = {rel: (ROOT / rel).read_text(encoding="utf-8") for rel in LIST_PAGES}
    details = detail_pages()
    for langs in details.values():
        for p in langs.values():
            files[str(p.relative_to(ROOT))] = p.read_text(encoding="utf-8")
    original = dict(files)

    # Todos los repositorios que nombran las páginas, con su nombre visible.
    names = {}
    for rel in EN_LIST_PAGES:
        names.update(entry_names(files[rel]))
    marketplace_repo = None
    for rel in EN_LIST_PAGES:
        for line in ROLE_LINE.finditer(files[rel]):
            if "marketplace.visualstudio.com" in line.group(0):
                marketplace_repo = role_repo(line.group(0))
    for ref, langs in details.items():
        text = files[str(langs["en"].relative_to(ROOT))] if "en" in langs else ""
        names.setdefault(ref, ref)
        for m in PROSE.finditer(text):
            names.setdefault(m.group(3), m.group("name"))
        for txt, repo in LINK_TEXT.findall(text):
            if FACTS.search(text) and txt in FACTS.search(text).group(2):
                names.setdefault(repo, txt)
    on_pages = set(names)
    if args.add_repo or args.remove_repo:
        return edit_repo_list(args.add_repo, args.remove_repo, on_pages, owner_gh)

    # Lo añadido se comprueba aunque no esté en las páginas; lo quitado, nunca.
    lst = load_repo_list()
    repos = sorted((on_pages | set(lst["added"])) - set(lst["removed"]))
    if lst["removed"]:
        print("Not checked (removed): " + ", ".join(sorted(lst["removed"])), file=sys.stderr)
    if args.repos:
        unknown = set(args.repos) - set(repos)
        if unknown:
            print("Not checked: " + ", ".join(sorted(unknown)), file=sys.stderr)
            return 2
        repos = [r for r in repos if r in args.repos]

    print(f"Checking {len(repos)} repositor{'y' if len(repos) == 1 else 'ies'}…", file=sys.stderr)
    with ThreadPoolExecutor(max_workers=8) as pool:
        latest = dict(zip(repos, pool.map(lambda r: fetch_latest(r, owner_gh), repos)))
    if marketplace_repo in latest:
        latest[marketplace_repo] = fetch_marketplace(latest[marketplace_repo])

    changes: dict[str, Change] = {}
    warnings: list[str] = []
    merged_lines: list[str] = []
    merged_names: dict[str, str] = {}   # programa → versión de corrección fusionada

    def bump(repo: str, old: str) -> str:
        lt = latest.get(repo)
        if not lt or not lt.version or vtuple(lt.version) <= vtuple(old):
            if lt and lt.version and vtuple(lt.version) < vtuple(old):
                warnings.append(f"{repo}: page says {old}, newest release is {lt.version} (kept)")
            return old
        changes.setdefault(repo, Change(names.get(repo, repo), old, lt.version))
        return lt.version

    # 1. La línea de cada entrada de la lista.
    for rel in LIST_PAGES:
        files[rel] = ROLE_LINE.sub(
            lambda m: m.group(1) + (bump(r, m.group(2)) if (r := role_repo(m.group(0))) else m.group(2))
                      + m.group(3), files[rel])

    # 2. El recuadro de datos y las menciones en prosa de las páginas de detalle.
    for ref, langs in details.items():
        en_text = files[str(langs["en"].relative_to(ROOT))] if "en" in langs else ""
        # Las partes del recuadro, en el orden de la página en inglés: la
        # primera es el programa de la página; las demás se reconocen por el
        # texto de los enlaces (p. ej. “Slowdown for Android”).
        links = {txt: repo for txt, repo in LINK_TEXT.findall(en_text)}
        facts = FACTS.search(en_text)
        part_repos = []
        if facts:
            for i, part in enumerate(facts.group(2).split("; ")):
                label = FACT_PART.match(part).group("label").strip() if FACT_PART.match(part) else ""
                part_repos.append(ref if i == 0 else links.get(label))

        for lang, path in langs.items():
            rel = str(path.relative_to(ROOT))
            text = files[rel]

            def new_facts(m: re.Match) -> str:
                parts = m.group(2).split("; ")
                for i, part in enumerate(parts):
                    pm = FACT_PART.match(part)
                    repo = part_repos[i] if i < len(part_repos) else None
                    if not pm or not repo:
                        continue
                    new = bump(repo, pm.group("ver"))
                    if new != pm.group("ver"):
                        d = latest[repo].released
                        when = format_date(d, lang) if d else pm.group("date")
                        if not d:
                            warnings.append(f"{rel}: no release date for {repo} {new}; old date kept")
                        parts[i] = f"{pm.group('label')}{new} ({when})"
                return m.group(1) + "; ".join(parts) + m.group(3)

            text = FACTS.sub(new_facts, text)
            text = PROSE.sub(lambda m: m.group(1) + bump(m.group(3), m.group("ver")) + m.group(5), text)
            files[rel] = text

            # La historia es prosa: se escribe a mano y aquí solo se avisa.
            # Se mira la versión del recuadro, sea de esta pasada o escrita
            # antes sin su línea. A correction release (2.4.0 → 2.4.1) needs no
            # new prose: the newest line just widens its range of versions.
            f = FACTS.search(text)
            pm = FACT_PART.match(f.group(2).split("; ")[0]) if f else None
            if pm and not covered_by_history(text, pm.group("ver")):
                lt = latest.get(ref)
                released = lt.released if lt and lt.version == pm.group("ver") else None
                merged = merge_patch_release(text, pm.group("ver"), released, lang)
                if merged is not None:
                    files[rel] = text = merged
                    merged_lines.append(f"{rel}: the history line now reaches {pm.group('ver')}")
                    merged_names[names.get(ref, ref)] = pm.group("ver")
                else:
                    warnings.append(f"{rel}: the history has no line for {pm.group('ver')}; add it by hand")

    # --- Informe ---
    width = max((len(names.get(r, r)) for r in repos), default=10)
    for r in repos:
        lt = latest[r]
        if r in changes:
            shown = f"{changes[r].old} → {changes[r].new}"
        elif r in on_pages:
            shown = f"{lt.version or '?'}  ok"
        else:
            # Repos added by hand: nothing on the pages to update.
            shown = f"{lt.version or '?'}  (not on the pages)"
        print(f"{names.get(r, r):<{width}}  {shown:<21} {lt.source}")
        for note in lt.notes:
            print(f"{'':<{width}}    note: {note}")
    for line in merged_lines:
        print("merged:  " + line)
    for w in warnings:
        print("warning: " + w)
    # Las descripciones de las entradas tampoco se tocan: se recuerda revisarlas.
    listed = {role_repo(m.group(0)) for rel in EN_LIST_PAGES
              for m in ROLE_LINE.finditer(original[rel])}
    for r, c in changes.items():
        if r in listed:
            print(f"check:   {c.name}: does its description on the Coding or audio page still fit {c.new}?")

    changed = [rel for rel in files if files[rel] != original[rel]]
    # Edits of the pages not yet committed (an earlier run with --no-commit,
    # or by hand) go into the same commit.
    earlier = [rel for rel in pending_pages(list(files)) if rel not in changed]
    if not changed and not (publishing and earlier):
        print("\nEverything is up to date.")
        if earlier:
            print("Not committed yet: " + ", ".join(earlier))
        return 0
    if args.dry_run:
        print("\nWould change: " + ", ".join(changed))
    elif changed:
        for rel in changed:
            (ROOT / rel).write_text(files[rel], encoding="utf-8")
        print("\nChanged: " + ", ".join(changed))
    if not publishing:
        message = commit_message([f"{c.name} {c.new}" for c in changes.values()], merged_names)
        print(f"\nSuggested commit message:\n  {message}")
        return 0
    if earlier:
        print("Also committed, edited before this run: " + ", ".join(earlier))
    return publish(changed + earlier, names, push=not args.no_push, merged=merged_names)


if __name__ == "__main__":
    sys.exit(main())
