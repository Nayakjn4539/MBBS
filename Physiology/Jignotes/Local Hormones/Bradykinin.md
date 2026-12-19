---
status: pending
tags: []
subject: Physiology
topic: Local Hormones
up: 975
---

# Bradykinin

### Overview of Bradykinin

Bradykinin is a 9-amino-acid (nonapeptide) local hormone (or autacoid) belonging to the kinin family. It is produced locally in tissues and acts primarily on neighboring cells to produce potent vascular and secretory responses before being rapidly degraded in the systemic circulation. 

### Synthesis and Metabolism

The lifecycle of bradykinin is characterized by rapid formation from circulating precursors and equally rapid degradation. 

*   **Synthesis Pathway:** 
    *   Bradykinin is formed from high-molecular-weight kininogen (HMW kininogen).
    *   A related decapeptide, kallidin (lysylbradykinin), can be enzymatically converted directly into bradykinin by the action of aminopeptidase.
    *   The biochemical cascade that forms [[kinins]] includes a positive feedback loop. Under normal physiological conditions, this loop is carefully regulated and interrupted by C1-esterase inhibitor (C1INH).
*   **Degradation Pathway:** 
    *   **Kininase I:** A carboxypeptidase enzyme that inactivates bradykinin by removing the carboxyl-terminal [[arginine]] residue. This cleavage forms metabolites that remain active specifically at the type 1 bradykinin receptor.
    *   **Kininase II:** A dipeptidylcarboxypeptidase that rapidly inactivates bradykinin by cleaving phenylalanine-arginine (Phe-Arg) from the carboxyl terminal. 
    *   *Crucial Note:* Kininase II is biochemically identical to angiotensin-converting enzyme (ACE). 

> [!warning] Diagram Alert
> flowchart showing the biochemical synthesis of bradykinin from high-molecular-weight kininogen and its subsequent degradation by kininase i and kininase ii

### Physiological Actions

Bradykinin binds to specific bradykinin receptors (Type 1 and Type 2) to elicit profound effects on vascular tone and glandular secretions.

| System / Organ | Primary Effect | Mechanism / Context |
| :--- | :--- | :--- |
| **Vascular System** | Powerful vasodilation | Relaxes vascular smooth muscle, contributing to a marked drop in total peripheral resistance and arterial blood pressure. |
| **[[Salivary Glands]]** | Increased secretion and local blood flow | Acts synergistically with [[acetylcholine]] and vasoactive intestinal polypeptide (VIP) to cause active vasodilation during [[salivary secretion]]. |
| **[[Exocrine Pancreas]]** | Increased fluid and enzyme secretion | Acts locally to stimulate secretory cells. |
| **Sweat Glands** | Increased perspiration | Triggers increased sweat secretion via local glandular activation. |

> **Mnemonic for Bradykinin Actions:**
> Remember **"B-V-S-S-S"** to recall what Bradykinin does:
> **B**radykinin causes
> **V**asodilation (potent!)
> **S**alivary gland secretion
> **S**weat gland secretion
> **S**ecretions from the exocrine pancreas

### Applied and Clinical Physiology

Understanding the synthesis and degradation of bradykinin is crucial for diagnosing and treating multiple medical conditions:

1.  **ACE Inhibitor Therapy:** 
    *   Drugs like [[captopril]], [[enalapril]], and lisinopril block angiotensin-converting enzyme (ACE). 
    *   Because ACE is identical to Kininase II, inhibiting this enzyme prevents the breakdown of bradykinin. 
    *   The resulting accumulation of this potent vasodilator hormone works alongside the reduction of angiotensin II to effectively lower [[blood pressure]] in hypertensive patients. 
2.  **[[Stomach - Carcinoid Syndrome|Carcinoid Syndrome]]:** 
    *   Pathologically, bradykinin can be secreted in large quantities by abnormal endocrine tumors. 
    *   Excessive circulating kinins play a major role in producing the severe flushing, secretory diarrhea, and bronchospasm characteristic of carcinoid syndrome.
3.  **C1-Esterase Inhibitor Deficiency:** 
    *   If C1-esterase inhibitor (C1INH) is genetically deficient or dysfunctional, the positive feedback loop for kinin formation goes unchecked. 
    *   This leads to sudden, massive overproduction of bradykinin, causing massive fluid extravasation seen in life-threatening episodes of hereditary angioedema.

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
