---
status: pending
tags: []
subject: Pharmacology
topic: Anticholinergic Drugs
up: 83
---

# Vesicoselective Drugs

### **Mechanism of Action**
*   **Receptor Target**: The primary target in the [[urinary bladder]] is the detrusor muscle, which predominantly expresses M3 receptors.
*   **Pharmacodynamics**: Vesicoselective drugs act as competitive muscarinic antagonists (anticholinergics). By blocking the M3 receptors, they inhibit parasympathetic-mediated contraction of the bladder. 
*   **Physiological Result**: This blockade leads to relaxation of the detrusor muscle, increased bladder capacity, and decreased urinary urgency.

> [!warning] Diagram Alert
> Flowchart illustrating the parasympathetic innervation of the bladder, highlighting acetylcholine binding to M3 receptors on the detrusor muscle, and the blockade of these receptors by vesicoselective antimuscarinic drugs

### **Classification of Vesicoselective Anticholinergics**
Based on their selectivity for muscarinic receptor subtypes, these drugs are broadly divided into two distinct categories:

1. **Non-selective Muscarinic Antagonists**
   * Oxybutynin
   * Tolterodine
   * Fesoterodine
   * Trospium
2. **M3-Selective Muscarinic Antagonists**
   * Darifenacin
   * Solifenacin

### **Pharmacological Profiles of Key Drugs**

| Drug Name | Selectivity | Key Clinical Features & Pharmacokinetics |
| :--- | :--- | :--- |
| **Darifenacin** & **Solifenacin** | Highly M3 receptor selective | High selectivity for the bladder over other tissues. They carry a much lower risk of causing central cognitive side effects because they spare central M1 receptors. |
| **Trospium** | Non-selective | It is a quaternary amine and does *not* cross the [[Blood-Brain Barrier\|blood-brain barrier]] (BBB). Consequently, it has the lowest risk of causing central adverse effects like [[Vascular Dementia\|dementia]] or confusion. |
| **Oxybutynin** | Non-selective | High incidence of peripheral anticholinergic side effects (e.g., severe dry mouth, [[constipation]]). |
| **Tolterodine** & **Fesoterodine** | Non-selective | These agents functionally target the bladder over [[salivary glands]], offering a slightly better tolerability profile compared to Oxybutynin. |

### **Therapeutic Indications**
*   **Overactive bladder (OAB)**
*   **Urge incontinence**
*   **[[Detrusor instability]]**
*   Relief of post-operative bladder spasms and post-operative [[urinary retention]] management (though less common).

### **Adverse Effects**
Because these agents block [[muscarinic receptors]], they can produce classic anticholinergic side effects. The severity is generally dose-dependent:
*   **Gastrointestinal**: Dry mouth (most common side effect causing poor patient compliance), constipation.
*   **Ocular**: Blurred vision, mydriasis, precipitation of [[glaucoma]].
*   **Central Nervous System**: Cognitive impairment, confusion, and long-term risk of dementia (primarily due to blockade of central M1 receptors). 
    * *Note: Trospium, Darifenacin, and Solifenacin have the least risk of causing dementia*.
*   **Genitourinary**: Urinary retention (if overdosed or in susceptible patients).
*   **Cardiovascular**: [[Tachycardia]].

### **Contraindications**
*   **Closed angle glaucoma** (due to the risk of precipitating an acute attack via pupillary dilation).
*   **[[Benign prostatic hyperplasia]] (BPH)** with significant urinary outflow obstruction (high risk of precipitating acute urinary retention).
*   **[[Paralytic ileus]]** or severe gastrointestinal motility disorders.

### **Mnemonic for Vesicoselective Drugs**
To remember the major anticholinergic drugs used for overactive bladder:
**"SOFT bladder, Don't Tense!"**
*   **S** - Solifenacin
*   **O** - Oxybutynin
*   **F** - Fesoterodine
*   **T** - Trospium
*   **D** - Darifenacin
*   **T** - Tolterodine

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
