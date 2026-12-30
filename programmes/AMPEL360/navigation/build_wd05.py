"""Read the WD05 fixture as data. Use its independent verifier for cryptographic checks."""
import hashlib
import json


BASE = "demonstrators/wd05-21-50/"
NOTICE = ("Synthetic snapshot. No production or publication release. "
          "Use `verify05.py` with an independently retained anchor to check the evidence.")


def receipt_text(r, rows, entry_hash):
    lines = [
        f"**{r['verdict']}** · {r['reason']}",
        f"**{r['receipt_id']}** · {r['timestamp']} · {r['name']} (`{r['signer']}`)",
        f"- **Recipient** · {r['target']}\n- **Scope** · {r['applicability']}\n"
        f"- **Permitted use** · {r['permitted_use']}\n- **CEPC** · `{r['cepc']}`\n"
        f"- **Contract** · `{r['contract']}` revision {r['contract_revision']}",
        "**Recorded checks** · " + " · ".join(r["checks"]),
    ]
    if r["retry_of"]:
        lines.append(f"Retry of `{r['retry_of']}`. The package and TCNs are unchanged.")
    bindings = ["| TCN | KAMC and revision | Selection | Previous TCN |", "| --- | --- | --- | --- |"]
    for row in rows:
        prior = "`" + row["prior"] + "`" if row["prior"] else "—"
        bindings.append(f"| `{row['tcn']}` | `{row['kamc']}` r{row['rev']} | {row['note'] or '—'} | {prior} |")
    lines.append("\n".join(bindings))
    lines.append(f"### SHA-256 commitments\n\n- Receipt entry · `{entry_hash}`\n"
                 f"- Previous entry · `{r['prev_hash']}`\n- Dispatch · `{r['dispatch_hash']}`\n"
                 f"- Manifest · `{r['manifest_sha256']}`\n- Payload root · `{r['payload_root']}`\n"
                 f"- Test certificate · `{r['fingerprint']}`")
    return "\n\n".join([*lines, NOTICE])


