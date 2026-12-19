---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacovigilance
up: 52
---

# Intolerance

### Intolerance in Pharmacovigilance

#### Definition and Core Concept
Intolerance is defined as the appearance of characteristic toxic effects of a drug in an individual at normal therapeutic doses. 
*   It indicates that a specific patient has a significantly lower threshold for experiencing drug toxicity compared to the general population.
*   Unlike typical [[poisoning]] or drug overdose, which occurs at supra-therapeutic levels, intolerance manifests when the patient is taking the standard, recommended dose of the medication.

#### Context within Pharmacovigilance
Pharmacovigilance is the scientific discipline and set of activities related to the detection, assessment, understanding, and prevention of [[Oral Contraceptive Pills#Adverse Effects|adverse effects]] or any other drug-related problems. 
*   Monitoring and reporting instances of intolerance is a core function of pharmacovigilance programs, which aim to ensure the safe and rational use of medicines.
*   Detecting intolerance early helps prevent severe [[Tricyclic Antidepressants - Predominantly NA reuptake Inhibitors#Adverse Drug Reactions|adverse drug reactions]] and guides the individualization of drug therapy to protect patient safety.

#### Differentiation from Other Adverse Drug Reactions
It is crucial for medical professionals to differentiate intolerance from other types of adverse drug reactions, particularly [[Hormonal Contraceptives#Side Effects|side effects]]. 

| Parameter | Intolerance | Side Effects |
| :--- | :--- | :--- |
| **Definition** | Appearance of characteristic toxic effects in an individual. | Unwanted but often unavoidable pharmacodynamic effects. |
| **Dose Relationship** | Occurs at normal therapeutic doses. | Occurs at therapeutic doses (less than the toxic dose). |
| **Nature of Effect** | Represents true drug toxicity manifesting at lower-than-expected levels. | An expected, secondary pharmacological action of the drug. |

> [!warning] Diagram Alert
> Flowchart illustrating the relationship and differences between side effects, intolerance, and dose-dependent drug toxicity

#### Mnemonic for Spectrum of Adverse Effects
To remember the progression and differences between these overlapping concepts, use the mnemonic **S-I-T**:
*   **S** - **S**ide effects: Unwanted but expected pharmacodynamic effects at therapeutic doses.
*   **I** - **I**ntolerance: Characteristic toxic effects appearing at therapeutic doses.
*   **T** - **T**oxicity: Expected toxic effects typically seen at supra-therapeutic or overdose levels.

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
