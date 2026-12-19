---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Antianginal Drugs
up: 610
---

# Trimetazidine

**Pharmacological Class:** Metabolic modulator / Partial fatty acid oxidation inhibitor (p-FOX inhibitor)

### Mechanism of Action
*   **Target Enzyme Inhibition:** Trimetazidine acts by partially inhibiting the enzyme 3-ketoacyl-CoA thiolase.
*   **Metabolic Shift:** This inhibition blocks the beta oxidation of [[fatty acids]]. To compensate for the energy deficit, the myocardium shifts its energy metabolism away from fatty acids towards the utilization of [[glucose]] via increased [[glycolysis]].
*   **Oxygen Conservation:** The production of [[Adenosine Triphosphate|ATP]] through glucose oxidation is more oxygen-efficient. It requires significantly less oxygen compared to fatty acid metabolism. 
*   **Net Effect:** This unique metabolic shift decreases the overall oxygen requirement of the heart muscle during episodes of [[Acute Limb ischemia|ischemia]]. Notably, it achieves this without altering cardiovascular hemodynamics (it does not significantly affect heart rate or [[blood pressure]]).

> [!warning] Diagram Alert
> Flowchart illustrating the inhibition of 3-ketoacyl-CoA thiolase by Trimetazidine, showing the subsequent blockade of fatty acid beta-oxidation and the compensatory shift towards glycolysis and glucose oxidation in a cardiac myocyte

### Pharmacokinetics
| Pharmacokinetic Parameter | Description |
| :--- | :--- |
| **Route of Administration** | Administered orally with good absorption. |
| **Metabolism** | Only partly metabolized within the body. |
| **Excretion** | Largely excreted unchanged via the kidneys into the urine. |
| **Half-Life (tÂ½)** | Has an elimination half-life of approximately 6 hours. |

### Therapeutic Indications
*   **[[Angina pectoris]]:** Utilized primarily as an add-on or second-line antianginal drug for the management of stable angina when conventional therapies are insufficient or contraindicated.
*   **Idiopathic dilated cardiomyopathy:** Has been shown to offer both cardiac and extracardiac benefits and acts as a metabolic modulator in failing heart muscle. 

### Adverse Effects
Trimetazidine is generally well-tolerated, but it can occasionally cause the following adverse reactions:
*   **Gastrointestinal:** Gastric burning or upset.
*   **Neuromuscular / General:** Dizziness, general fatigue, and muscle cramps.
*   **Extrapyramidal Symptoms:** There are reported cases of reversible parkinsonism (manifesting as tremors, rigidity, or bradykinesia), particularly in the elderly population. It should be used with caution or discontinued if these symptoms arise.

### Mnemonic
Remember the mechanism and key points of Trimetazidine using the mnemonic **TRIM**:

*   **T** - **T**hiolase inhibitor (inhibits 3-ketoacyl-CoA thiolase) / **T**remors (risk of reversible parkinsonism in the elderly)
*   **R** - **R**educes oxygen requirement of the myocardium
*   **I** - **I**schemia relief in angina pectoris
*   **M** - **M**etabolic modulator (shifts heart muscle metabolism from fats to glucose)

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
