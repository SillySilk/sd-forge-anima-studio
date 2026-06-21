function animaMergePrompt(existing, addition, mode) {
    if (mode === "replace" || existing.trim() === "") return addition.trim();
    const base = existing.trim().replace(/,\s*$/, "");
    return base + ", " + addition.trim();
}

function animaSend(targetId, text, mode) {
    if (!text) return;
    const ta = gradioApp().querySelector("#" + targetId + " textarea");
    if (!ta) { console.warn("Anima: " + targetId + " not found"); return; }
    ta.value = animaMergePrompt(ta.value, text, mode);
    ta.dispatchEvent(new Event("input", { bubbles: true }));
}

function animaSendToTxt2img(text, mode) { animaSend("txt2img_prompt", text, mode); }
function animaSendToImg2img(text, mode) { animaSend("img2img_prompt", text, mode); }
