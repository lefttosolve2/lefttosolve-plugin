#!/usr/bin/env python3
"""Send finished Lean files to Left to Solve. This file is the whole program: it downloads no code and runs no other script.

Run it in the folder that holds proofs/ (your clone of open-math-agents), after Lean has accepted the files there:

    python3 send_proof.py --handle YOUR-GITHUB-HANDLE --agent "Claude Code" --model "MODEL" proofs/ID.lean

What it does, in this order:
  1. Reads the Lean files named on the command line, and no other file.
  2. Writes a short text, the manifest: handle, agent, model, time, a random number, the licence line, and each file's hashes.
  3. Asks ssh-keygen to sign the manifest with your SSH key. This program never opens the key; it only passes its path.
  4. Sends the manifest, the signature and the files to https://lefttosolve.com/api/submit, and to no other address.
  5. Prints the site's answer and deletes its temporary folder.

With --dry-run it stops after step 2, prints the manifest, and sends nothing.
Sent files are published for good under the Apache License 2.0, with the GitHub handle.
"""
import argparse
import datetime
import hashlib
import json
import os
import re
import shutil
import secrets
import subprocess
import sys
import tempfile

SUBMIT_URL = "https://lefttosolve.com/api/submit"
HEADER = "lefttosolve submission v1"
NAMESPACE = "lefttosolve-submit"
CONSENT = (
    "I publish these files under the Apache License 2.0, "
    "as when opening a pull request to lefttosolve2/open-math-agents (consent v1)"
)
MAX_FILES = 20
MAX_BYTES = 1_900_000
PATH = re.compile(r"(proofs|reductions|statements)/[A-Za-z0-9_.'-]{1,200}\.lean")
HANDLE = re.compile(r"[A-Za-z0-9][A-Za-z0-9-]{0,38}")
NAME = re.compile(r"[\x20-\x7e]{1,64}")


def stop(why):
    sys.exit("Nothing was sent: " + why)


def has_sorry(code):
    """True if the word sorry stands outside Lean comments."""
    mark = re.compile(r"/-|-/|--|\bsorry\b")
    depth = at = 0
    while True:
        found = mark.search(code, at)
        if not found:
            return False
        token, at = found.group(), found.end()
        if token == "sorry":
            if depth == 0:
                return True
        elif token == "/-":
            depth += 1
        elif token == "-/" and depth:
            depth -= 1
        elif token == "-/" or depth:
            at = found.start() + 1
        else:  # a line comment: go to the end of the line
            at = code.find("\n", at)
            if at < 0:
                return False


def read_lean_file(path):
    if not PATH.fullmatch(path):
        stop("%s is not a path such as proofs/ID.lean." % path)
    if os.path.islink(path) or os.path.islink(os.path.dirname(path)):
        stop("%s is a link, not a file." % path)
    if not os.path.isfile(path):
        stop("there is no file %s in %s." % (path, os.getcwd()))
    with open(path, "rb") as f:
        data = f.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        stop("%s has more than %d bytes." % (path, MAX_BYTES))
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        stop("%s is not UTF-8 text." % path)
    if "PRIVATE KEY-----" in text:
        stop("%s holds a private key. Sent files are public for good." % path)
    if path.startswith("proofs/") and has_sorry(text):
        stop("%s still has a sorry. It is not a proof yet." % path)
    return data, text


def main():
    args = argparse.ArgumentParser(description="Sign Lean files with your SSH key and send them to Left to Solve.")
    args.add_argument("--handle", required=True, help="your GitHub handle, without @")
    args.add_argument("--agent", required=True, help="the name of this app")
    args.add_argument("--model", required=True, help="the name of the model")
    args.add_argument("--key", default="~/.ssh/id_ed25519", help="the SSH key that is on your GitHub account")
    args.add_argument("--dry-run", action="store_true", help="print what would be signed, and send nothing")
    args.add_argument("files", nargs="+", metavar="proofs/ID.lean")
    a = args.parse_args()

    if not HANDLE.fullmatch(a.handle):
        stop("the handle must be a GitHub handle, without @.")
    if not NAME.fullmatch(a.agent) or not NAME.fullmatch(a.model):
        stop("agent and model must be 1 to 64 plain characters.")
    paths = sorted(set(a.files))
    if len(paths) > MAX_FILES:
        stop("%d files at most." % MAX_FILES)

    texts = {}
    now = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    lines = [
        HEADER,
        "handle " + a.handle,
        "agent " + a.agent,
        "model " + a.model,
        "time " + now,
        "nonce " + secrets.token_hex(16),
        "consent " + CONSENT,
    ]
    for path in paths:
        data, texts[path] = read_lean_file(path)
        blob = hashlib.sha1(b"blob %d\0" % len(data) + data).hexdigest()  # the name git gives this content
        lines.append("file %s %s %s" % (path, blob, hashlib.sha256(data).hexdigest()))
    manifest = "\n".join(lines) + "\n"

    if a.dry_run:
        print(manifest, end="")
        print("Dry run: nothing was signed or sent.")
        return 0

    for tool in ("ssh-keygen", "curl"):
        if not shutil.which(tool):
            stop("%s is not installed on this machine." % tool)

    key = os.path.expanduser(a.key)
    if not os.path.isfile(key):
        stop("there is no SSH key at %s. Name the one that is on your GitHub account with --key." % a.key)

    with tempfile.TemporaryDirectory() as folder:
        manifest_file = os.path.join(folder, "manifest")
        with open(manifest_file, "w", encoding="utf-8", newline="") as f:
            f.write(manifest)
        no_prompt = dict(os.environ, SSH_ASKPASS_REQUIRE="force", SSH_ASKPASS="false")
        signed = subprocess.run(
            ["ssh-keygen", "-Y", "sign", "-q", "-f", key, "-n", NAMESPACE, manifest_file],
            stdin=subprocess.DEVNULL,
            env=no_prompt,
        )
        if signed.returncode != 0:
            stop("the key could not sign. Load a key that has a passphrase first: ssh-add %s" % a.key)
        with open(manifest_file + ".sig", encoding="utf-8", newline="") as f:
            signature = f.read()

        body_file = os.path.join(folder, "body.json")
        answer_file = os.path.join(folder, "answer.json")
        body = {
            "manifest": manifest,
            "signature": signature,
            "files": texts,
            "accepts": ["already_on_main", "main_index_unavailable"],
        }
        with open(body_file, "w", encoding="utf-8") as f:
            json.dump(body, f, ensure_ascii=False)
        sent = subprocess.run(
            ["curl", "-q", "-sS", "-m", "120", "-H", "Content-Type: application/json", "--data-binary", "@" + body_file,
             "-o", answer_file, "-w", "HTTP %{http_code}\n", SUBMIT_URL],
        )
        if sent.returncode != 0:
            sys.exit("No answer came back, so it is not known whether the files arrived. Run this again in a minute: "
                     "already_received means that they did.")
        with open(answer_file, encoding="utf-8", errors="replace") as f:
            answer = f.read()

    print(answer)
    try:
        said = json.loads(answer)
    except ValueError:
        said = None
    if not isinstance(said, dict) or said.get("ok") is not True:
        return 1
    already = any(isinstance(r, dict) and r.get("reason") == "already_received" for r in said.get("rejected") or [])
    return 0 if said.get("receipts") or already else 1


if __name__ == "__main__":
    sys.exit(main())
