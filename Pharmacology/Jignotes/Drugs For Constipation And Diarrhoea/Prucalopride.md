---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Constipation And Diarrhoea
up: 839
---

# Prucalopride

#### Overview
*   **Class:** Selective 5-HT4 receptor agonist.
*   **Primary Indication:** Treatment of chronic constipation in women, specifically when other [[laxatives]] fail to provide adequate relief, and for constipation-predominant IBS.
*   **Market Availability:** Marketed in Europe, the UK, and Canada, and cleared for clinical trials in India.

#### Mechanism of Action
*   Activates prejunctional 5-HT4 receptors located on intrinsic enteric neurones.
*   Activation enhances the release of the excitatory transmitter [[acetylcholine]] (Cholinergic Transmission).
*   This promotes propulsive contractions in the ileum and, more prominently, the colon.
*   The overall effect results in improved colonic transit and increased stool frequency.

> [!warning] Diagram Alert
> Flowchart showing the activation of 5-HT4 receptors on enteric neurones leading to ACh release and subsequent colonic smooth muscle contraction

#### Safety Profile and Cardiovascular Considerations
*   **Advantage over older drugs:** An older 5-HT4 receptor partial agonist, Tegaserod, was withdrawn from the market due to adverse cardiovascular events (heart attack, stroke) linked to its interaction with 5-HT1B/1D receptors.
*   **High Selectivity:** Prucalopride has a very low affinity for 5-HT1B/1D receptors as well as cardiac K+ channels.
*   **Cardiac Safety:** Because of its selectivity, it appears to be free of cardiovascular risk and does not cause Q-T prolongation.

#### Adverse Effects
The side effects of Prucalopride are typically mild and generally subside with continued use.
*   Headache.
*   Dizziness.
*   Fatigue.
*   Abdominal pain.
*   [[Diarrhoea]].

*Mnemonic for Side Effects:* **HADD F**ast (Since the drug speeds up gut transit, think of moving "fast")
*   **H**eadache
*   **A**bdominal pain
*   **D**izziness
*   **D**iarrhoea
*   **F**atigue

#### Dosage and Administration
The general dosage guidelines for oral administration are as follows:

| Patient Group | Recommended Dose | Frequency |
| :--- | :--- | :--- |
| **Adults** | 2 mg | Once Daily (OD) |
| **Elderly** | 1 mg (Starting dose) | Once Daily (OD) |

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
