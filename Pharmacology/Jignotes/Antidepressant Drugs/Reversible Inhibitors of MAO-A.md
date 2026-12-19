---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 481
---


# Reversible Inhibitors of MAO-A (RIMAs)

### Overview
Reversible Inhibitors of MAO-A (RIMAs) are a subclass of antidepressant drugs that selectively and reversibly inhibit the monoamine oxidase A (MAO-A) enzyme. The prototype drug in this class is **[[Moclobemide]]**.

### Mechanism of Action
*   **Enzyme Inhibition:** RIMAs competitively and reversibly inhibit the MAO-A enzyme, preventing the oxidative deamination of biogenic amines (such as [[serotonin]] and [[norepinephrine]]), thereby increasing their concentration in the [[synaptic cleft]].
*   **Reversibility:** Full MAO activity is restored within **1 to 2 days** of stopping the medication.
*   **Tyramine Displacement:** Because the inhibition is competitive, dietary tyramine (found in aged cheeses, red wine, etc.) can displace Moclobemide from the enzyme. Consequently, the severe hypertensive crisis (often called the **cheese reaction**) seen with older, irreversible, non-selective MAO inhibitors is largely avoided, and strict dietary restrictions are generally not required.

> [!warning] Diagram Alert
> Flowchart showing the competitive displacement of Moclobemide by Tyramine at the MAO-A enzyme receptor site, preventing hypertensive crisis

### Key Drug: Moclobemide
#### Pharmacokinetics & Dosage
*   **Standard Dose:** 150 mg BD-TDS (twice to three times daily).
*   **Maximum Dose:** Up to 600 mg/day.
*   **Common Trade Names:** *RIMAREX*, *TRIMA* (150 mg, 300 mg tablets).

#### Clinical Indications
RIMAs are considered efficacious antidepressants, particularly indicated for:
1.  **Mild to moderate depression:** Often used as an alternative to Antidepressant Drugs (Antidepressant Drugs).
2.  **Atypical depression**.
3.  **Anxiety related mood disorders**.
*Note: They are generally less effective in cases of severe depression*.

### Advantages Over Traditional Agents
Moclobemide provides a safer side-effect profile compared to classic TCAs and traditional MAOIs. It is an excellent alternative option for **elderly patients** and patients with **cardiovascular risk factors**.

**Moclobemide distinctly lacks:**
*   Anticholinergic effects (e.g., dry mouth, [[urinary retention]]).
*   [[Sedation]] and psychomotor impairment.
*   Cognitive impairment.
*   Cardiovascular adverse effects.

### Adverse Effects & Drug Interactions
While generally well-tolerated and much safer in drug overdose compared to TCAs, critical interactions must be noted:
*   **Serotonin Syndrome:** Concurrent administration of a RIMA with [[Selective Serotonin Reuptake Inhibitors]] (SSRIs) or other serotonergic agents is strictly contraindicated due to the high risk of potentially fatal serotonin syndrome.

---

### Comparison Table: RIMAs vs. Irreversible MAOIs vs. TCAs

| Feature | RIMAs (e.g., Moclobemide) | Irreversible MAOIs (e.g., Phenelzine) | TCAs (e.g., Amitriptyline) |
| :--- | :--- | :--- | :--- |
| **Duration of Action** | Short (1-2 days after cessation) | Long (weeks due to irreversible binding) | Variable |
| **Cheese Reaction Risk** | Insignificant (Competitive inhibition) | High (Requires strict diet) | None |
| **[[Effects of Alcohol#Cardiovascular Effects\|Cardiovascular effects]]** | Safe / Minimal | [[Postural hypotension]], hypertensive crisis | [[Common pre-operarive problems and management#Arrhythmias\|Arrhythmias]], orthostatic hypotension |
| **Anticholinergic effects** | Lacking | Mild to moderate | Severe |
| **Overdose Safety** | Safer | Dangerous | Highly lethal |

---

### Mnemonic for Moclobemide Advantages
Remember **M-O-C-L-O**:
*   **M** - **M**ild to moderate mood disorders.
*   **O** - **O**ld patients tolerate it well.
*   **C** - **C**heese reaction is avoided (tyramine displaces it).
*   **L** - **L**acks anticholinergic effects and sedation.
*   **O** - **O**verdose is significantly safer than TCAs.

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
