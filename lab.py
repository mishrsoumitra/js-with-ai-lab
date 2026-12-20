#!/usr/bin/env python3
"""JavaScript With AI Lab: walks you through one activity, step by step.

    python lab.py                 list the activities and how far you are
    python lab.py 03              start or continue Activity 03
    python lab.py 03 --restart    start Activity 03 again from Step 1
    python lab.py report          put all your answers in journal/REPORT.md
    python lab.py 03 --browser    run the code in the browser even if Node is installed

Teacher only:
    python lab.py --record        save the expected outputs (needs Node and TEACHER-NOTES.md)
    python lab.py --check         check that every puzzle still prints what expected.json says
    python lab.py --teacher 03    print the teacher notes for Activity 03 (needs TEACHER-NOTES.md)

Standard library only. Python 3.9 or newer.
"""
import hashlib
import json
import re
import shutil
import subprocess
import sys
import time
from pathlib import Path

import prompts

HERE = Path(__file__).resolve().parent
ACTS = HERE / "activities"
JOURNAL = HERE / "journal"
TRY = HERE / "try"
EXPECTED = ACTS / "expected.json"
TEACHER = HERE / "TEACHER-NOTES.md"

STEPS = ["Predict", "Run", "Ask the AI", "Test the AI", "Explain it back", "Find it in React"]
WHY = {
    1: "When you guess first, you find out what you really believe. If the run proves you wrong,\n"
       "   that wrong guess is the thing you will remember. The AI stays closed for this step.",
    2: "The computer decides what the code does. Not you, and not the AI.\n"
       "   We mark every line we got wrong, because those lines are what we ask about next.",
    3: "We ask about our own wrong lines, with our own guess pasted in, so the AI explains our\n"
       "   mistake and not the whole topic. We ask for the rule and a test, never just the answer.",
    4: "The AI can sound sure and still be wrong. Every rule it gives us gets one small experiment.\n"
       "   When the run disagrees with the AI, the run wins, and we tell the AI so.",
    5: "If you can't say it without the AI, you don't know it yet. Close the AI tab, write the\n"
       "   idea in your own words, and write the Python twin.",
    6: "We came here to read React. Finding the same idea in the real file, with its line number,\n"
       "   connects this small puzzle to the code we actually want to read.",
}
LINE = "-" * 72


# ----------------------------------------------------------------- small helpers
def say(text=""):
    print(text, flush=True)


def ask(question, min_words=1):
    """Ask until the student writes at least min_words words."""
    while True:
        try:
            answer = input(question + "\n> ").strip()
        except EOFError:
            say("\nStopped. Your progress is saved. Run the same command again to continue.")
            sys.exit(0)
        if len(answer.split()) >= min_words:
            return answer
        if min_words <= 1:
            say("Please write something before moving on.")
        else:
            say(f"Please write at least {min_words} words. A full sentence helps you later.")


def pause(text):
    try:
        input(text + " ")
    except EOFError:
        sys.exit(0)


def norm(value):
    """Compare outputs loosely: ignore spaces, quotes and commas."""
    return re.sub(r"[\s'\",]", "", value)


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def now():
    return time.strftime("%Y-%m-%d %H:%M:%S")


def copy_to_clipboard(text):
    for cmd in (["pbcopy"], ["clip"], ["xclip", "-selection", "clipboard"], ["wl-copy"]):
        if shutil.which(cmd[0]):
            try:
                subprocess.run(cmd, input=text.encode(), check=True, timeout=5)
                return True
            except Exception:
                pass
    return False


# ----------------------------------------------------------------- activities
def all_activities():
    return sorted(p.stem for p in ACTS.glob("[0-9][0-9]-*.md"))


def find_activity(key):
    for name in all_activities():
        if name.startswith(key.zfill(2)) or name == key:
            return name
    sys.exit(f"No activity called {key}. Run 'python lab.py' to see the list.")


