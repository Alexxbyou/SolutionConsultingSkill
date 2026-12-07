"""Save an interview prompt and optionally open or fill a web chat."""

import argparse
import json
import subprocess
from pathlib import Path
from urllib.parse import urlsplit


SKILL = Path(__file__).resolve().parents[1]
GUIDES = {
    "discovery": "solution-consulting-voice-questionnaire.md",
    "comparison": "solution-consulting-proposal-comparison-interview.md",
}
AUTOFILL_HOSTS = {"chatgpt": "chatgpt.com", "claude": "claude.ai"}

CHROME_SCRIPT = """
on run argv
    set chatURL to item 1 of argv
    set fillScript to item 2 of argv
    tell application "/Applications/Google Chrome.app"
        activate
        if (count of windows) is 0 then make new window
        set chatTab to make new tab at end of tabs of front window with properties {URL:chatURL}
        repeat 40 times
            set outcome to execute chatTab javascript fillScript
            if outcome is not "waiting" then return outcome
            delay 0.5
        end repeat
    end tell
    return "Composer unavailable. Check sign-in, then paste the saved prompt."
end run
"""


def prepare_prompt(project, interview, background):
    if not (project / "project.json").is_file():
        raise ValueError(f"No project.json at {project}")
    guide = (SKILL / "references" / GUIDES[interview]).read_text(encoding="utf-8")
    instruction = (
        "Use the questionnaire below to interview me. Ask one question at a time, "
        "wait for my answer, and skip what I already answered. Treat the background "
        "as context. Keep reported facts distinct from assumptions. When the interview "
        "is complete, return a Markdown handoff with answers, attribution, existing "
        "source IDs, and open questions. Start with your first question."
    )
    sections = [instruction]
    if background:
        sections.append(f"## Background\n\n{background.strip()}")
    sections.append(guide.strip())
    prompt = "\n\n".join(sections) + "\n"
    path = project / "interviews" / interview / "prompt.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(prompt, encoding="utf-8")
    return path, prompt


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("interview", choices=GUIDES)
    parser.add_argument("--background-file", type=Path, help="Background cleared for the selected chat")
    parser.add_argument("--provider")
    parser.add_argument("--url", help="Provider URL from settings.yaml")
    delivery = parser.add_mutually_exclusive_group()
    delivery.add_argument("--open", action="store_true", help="Open the chat and copy the prompt")
    delivery.add_argument("--fill", action="store_true", help="Fill a new Chrome chat without submitting")
    parser.add_argument("--submit", action="store_true", help="Also submit the filled prompt")
    args = parser.parse_args()

    if args.submit and not args.fill:
        parser.error("--submit requires --fill")
    if args.open or args.fill:
        url = urlsplit(args.url or "")
        if not args.provider or url.scheme != "https" or not url.hostname or url.username or url.password:
            parser.error("Browser delivery requires a provider and an HTTPS chat URL.")
        if args.fill and url.netloc != AUTOFILL_HOSTS.get(args.provider):
            parser.error("Automatic fill supports ChatGPT and Claude. Use --open for other chats.")

    try:
        background = args.background_file.read_text(encoding="utf-8") if args.background_file else ""
        path, prompt = prepare_prompt(args.project.resolve(), args.interview, background)
        print(f"Saved prompt: {path}", flush=True)
        if args.open:
            subprocess.run(["pbcopy"], input=prompt, text=True, check=True)
            subprocess.run(["open", args.url], check=True)
            print("Chat opened. Paste the prompt from the clipboard.")
        if args.fill:
            adapter = (SKILL / "scripts" / "fill_chat.js").read_text(encoding="utf-8")
            parameters = json.dumps([url.hostname, prompt, args.submit])
            source = f"({adapter})(...{parameters})"
            result = subprocess.run(
                ["osascript", "-", args.url, source],
                input=CHROME_SCRIPT, text=True, check=True, capture_output=True, timeout=60,
            ).stdout.strip()
            print(result)
            if result != ("submitted" if args.submit else "filled"):
                return 1
    except subprocess.CalledProcessError as error:
        parser.exit(1, f"Browser handoff failed: {error.stderr or error}\n")
    except (OSError, ValueError, subprocess.TimeoutExpired) as error:
        parser.exit(1, f"Interview handoff failed: {error}\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
