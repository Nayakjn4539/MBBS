---
status: pending
tags: []
subject: Pharmacology
topic: Sedative Hypnotics
up: 409
---

# Orexin Antagonists

Orexin antagonists, frequently referred to as Dual Orexin Receptor Antagonists (DORAs), are a novel class of sedative-hypnotics utilized primarily for the management of sleep disorders. Unlike traditional hypnotics that act via GABA receptors, these agents target a completely different neurochemical pathway involved in the sleep-wake cycle.

#### Mechanism of Action
*   **Normal Physiology:** Orexin is a critical neuropeptide in the [[central nervous system]] that actively promotes and maintains wakefulness.
*   **Receptor Blockade:** These drugs act as competitive antagonists at the orexin receptors.
*   **Effect:** By blocking the wake-promoting signals of orexin, these agents decrease the excitatory drive of the brain, effectively acting as a sleep inducer (hypnotic) and facilitating the transition into sleep.

> [!warning] Diagram Alert
> Flowchart illustrating the wake-promoting signaling of the orexin neuropeptide pathway and its competitive blockade by Dual Orexin Receptor Antagonists (DORAs) leading to sleep induction

#### Clinically Important Drugs

| Drug Name | Pharmacological Class | Clinical Indication |
| :--- | :--- | :--- |
| **Suvorexant** | Dual orexin receptor antagonist (DORA) | Insomnia |
| **Lemborexant** | Dual orexin receptor antagonist (DORA) | Insomnia disorder |

#### Therapeutic Uses
*   **Insomnia**: Orexin antagonists are specifically indicated for the treatment of insomnia disorder. They help patients who struggle with both sleep onset and sleep maintenance by turning down the brain's wakefulness signaling. 

> **Mnemonic:** 
> To easily identify this class of drugs, look for the suffix **"-orexant"**. 
> **OREXANT** = **OREX**in **ANT**agonist (e.g., Suv**orexant**, Lemb**orexant**).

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
