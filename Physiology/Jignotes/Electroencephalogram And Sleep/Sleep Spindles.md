---
status: pending
tags: []
subject: Physiology
topic: Electroencephalogram And Sleep
up: 1348
---

# Sleep Spindles

**Definition and Characteristics**
*   **Description:** Sleep spindles are periodic, short, spindle-shaped bursts of **sinusoidal waves** recorded on an [[electroencephalogram]] (EEG) during sleep. 
*   **Frequency:** They typically range from **7 to 15 Hz** (often specifically noted in the **12 to 14 Hz** range).
*   **Waveform:** They are often described as bursts of [[alpha waves]] that break up the low-voltage baseline of light sleep. 

**Occurrence in the [[Sleep Cycle]]**
*   **Stage 2 NREM Sleep:** The appearance of sleep spindles is the hallmark and defining characteristic of **Stage 2** of non-REM sleep (NREM sleep). 
*   **Accompanying Waveforms:** In Stage 2 NREM sleep, sleep spindles consistently appear alongside K complexes, which are occasional high-voltage biphasic waves.
*   **Physiological State:** During the sleep stage where sleep spindles and K complexes are prominent, the individual's [[muscle tone]] is visibly reduced. 

> [!warning] Diagram Alert
> EEG tracing showing a normal sleep cycle with a focus on Stage 2 NREM sleep highlighting sleep spindles and K complexes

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
