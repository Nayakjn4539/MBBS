---
status: pending
tags: []
subject: Pharmacology
topic: Anti-Histaminics
up: 125
---

# Pharmacokinetics of Antihistamines

### Pharmacokinetics of Antihistamines (H1 Receptor Antagonists)

**1. Absorption**
*   Most antihistamines are well absorbed after oral administration.
*   They are available in multiple dosage forms, including oral, topical, intranasal, and parenteral formulations, to suit various clinical needs (e.g., allergic rhinitis, anaphylaxis, motion sickness).
*   Peak plasma concentrations are typically achieved within 1 to 3 hours after oral administration.

**2. Distribution**
The distribution profile is the primary differentiating factor between the two major classes of H1 receptor antagonists.
*   **First-generation antihistamines:** These older agents are highly lipophilic. They are widely distributed throughout the body and easily cross the Blood-Brain Barrier. This central penetration leads to significant CNS depression, causing side effects like [[sedation]] and diminished alertness. 
*   **Second-generation antihistamines:** These newer agents are structurally modified to be highly polar (e.g., through the addition of carboxyl groups). Because of this polarity, they are restricted to the periphery and poorly penetrate the blood-brain barrier. Consequently, they produce minimal to no sedation and are preferred for individuals requiring wakefulness (e.g., pilots, machine operators). 

> [!warning] Diagram Alert
> Flowchart comparing the distribution of lipophilic first-generation antihistamines crossing the blood-brain barrier versus polar second-generation antihistamines remaining in the peripheral circulation

**3. Metabolism**
*   Most antihistamines undergo extensive hepatic metabolism via the cytochrome P450 system.
*   A key pharmacokinetic feature of several second-generation antihistamines is that they are the active metabolites of older drugs. This conversion bypasses certain toxicities associated with the parent drug.

*Important Parent Drug to Active Metabolite Conversions:*
*   Hydroxyzine $\rightarrow$ Cetirizine (carboxylated derivative)
*   Terfenadine $\rightarrow$ Fexofenadine
*   Loratadine $\rightarrow$ Desloratadine

**Mnemonic to remember Active Metabolites of Antihistamines:**
> **"Hot Coffee, Tasty Frappuccino, Luscious Dessert"**
> *   **H**ot **C**offee $\rightarrow$ **H**ydroxyzine becomes **C**etirizine
> *   **T**asty **F**rappuccino $\rightarrow$ **T**erfenadine becomes **F**exofenadine
> *   **L**uscious **D**essert $\rightarrow$ **L**oratadine becomes **D**esloratadine

**4. Excretion and Duration of Action**
*   Elimination occurs primarily through [[Excretion of Drugs#Renal Excretion|renal excretion]] (urine) and feces. 
*   **Duration of Action:**
    *   Many **first-generation antihistamines** have shorter half-lives requiring multiple daily doses (e.g., every 4 to 6 hours), though exceptions exist like meclizine (12-24 hours) and chlorpheniramine (up to 24 hours).
    *   **Second-generation antihistamines** generally exhibit longer half-lives, allowing for convenient once-daily or twice-daily dosing regimens.

### Pharmacokinetic Comparison Table

| Feature | First-Generation Antihistamines | Second-Generation Antihistamines |
| :--- | :--- | :--- |
| **Lipid Solubility** | High | Low (Highly polar) |
| **Blood-Brain Barrier Penetration** | Yes (Extensive) | No / Minimal |
| **Major CNS Effects** | Sedation, diminished alertness | Non-sedating (at therapeutic doses) |
| **Examples** | [[Diphenhydramine]], [[Promethazine]], Chlorpheniramine, Hydroxyzine | Cetirizine, Fexofenadine, Loratadine, Desloratadine |
| **General Dosing Frequency** | Multiple times a day | Once or twice a day |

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
