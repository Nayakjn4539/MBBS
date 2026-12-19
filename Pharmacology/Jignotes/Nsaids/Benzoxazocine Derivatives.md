---
status: pending
tags: []
subject: Pharmacology
topic: Nsaids
up: 182
---

# Benzoxazocine Derivatives

I am sorry, but the provided sources do not contain any information regarding Benzoxazocine derivatives in the context of NSAIDs or analgesics. 

The sources extensively cover other classes of nonsteroidal anti-inflammatory drugs (NSAIDs), such as:
*   **Salicylates** (e.g., aspirin)
*   **Propionic acid derivatives** (e.g., ibuprofen, naproxen)
*   **Acetic acid derivatives** (e.g., indomethacin, diclofenac, ketorolac)
*   **Enolic acid / Benzothiazine derivatives** (e.g., piroxicam, meloxicam)
*   **Selective COX-2 inhibitors** (e.g., celecoxib)

If you meant **Benzothiazine derivatives** (the oxicam class) or would like comprehensive notes on any of the available NSAID classifications, please let me know and I will gladly provide them!

---

```dataviewjs
const current = dv.current();

if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);
    if (!isNaN(upValue)) {
        const subjectFolder = current.file.folder.split("/")[0];
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        const currentIndex = series.findIndex(p => p.file.path === current.file.path);
        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        let nav = "---\n**";
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }
        nav += "** &emsp; | &emsp; **";
        if (nextPage) {
            nav += `[[${nextPage.file.path}|${nextPage.up}. ${nextPage.file.name}]] →`;
        } else {
            nav += `End of Subject ⏺`;
        }
        nav += "**";
        dv.paragraph(nav);
    } else {
        dv.paragraph("ℹ️ *Enter a decimal or integer in the 'up' property to enable navigation.*");
    }
}
```
---
