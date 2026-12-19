---
status: pending
tags: []
subject: Pharmacology
topic: Histamine And Histaminics
up: 121
---

# Diagnostic uses of Histamine

### [[Histamine]]: Clinical and Diagnostic Status

Histamine is a crucial chemical messenger that mediates allergic reactions, [[inflammatory reactions]], and gastric acid secretion. However, histamine itself currently has no clinical applications. Consequently, there are no specific diagnostic tests utilizing administered histamine in modern clinical practice. 

Despite the lack of formal diagnostic uses, the experimental and physiological administration of histamine is well-documented to evaluate functional responses, primarily in the skin, [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], and [[Omega-3 Fatty Acid#Cardiovascular System|cardiovascular system]].

### The Triple Response of Lewis
When histamine is injected intradermally, it mimics the body's natural cutaneous response to scratching or localized injury, producing a characteristic three-part reaction known as the Triple Response of Lewis. Historically, observing this response could help evaluate the integrity of sensory nerve endings.

| Response Component | Clinical Appearance | Underlying Mechanism |
| :--- | :--- | :--- |
| **Reddening (Local Erythema)** | Immediate red spot at the injection site | Direct vasodilation of small arterioles and precapillary sphincters, mediated mainly by H1 receptors. |
| **Weal (Edema)** | Raised, swollen area at the site of injection | Increased permeability of postcapillary venules, allowing [[Blood\|blood plasma]] to escape into the tissue. |
| **Flare** | A surrounding, wider area of redness | An [[axon reflex]] where stimulation of sensory nerve endings evokes antidromic impulses through neighboring nerve branches, releasing vasodilators like calcitonin gene-related peptide (CGRP). |

*Mnemonic to remember the components of the Triple Response:*
**R**ed **W**asps **F**ly
*   **R**eddening
*   **W**eal
*   **F**lare

### Systemic Responses to Administered Histamine
Although not utilized clinically for diagnostics, the intravenous injection of histamine elicits widespread physiological changes that mirror anaphylactic shock and severe allergies. 

*   **Sensory Effects**: Administration stimulates sensory nerve endings. In the [[epidermis]], this causes intense itch, while in the dermis, it evokes localized pain.
*   **Gastric Effects**: Histamine strongly stimulates [[parietal cells]] via H2 receptors, causing a marked increase in gastric acid secretion.
*   **Cardiovascular Effects**:
    *   Causes a transient fall in [[blood pressure]] due to generalized vasodilation. This is mediated by the release of [[nitric oxide]] (NO) from the vascular endothelium.
    *   Increases the force of contraction of atrial muscle and ventricular muscle by promoting the influx of calcium ions (Ca2+).
    *   Accelerates the heart rate (tachycardia) by hastening diastolic depolarization in the sinoatrial node.
    *   Directly slows atrioventricular conduction (AV conduction), which can elicit [[cardiac arrhythmias]] at high doses.
*   **Respiratory Effects**: Promotes the contraction of airway smooth muscle, leading to severe bronchoconstriction.

### Therapeutic Alternatives
While pure histamine is devoid of direct clinical or diagnostic utility, its derivatives and receptor antagonists are heavily utilized in medicine:
*   **Histamine Receptor Blockers**: Used extensively for managing [[allergic rhinitis]], [[urticaria]], [[motion sickness]], and suppressing gastric acid secretion in [[peptic ulcer disease]].
*   **Betahistine**: An orally active, somewhat selective histamine analogue (H1 selective) used therapeutically to control [[vertigo]] in patients suffering from [[Meniere's disease]].

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of histamine on different receptors (H1, H2) leading to its systemic effects on the cardiovascular, respiratory, and gastrointestinal systems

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
