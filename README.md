# sptm-txm-diff

Static diff of Apple's **SPTM** (Secure Page Table Monitor) and **TXM**
(Trusted Execution Monitor) for `iPhone14,7` (A15, SoC `t8110`), covering the
whole build chain from iOS 27.0 beta 1 up through 27.3.

Both binaries are stripped arm64e release builds — no symbol table, just one
entry (`__start`) in SYMTAB. So this isn't a symbol dump; it's scripts +
already-generated reports that pull out what's actually recoverable: function
names from `__FUNCTION__` literals baked into assert/panic calls, the list of
source files touched, the literal assert conditions, embedded build
versions, plus a rough instruction-level diff on top (Capstone + mnemonic
hashing per code block).

## Start here

[`reports/00_SUMMARY.md`](reports/00_SUMMARY.md) — the whole chain at a
glance: build order, which steps are byte-identical, per-step change counts,
and an alphabetical list of every identifier recovered.

Then:

- [`reports/sptm_chain_diff.md`](reports/sptm_chain_diff.md) — full
  step-by-step SPTM diff.
- [`reports/txm_chain_diff.md`](reports/txm_chain_diff.md) — same for TXM.
- [`reports/METHODOLOGY.md`](reports/METHODOLOGY.md) — how names were
  recovered, how build order was determined, and what this method can't do.

## Layout

```
reports/            the Markdown reports above
data/cache/         JSON snapshots pulled from each binary (section sizes,
                     source_version, every string sorted by category, code
                     block hashes) — the Apple binaries themselves aren't
                     here, they're proprietary firmware
tools/              the scripts that produced all of it
```

## Recomputing it yourself

You'll need your own copies of `sptm.t8110.release` and
`txm.iphoneos.release` pulled from the matching IPSWs.

```bash
pip install -r tools/requirements.txt

python3 tools/snapshot.py /path/to/sptm.t8110.release data/cache/sptm_<build>.json
python3 tools/snapshot.py /path/to/txm.iphoneos.release data/cache/txm_<build>.json

# once data/cache/ has a snapshot for every build listed in tools/diffgen.py:
cd tools
python3 diffgen.py sptm
python3 diffgen.py txm
python3 summary.py
```

`SPTM_CACHE_DIR` / `SPTM_REPORTS_DIR` env vars override the default paths.

## License

`tools/` is MIT, see [`LICENSE`](LICENSE). `reports/` and `data/cache/` are
facts pulled out of the binaries by static analysis — names, strings, sizes,
hashes — Apple's own code stays Apple's.

---

## Pushing this to GitHub (no computer, phone only)

1. On github.com (the app or mobile browser works), tap **New repository**.
   Give it a name, leave "Initialize with README" **unchecked** (you already
   have one), and create it — don't add anything else yet.
2. Unzip the archive you were given on your phone (any file manager with zip
   support does this — Files app on iOS, or any Android file manager).
3. Open the new empty repo's page and use **Add file → Upload files**.
   - On desktop Chrome/Edge you can drag the whole `repo` folder in one go
     and GitHub keeps the folder structure.
   - On a phone, GitHub's uploader usually only takes files, not folders, so
     go one folder at a time: open `reports/`, select its files, upload,
     commit; then `tools/`; then `data/cache/` (30 files — it'll let you
     select them all at once); then the three root files (`README.md`,
     `LICENSE`, `.gitignore`).
4. Each upload is its own commit — that's fine, there's no requirement to
   land it all in one commit from the web UI.

If you get to an actual computer before doing any of this, it's simpler:
the zip already has a `.git` folder with the full history in it, so you can
just unzip, `cd` in, and:

```bash
git remote add origin https://github.com/<your-username>/<repo-name>.git
git push -u origin master
```

That carries over the real commit history instead of flattening it into web
uploads.

## Handing it off to the Asuka4scape team

GitHub doesn't transfer a repo straight to a *team* — teams only exist
inside an organization, and a repo transfer target is always a user or an
organization account. So it's two steps:

1. **Transfer the repo to the organization.** On the repo page: **Settings
   → scroll to the bottom → Danger Zone → Transfer ownership**. Type the
   organization's name (`Asuka4scape`, or whatever its exact GitHub org
   handle is) as the new owner and confirm. You'll need to actually be able
   to add repos to that org for this to go through — if you're not an owner/
   admin there, whoever runs it needs to either do the transfer themselves
   or bump your org role first.
2. **Give the Asuka4scape Team access to it.** Once the repo lives under the
   org: go to the org's page → **Teams** → open the **Asuka4scape Team** →
   **Repositories** tab → **Add repository**, pick this one, and set its
   permission level (Read / Write / Admin, whatever fits). This is what
   actually puts it in front of everyone on that team — the transfer alone
   only moves ownership, it doesn't hand the repo to a specific team inside
   the org.

If you'd rather not transfer ownership outright, the lighter option is
**Settings → Collaborators and teams** on the repo (while it's still yours)
and add the Asuka4scape Team there directly — same end result for day-to-day
use, you just keep formal ownership.
