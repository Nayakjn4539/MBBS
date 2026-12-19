---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 510
---

# Trazodone

### Classification
Trazodone is classified primarily as an atypical antidepressant. More specifically, it belongs to the class of serotonin antagonist and reuptake inhibitors (SARIs). 

### Mechanism of Action
The pharmacological effects of trazodone are mediated through multiple receptor interactions in the [[central nervous system]]. 

*   **Serotonin Reuptake Inhibition:** It acts as a weak inhibitor of the serotonin transporter (SERT), preventing the reuptake of [[serotonin]] (5-HT) into the presynaptic neuron.
*   **5-HT2 Receptor Antagonism:** It acts as a potent antagonist at postsynaptic 5-HT2 receptors. This is considered its primary mechanism for modulating mood.
*   **Alpha-1 Adrenergic Receptor Blockade:** It blocks peripheral and central alpha-1 adrenergic receptors, which contributes to its side effect profile.
*   **H1 Histamine Receptor Blockade:** It possesses antihistaminic properties, which result in significant CNS depression and sleepiness. 

> [!warning] Diagram Alert
> illustration of the synaptic cleft showing trazodone blocking postsynaptic 5-ht2 receptors while simultaneously inhibiting the serotonin reuptake transporter on the presynaptic membrane

### Pharmacokinetics
| Parameter | Characteristic |
| :--- | :--- |
| **Absorption** | Readily absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract\|gastrointestinal tract]] after oral administration. |
| **Protein Binding** | Highly bound to [[plasma proteins]] (approximately 93%). |
| **Metabolism** | Extensively metabolized in the liver, primarily catalyzed by the cytochrome P450 3A4 (CYP3A4) isoenzyme. It forms an active metabolite known as m-chlorophenylpiperazine (mCPP), which functions as a tryptaminergic agonist. |
| **Half-life ($t_{1/2}$)** | Relatively short elimination half-life of approximately 6 hours. |
| **Special Populations** | Clearance of the drug is noted to be decreased in elderly patients and in cases of obesity. |

### Clinical Indications & Dosing
Because of its unique receptor profile, trazodone has dual utility depending on the administered dose:

1.  **Insomnia:** Although technically an off-label use, it is most frequently prescribed as a non-habit-forming sedative-hypnotic agent due to its highly sedating properties. 
    *   *Dose:* 25-200 mg given orally at bedtime.
2.  **Major Depressive Disorder and Anxiety Disorders:** Used for the treatment of depression and anxiety, though largely replaced by SSRIs for primary monotherapy. It requires much higher dosing to achieve an antidepressant effect. 
    *   *Dose:* 150 mg initially, titrating up to a maximum dose of 400-600 mg per day.

### Adverse Effects
The side effect profile of trazodone is distinctly tied to its receptor blockade:
*   **[[Sedation]] and Drowsiness:** Extremely common due to combined H1 histamine receptor blockade and alpha-1 adrenergic receptor blockade. 
*   **Orthostatic Hypotension:** Caused by the blockade of vascular alpha-1 adrenergic receptors.
*   **[[Priapism]]:** A rare but classic and potentially urologic emergency characterized by a painful, prolonged erection of the penis. Patients must be explicitly warned about this risk. 
*   **Other Effects:** Dry mouth, dizziness, and mild gastrointestinal disturbances. It lacks the significant sexual dysfunction and weight gain typically associated with SSRIs and TCAs.

### Mnemonics
To easily remember the highest-yield board facts regarding the side effects and uses of Trazodone, remember the nickname: **TraZZZobone**
*   **TraZZZ:** Causes intense sedation (ZZZ = sleep) and is used for insomnia.
*   **Bone:** Can cause priapism (prolonged erection).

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