def read_sheet(name):
    """Split the activity's Markdown into its numbered sections."""
    text = (ACTS / f"{name}.md").read_text(encoding="utf-8")
    title = re.search(r"^# (.+)$", text, re.M).group(1)
    sections = {}
    for m in re.finditer(r"^## (\d)\. .*?\n(.*?)(?=^## |\Z)", text, re.M | re.S):
        sections[int(m.group(1))] = m.group(2).strip()
    sheet = {"title": title, "sections": sections}
    focus = re.search(r"^Focus: (.+)$", sections.get(3, ""), re.M)
    sheet["focus"] = focus.group(1) if focus else ""
    four = sections.get(4, "")
    rule = re.search(r"### Test the rule\n(.*?)(?=^### |\Z)", four, re.M | re.S)
    claim = re.search(r"### Check this claim\n(.*)", four, re.S)
    sheet["rule_hint"] = rule.group(1).strip() if rule else ""
    sheet["claim"] = claim.group(1).strip() if claim else ""
    six = sections.get(6, "")
    url = re.search(r"^Open: (\S+)", six, re.M)
    q = re.search(r"^Question: (.+)$", six, re.M)
    sheet["url"] = url.group(1) if url else ""
    sheet["question"] = q.group(1) if q else ""
    return sheet


def labels_in(code):
    seen = []
    for lab in re.findall(r'console\.log\("([A-Z]):', code):
        if lab not in seen:
            seen.append(lab)
    return seen


def parse_output(text):
    out = {}
    for line in text.splitlines():
        m = re.match(r"^([A-Z]):\s?(.*)$", line.strip())
        if m:
            out[m.group(1)] = m.group(2).strip()
    return out


def run_node(path):
    try:
        r = subprocess.run(["node", str(path)], capture_output=True, text=True, timeout=15)
    except subprocess.TimeoutExpired:
        return "(stopped after 15 seconds: is there a loop that never ends?)"
    return (r.stdout + r.stderr).strip()


def browser_steps(path):
    say(f"""
Run it in your browser (no install needed):
  1. Open a new tab in Chrome or Edge and press Ctrl+Shift+J (on a Mac: Cmd+Option+J).
  2. The first time, the Console asks you to type: allow pasting   Type it and press Enter.
  3. Open {path.relative_to(HERE)} in any editor, copy all of it, paste it into the Console, press Enter.
     Running it a second time? Open a fresh tab first, or JavaScript will say the names already exist.""")


def type_output(labels=None):
    if labels:
        say("Type what the Console printed for each letter, exactly as you see it.")
        return {lab: ask(f"{lab}:", 0) or "" for lab in labels}
    say("Type what the Console printed, one line at a time. Press Enter on an empty line to finish.")
    lines = []
    while True:
        try:
            line = input("> ")
        except EOFError:
            break
        if not line.strip():
            break
        lines.append(line)
    return "\n".join(lines)


# ----------------------------------------------------------------- progress
def load_progress():
    path = JOURNAL / "progress.json"
    return json.loads(path.read_text()) if path.exists() else {}


def save_progress(progress):
    JOURNAL.mkdir(exist_ok=True)
    (JOURNAL / "progress.json").write_text(json.dumps(progress, indent=2))


def log(name, step, lines):
    JOURNAL.mkdir(exist_ok=True)
    path = JOURNAL / f"{name}.md"
    if not path.exists():
        path.write_text(f"# {read_sheet(name)['title']}\n", encoding="utf-8")
    with path.open("a", encoding="utf-8") as f:
        f.write(f"\n## Step {step}: {STEPS[step - 1]}  ({now()})\n\n")
        for line in lines:
            f.write(line + "\n")


def header(step):
    say("\n" + LINE)
    say(f"Step {step} of 6 . {STEPS[step - 1]}" + ("   (AI closed)" if step in (1, 5) else ""))
    say(LINE)
    say("Why: " + WHY[step] + "\n")


# ----------------------------------------------------------------- the six steps
def step_predict(name, sheet, state):
    header(1)
    code = (ACTS / f"{name}.js").read_text(encoding="utf-8")
    for i, line in enumerate(code.splitlines(), 1):
        say(f"{i:3}  {line}")
    say("\n" + sheet["sections"].get(1, ""))
    say("\nWrite what each line prints. Write it exactly as JavaScript would print it.")
    guess = {lab: ask(f"{lab}:", 1) for lab in labels_in(code)}
    unsure = ask("Which line are you least sure about, and why?", 5)
    state["guess"], state["unsure"] = guess, unsure
    log(name, 1, [f"- {k}: {v}" for k, v in guess.items()] + ["", f"Least sure: {unsure}"])


