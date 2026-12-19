---
status: pending
tags: []
subject: Physiology
topic: Cardiac Physiology
up: 220
---

# White Reaction

## Overview
When a pointed object is drawn lightly over the skin, the stroke lines become pale. This localized pallor is clinically and physiologically referred to as the **white reaction**. It demonstrates the innate autoregulatory and mechanical sensitivity of the local cutaneous circulation.

## Pathophysiology and Mechanism
The generation of a white reaction relies on a direct mechanical response of the cutaneous microvasculature. 

*   **Mechanical Stimulation:** Light stroking of the skin acts as a direct mechanical stimulus to the superficial blood vessels.
*   **Vascular Response:** This stimulus initiates the active contraction of the precapillary sphincters. 
*   **Blood Drainage:** Following sphincter contraction, blood physically drains out of the local capillaries and small veins.
*   **Visual Result:** The displacement of blood away from the surface vessels leaves a pale or blanched line along the exact path of the stroke.

## Timing and Characteristics
*   **Onset:** The blanching response is rapid but not instantaneous, typically appearing in about **15 seconds** after the stimulus is applied.
*   **Resolution:** The response fades gradually as the precapillary sphincters eventually relax and normal local blood flow resumes.

## Clinical Context: White Reaction vs. Triple Response
The white reaction is the normal physiological response to a *light* scratch. It is often contrasted with the response to a *firm* stroke or deeper injury, which triggers the **[[Triple response]]** (also known as the Triple Response of Lewis).

| Feature | White Reaction | Triple Response |
| :--- | :--- | :--- |
| **Stimulus Intensity** | Light stroke | Firm stroke or deeper scratch |
| **Vascular Tone** | Contraction of precapillary sphincters | Dilation of capillaries and arterioles, increased vascular permeability |
| **Visual Manifestation** | Pale/white line (Blanching) | Red line (Red reaction), followed by a wheal (swelling), and a diffuse flare |
| **Mediators Involved** | Direct mechanical effect on muscle | Axon reflex, release of substance P, calcitonin gene-related peptide, and other inflammatory mediators |

> [!warning] Diagram Alert
> flowchart comparing the physiological steps of a light skin stroke causing a white reaction versus a firm stroke causing the triple response

## Mnemonic 
To remember the specific mechanism and features of the white reaction:
**"Light strokes leave it PALE"**
*   **P**recapillary sphincters contract
*   **A**bsence of blood in capillaries
*   **L**ight mechanical stimulus
*   **E**mpties small veins (takes 15 seconds to Empty)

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