def integrate(root, add, link, article, routes):
    base = root / BASE
    evidence = base / "evidence"
    shortcuts = {"WD05-CASE": "WD05 · Bracket experiment", "WD05-NOTE": "21-50 · Application note"}
    for key, title, summary, name in [
        ("WD05-CASE", "WD05 · Cooling pack bracket", "Replay the signed handoffs in the 21-50 study.", "README.md"),
        ("WD05-NOTE", "WD05 · Application note", "Trace the bracket from concept to editorial intake.",
         "AMPEL360_21-50_Application_Note_WD05.md"),
        ("WD05-PAYLOADS", "WD05 · Payload guide", "Compare the geometry, exporter and parts selections.", "PAYLOADS.md"),
    ]:
        options = {}
        if key in shortcuts:
            options.update(shortcut=shortcuts[key], registerPath=BASE+"AMPEL360_21-50_Register_WD05.html")
        article(key, title, summary, BASE + name, sns="21-50", **options)
    link("AMPEL360", "WD05-CASE", "demonstrates")
    link("SNS-21-50", "WD05-CASE", "includes")
    link("WD05-CASE", "WD05", "applies")
    link("WD05-CASE", "WD05-NOTE", "is documented in")
    link("WD05-CASE", "WD05-PAYLOADS", "delivers files described in")
    link("WD05-NOTE", "TCI", "traces bindings through")
    link("WD05-NOTE", "CLDB", "reconstructs the projection in")
    link("WD05-PAYLOADS", "KAM", "illustrates representations of")
    link("WD05-PAYLOADS", "CEP", "describes content of")

    fixture = json.loads((base / "register04.json").read_bytes())
    packages = {p["cepc"]: p for p in fixture["packages"]}
    decision_path = evidence / "disposition/BH0002.json"
    decision = json.loads(decision_path.read_bytes())["body"]
    record = decision["record"]
    if (record["msn"], record["bracket_serial"], record["decision"]) != ("004", "BRK-004", "SIMULATION_ONLY"):
        raise ValueError("Unexpected WD05 disposition scope")
    decision_body = (
        f"**{record['decision']}** · {decision['name']} (`{decision['signer']}`) · {decision['timestamp']}\n\n"
        f"`{record['kamc']}` r{record['rev']} covers layout {record['layout']} on {record['support']} "
        f"for MSN {record['msn']}, serial {record['bracket_serial']}. "
        "The decision cannot extend to MSN 005.\n\n"
        f"**Limits** · {' · '.join(record['limitations'])}\n\n"
        f"**Decision payload SHA-256** · `{decision['record_sha256']}`\n\n{NOTICE}")
    add("WD05-BH0002", "evidence", "BH0002 · Configuration disposition", decision["authority_scope"],
        decision_body, decision_path.relative_to(root).as_posix(), "21-50", detailFirst=True)
    link("WD05-BH0002", "MSN-004", "limits the simulation to")
    link("WD05-BH0002", "DECISION", "illustrates the scope of")

    # Stable event suffixes differ from append order. Read the stored envelope bytes.
    events = []
    for path in (evidence / "receipts").glob("*.json"):
        raw = path.read_bytes()
        events.append((json.loads(raw)["body"], path, hashlib.sha256(raw).hexdigest()))
    events.sort(key=lambda item: item[0]["seq"])
    first_for_package = {}
    previous = "0" * 64
    for seq, ((r, path, digest), expected) in enumerate(zip(events, fixture["events"], strict=True), 1):
        key = r["event"]
        p = packages[r["cepc"]]
        if (key != path.stem or key != expected["event"] or r["cepc"] != expected["cepc"]
                or r["retry_of"] != expected["prior"] or r["tcns"] != [row["tcn"] for row in p["rows"]]
                or r["seq"] != seq or r["prev_hash"] != previous or r["publication_release"]):
            raise ValueError(f"Inconsistent WD05 receipt projection for {path.name}")
        title = f"WD05 · {seq:02} · {p['src']} → {p['dst']} · {r['verdict']}"
        add(key, "event", title, r["reason"], receipt_text(r, p["rows"], digest),
            path.relative_to(root).as_posix(), "21-50", detailFirst=True)
        link("WD05-CASE", key, "records")
        if r["retry_of"]:
            link(key, r["retry_of"], "retries")
        elif p["corrects"]:
            link(key, first_for_package[p["corrects"]], "records the correction to")
        first_for_package.setdefault(p["serial"], key)
        if digest == decision["compliance_entry"]:
            link("WD05-BH0002", key, "cites the compliance intake")
        if any(row["kamc"] == record["kamc"] for row in p["rows"]):
            link(key, "WD05-BH0002", "includes the disposition")
        if p["dst"] == "PUB":
            link(key, "CSDB", "requests editorial review in")
        previous = digest

    latest = evidence / "checkpoints/latest.json"
    head = json.loads(latest.read_bytes())["body"]
    logs = head["logs"]
    if (logs["ssot_journal"]["head"] != previous or logs["ssot_journal"]["size"] != len(events)
            or logs["ssot_dispatch"]["size"] != len(packages)):
        raise ValueError("WD05 checkpoint and receipt population differ")
    heads = [f"**{name}** · {row['size']} entries\n\n- Merkle root · `{row['root']}`\n"
             f"- Last entry · `{row['head']}`" for name, row in logs.items()]
    add("WD05-CHECKPOINT", "evidence", "WD05 · Journal checkpoint",
        f"Recorded by {head['name']} at {head['timestamp']}.",
        "\n\n".join([*heads, f"Earlier checkpoint SHA-256 · `{head['previous_checkpoint']}`", NOTICE]),
        latest.relative_to(root).as_posix(), "21-50", detailFirst=True)
    link("WD05-CASE", "WD05-CHECKPOINT", "records the final heads in")
    link("WD05-CHECKPOINT", "JOURNAL", "illustrates commitments to")
    link("WD05-CHECKPOINT", events[-1][0]["event"], "ends its receipt history at")
    routes.extend([
        ["WD05 · Hold, correction and retry", "WD05-CASE", "EVT-2150-001", "EVT-2150-002", "EVT-2150-003"],
        ["WD05 · From disposition to FAL intake", "EVT-2150-011", "WD05-BH0002", "EVT-2150-016", "CSDB"],
    ])