def step_run(name, sheet, state, browser):
    header(2)
    path = ACTS / f"{name}.js"
    labels = list(state["guess"])
    expected = json.loads(EXPECTED.read_text()).get(name, {}) if EXPECTED.exists() else {}
    if shutil.which("node") and not browser:
        say(f"Running: node {path.relative_to(HERE)}\n")
        real = parse_output(run_node(path))
    else:
        browser_steps(path)
        while True:
            real = type_output(labels)
            bad = [lab for lab in labels if expected.get("outputs", {}).get(lab) not in (None, digest(norm(real[lab])))]
            if not bad:
                break
            say(f"\nLine(s) {', '.join(bad)} don't match what this code prints. Check that you pasted the "
                "whole file into a fresh tab, then type the output again.\n")
    wrong = [lab for lab in labels if norm(state["guess"][lab]) != norm(real.get(lab, ""))]
    say(f"{'':3}{'your guess':<30}{'real output':<30}")
    for lab in labels:
        mark = "right" if lab not in wrong else "WRONG"
        say(f"{lab}: {state['guess'][lab]:<30}{real.get(lab, '(nothing)'):<30}{mark}")
    score = len(labels) - len(wrong)
    say(f"\nYou got {score} of {len(labels)} right." + (f" Lines to ask about: {', '.join(wrong)}" if wrong else ""))
    state["real"], state["wrong"], state["score"] = real, wrong, f"{score}/{len(labels)}"
    log(name, 2, [f"- {k}: guessed `{state['guess'][k]}`, real `{real.get(k, '')}`"
                  + ("  **wrong**" if k in wrong else "") for k in labels] + ["", f"Score: {score}/{len(labels)}"])


def step_ask(name, sheet, state):
    header(3)
    code = (ACTS / f"{name}.js").read_text(encoding="utf-8")
    focus = ("\n" + sheet["focus"]) if sheet["focus"] else ""
    if state["wrong"]:
        text = prompts.ASK.format(
            about=prompts.ABOUT_ME, code=code.strip(), focus=focus, wrong=", ".join(state["wrong"]),
            guess="\n".join(f"{k}: {v}" for k, v in state["guess"].items()),
            real="\n".join(f"{k}: {v}" for k, v in state["real"].items()))
    else:
        text = prompts.ASK_ALL_RIGHT.format(about=prompts.ABOUT_ME, code=code.strip(), focus=focus,
                                            unsure=state["unsure"])
    (JOURNAL / f"{name}-prompt.txt").write_text(text, encoding="utf-8")
    say("Open your AI chat now. Copy everything between the lines and send it.")
    say("It has your own guess in it, so the AI explains your mistake.\n")
    say(LINE + "\n" + text + LINE)
    say(f"(Also saved in journal/{name}-prompt.txt" + (", and copied to your clipboard)" if copy_to_clipboard(text) else ")"))
    say("\nRead the AI's answer. Answer its question in the chat. Then come back here.")
    rule = ask("Write the rule the AI gave you, in one sentence, in your own words:", 6)
    test = ask("What change will you make to the code to test that rule?", 4)
    state["rule"], state["test"] = rule, test
    log(name, 3, [f"Prompt: journal/{name}-prompt.txt", "", f"Rule from the AI: {rule}", f"Planned test: {test}"])


def run_file(path, browser):
    if shutil.which("node") and not browser:
        out = run_node(path)
        say("It printed:\n" + (out or "(nothing)"))
        return out
    browser_steps(path)
    return type_output()


