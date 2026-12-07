function fillChat(host, prompt, submit) {
    if (location.protocol !== "https:" || location.hostname !== host) return "waiting";

    const selectors = host === "chatgpt.com"
        ? ["#prompt-textarea"]
        : ['[contenteditable="true"][role="textbox"]', '.ProseMirror[contenteditable="true"]'];
    const visible = (element) => element.getClientRects().length > 0;
    const editor = selectors.flatMap((selector) => [...document.querySelectorAll(selector)])
        .find(visible);
    if (!editor) return "waiting";

    const read = () => (editor.value ?? editor.innerText).replace(/\r\n/g, "\n").trim();
    if (read() && read() !== prompt.trim()) return "Composer already contains a draft.";
    if (!read()) {
        editor.focus();
        document.execCommand("insertText", false, prompt);
        if (read() !== prompt.trim()) return "Could not verify the full pasted prompt.";
    }
    if (!submit) return "filled";

    const sendSelectors = host === "chatgpt.com"
        ? ['button[data-testid="send-button"]', 'button[aria-label="Send prompt"]']
        : ['button[aria-label="Send message"]', 'button[aria-label="Send Message"]'];
    const button = sendSelectors.flatMap((selector) => [...document.querySelectorAll(selector)])
        .find((candidate) => visible(candidate) && !candidate.disabled
            && candidate.getAttribute("aria-disabled") !== "true");
    if (!button) return "waiting";
    button.click();
    return "submitted";
}