def step_test(name, sheet, state, browser):
    header(4)
    TRY.mkdir(exist_ok=True)
    mine = TRY / f"{name}.js"
    if not mine.exists():
        shutil.copy(ACTS / f"{name}.js", mine)
    say("4a. Test the rule your AI gave you.")
    if sheet["rule_hint"]:
        say("   " + sheet["rule_hint"].replace("\n", "\n   "))
    say(f"\nWe made a copy for you: {mine.relative_to(HERE)}. Make your change there and save the file.")
    original = (ACTS / f"{name}.js").read_text(encoding="utf-8")
    pause("Press Enter when you have saved your change.")
    while mine.read_text(encoding="utf-8") == original:
        pause(f"{mine.relative_to(HERE)} is still the same as the original. Make your change, save it, then press Enter.")
    predicted = ask("Before you run it: what do you think your changed code will print? Use your AI's rule.", 1)
    out = run_file(mine, browser)
    held = ask("Did the AI's rule predict that correctly? Type y or n.", 1).lower().startswith("y")
    lines = [f"Change: {state['test']}", f"Predicted: {predicted}", "Printed:", "```", out, "```",
             f"Rule held: {'yes' if held else 'no'}"]
    if not held:
        text = prompts.PUSH_BACK.format(rule=state["rule"], code=mine.read_text(encoding="utf-8").strip(),
                                        expected=predicted, real=out)
        (JOURNAL / f"{name}-pushback.txt").write_text(text, encoding="utf-8")
        say("\nThe run disagrees with the AI. The run wins. Send this to the AI:\n")
        say(LINE + "\n" + text + LINE)
        fixed = ask("What is the corrected rule, in your own words?", 6)
        lines.append(f"Corrected rule after pushing back: {fixed}")

    claim_file = TRY / f"{name}-claim.js"
    if not claim_file.exists():
        claim_file.write_text("// Write a small test that decides the claim.\n"
                              "// Print the values that decide it with console.log.\n\n", encoding="utf-8")
    say("\n4b. Check this claim. Another student's AI said this:\n")
    say("   " + sheet["claim"].replace("\n", "\n   "))
    say(f"\nDon't ask an AI if it is right. Write a test in {claim_file.relative_to(HERE)} and run it.")
    pause("Press Enter when your test is saved.")
    while not re.search(r"^\s*[^/\s]", claim_file.read_text(encoding="utf-8"), re.M):
        pause(f"{claim_file.relative_to(HERE)} has no code in it yet. Write your test, save it, then press Enter.")
    out2 = run_file(claim_file, browser)
    verdict = ask("Is the claim true or false? Type true or false.", 1).lower()
    evidence = ask("Which printed value decides it, and why?", 5)
    state["verdict"] = "true" if verdict.startswith("t") else "false"
    lines += ["", "Claim test:", "```", claim_file.read_text(encoding="utf-8").strip(), "```", "Printed:", "```",
              out2, "```", f"Verdict: {state['verdict']}", f"Evidence: {evidence}"]
    log(name, 4, lines)


def step_explain(name, sheet, state):
    header(5)
    pause("Close the AI tab now. Press Enter when it is closed.")
    say("\n" + sheet["sections"].get(5, "") + "\n")
    text = ask("Write your explanation in your own words:", 15)
    python = ask("Write the Python twin, or say how Python is different:", 4)
    review = prompts.REVIEW.format(about=prompts.ABOUT_ME, explanation=text, python=python)
    say("\nNow you may open the AI again, only to check your writing. Send this:\n")
    say(LINE + "\n" + review + LINE)
    missing = ask("What did the AI say was wrong or missing? (write 'nothing' if it was all right)", 1)
    log(name, 5, [f"Explanation: {text}", f"Python twin: {python}", f"AI's review: {missing}"])


def step_find(name, sheet, state):
    header(6)
    say(f"Open: {sheet['url']}\n")
    say("Question: " + sheet["question"])
    say("\nRead the line and a few lines around it yourself first. If you are stuck, this prompt asks the AI")
    say("for directions, not for the answer:\n")
    say(LINE + "\n" + prompts.FIND.format(about=prompts.ABOUT_ME, url=sheet["url"], question=sheet["question"]) + LINE)
    token = json.loads(EXPECTED.read_text()).get(name, {}).get("find") if EXPECTED.exists() else None
    for attempt in range(3):
        answer = ask("Your answer, with the line number:", 4)
        words = {digest(w.lower()) for w in re.findall(r"[A-Za-z0-9_]+", answer)}
        if not token or token in words:
            ok = True
            break
        ok = False
        say("Look again. Your answer is missing the key word or line number. Read the line once more.")
    log(name, 6, [f"Answer: {answer}", f"Checked: {'yes' if ok else 'no, the teacher will look at it'}"])


# ----------------------------------------------------------------- commands
def run_activity(key, restart=False, browser=False):
    name = find_activity(key)
    sheet = read_sheet(name)
    progress = load_progress()
    if restart or name not in progress:
        progress[name] = {"step": 1}
        old = JOURNAL / f"{name}.md"
        if old.exists():
            old.unlink()
    state = progress[name]
    say("\n" + "=" * 72)
    say(sheet["title"])
    say("=" * 72)
    funcs = {1: lambda: step_predict(name, sheet, state), 2: lambda: step_run(name, sheet, state, browser),
             3: lambda: step_ask(name, sheet, state), 4: lambda: step_test(name, sheet, state, browser),
             5: lambda: step_explain(name, sheet, state), 6: lambda: step_find(name, sheet, state)}
    while state["step"] <= 6:
        funcs[state["step"]]()
        state["step"] += 1
        save_progress(progress)
    say("\n" + LINE)
    say(f"Done. Everything you wrote is in journal/{name}.md")
    say("Next: python lab.py   (to see the list)")


def show_list():
    progress = load_progress()
    say("\nJavaScript With AI Lab\n")
    for name in all_activities():
        step = progress.get(name, {}).get("step", 1)
        status = "done" if step > 6 else ("not started" if step == 1 else f"at step {step} of 6")
        say(f"  {name[:2]}  {read_sheet(name)['title'].split(': ', 1)[-1]:<48} {status}")
    say("\nStart one with: python lab.py 01")
    say("Node: " + ("found, code runs here" if shutil.which("node") else "not found, code runs in your browser"))


def report():
    progress = load_progress()
    rows, parts = [], []
    for name in all_activities():
        st = progress.get(name, {})
        if st.get("step", 1) == 1:
            continue
        rows.append(f"| {name} | {st.get('score', '')} | {'done' if st.get('step', 1) > 6 else 'step ' + str(st['step'])} "
                    f"| {st.get('verdict', '')} |")
        j = JOURNAL / f"{name}.md"
        if j.exists():
            parts.append(j.read_text(encoding="utf-8"))
    text = ("# Lab Report\n\n| Activity | Prediction score | Progress | Claim verdict |\n|---|---|---|---|\n"
            + "\n".join(rows) + "\n\n" + "\n\n".join(parts))
    (JOURNAL / "REPORT.md").parent.mkdir(exist_ok=True)
    (JOURNAL / "REPORT.md").write_text(text, encoding="utf-8")
    say("Saved journal/REPORT.md. Submit this one file. Every step has its time, so the order of your work shows.")


def teacher_notes():
    if not TEACHER.exists():
        sys.exit("TEACHER-NOTES.md is not in this folder. It is kept out of the repo, so students can't read it.")
    text = TEACHER.read_text(encoding="utf-8")
    notes = {}
    for m in re.finditer(r"^## (\d\d-[\w-]+)\n(.*?)(?=^## |\Z)", text, re.M | re.S):
        notes[m.group(1)] = m.group(2)
    return notes


def record():
    if not shutil.which("node"):
        sys.exit("Node is needed to record the expected outputs.")
    notes = teacher_notes()
    expected = {}
    for name in all_activities():
        out = parse_output(run_node(ACTS / f"{name}.js"))
        entry = {"outputs": {k: digest(norm(v)) for k, v in out.items()}}
        n = notes.get(name, "")
        tok = re.search(r"^Find token: (\S+)", n, re.M)
        if tok:
            entry["find"] = digest(tok.group(1).lower())
        expected[name] = entry
        say(f"{name}: {len(out)} lines" + (", find token" if tok else ""))
    EXPECTED.write_text(json.dumps(expected, indent=1))
    say(f"Saved {EXPECTED.relative_to(HERE)}")


def check():
    if not shutil.which("node"):
        sys.exit("Node is needed for --check.")
    expected = json.loads(EXPECTED.read_text())
    bad = 0
    for name in all_activities():
        out = parse_output(run_node(ACTS / f"{name}.js"))
        exp = expected.get(name, {}).get("outputs", {})
        diff = [k for k in set(out) | set(exp) if digest(norm(out.get(k, ""))) != exp.get(k)]
        bad += len(diff)
        say(f"{name}: " + ("ok" if not diff else "CHANGED " + ", ".join(sorted(diff))))
    sys.exit(1 if bad else 0)


def main(argv):
    args = [a for a in argv if not a.startswith("--")]
    flags = {a for a in argv if a.startswith("--")}
    if "--record" in flags:
        return record()
    if "--check" in flags:
        return check()
    if "--teacher" in flags:
        name = find_activity(args[0]) if args else None
        notes = teacher_notes()
        say(notes.get(name, "No notes.") if name else "\n".join(notes))
        return
    if not args:
        return show_list()
    if args[0] == "report":
        return report()
    run_activity(args[0], restart="--restart" in flags, browser="--browser" in flags)


if __name__ == "__main__":
    main(sys.argv[1:])
