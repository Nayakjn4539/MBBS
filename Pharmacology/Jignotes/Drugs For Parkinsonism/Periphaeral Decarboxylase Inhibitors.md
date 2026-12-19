---
status: pending
tags: []
subject: Pharmacology
topic: Drugs For Parkinsonism
up: 435
---

# Periphaeral Decarboxylase Inhibitors

# Peripheral Decarboxylase Inhibitors

### Overview
[[Periphaeral Decarboxylase Inhibitors#Peripheral Decarboxylase Inhibitors|Peripheral Decarboxylase Inhibitors]] are an essential class of adjuvant drugs used in the pharmacological management of [[Parkinson's disease]]. They are structurally related to the precursor drug [[Dopamine Precursor - Levodopa|Levodopa]] but lack central pharmacological activity on their own. They are almost exclusively co-administered with Levodopa to significantly enhance its therapeutic efficacy and minimize its systemic adverse effects.

*Important Examples:*
*   **Carbidopa**
*   **Benserazide**

### Mechanism of Action
*   **Enzyme Inhibition:** These drugs competitively inhibit the enzyme **aromatic L-amino acid decarboxylase** (also widely known as **DOPA decarboxylase**) within the peripheral tissues and the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].
*   **Central Nervous System Sparing:** Due to their highly ionized and hydrophilic chemical structure, Peripheral Decarboxylase Inhibitors **do not cross the Blood-Brain Barrier**. 
*   **Increased Central Availability:** Normally, when Levodopa is given alone, the vast majority is prematurely decarboxylated into Dopamine in the periphery. Because Dopamine itself cannot cross into the brain, this peripheral conversion wastes the drug. By blocking this conversion, Carbidopa or Benserazide ensures a much larger fraction of the administered Levodopa reaches the [[Central Nervous System]] intact, where it is subsequently converted to Dopamine by central decarboxylases to replenish striatal Dopamine levels.

> [!warning] Diagram Alert
> flowchart comparing the metabolism and distribution of levodopa when administered alone versus when co-administered with a peripheral decarboxylase inhibitor like carbidopa

### Advantages of Combination Therapy 
The fixed-dose combination of Levodopa with a Peripheral Decarboxylase Inhibitor (e.g., Co-careldopa or Co-beneldopa) is the gold standard for initiating dopamine-replacement therapy. The addition provides multiple distinct clinical advantages:

1. **Massive Dose Reduction:** The required daily dose of Levodopa can be reduced by approximately **75%** (to about one-fourth of the monotherapy dose).
2. **Decreased Peripheral Side Effects:** Since the peripheral formation of Dopamine is blocked, circulating catecholamine levels remain low. This markedly diminishes systemic adverse effects, most notably:
   *   **Nausea and [[Vomiting]]**: Caused by dopamine acting on the peripheral **chemoreceptor trigger zone** (which lies outside the blood-brain barrier).
   *   **[[Cardiac Arrhythmias]]**: Triggered by circulating dopamine interacting with cardiac beta-receptors.
   *   **[[Postural Hypotension]]**.
3. **Prevention of Pyridoxine Interaction:** **[[Vitamin B6|Pyridoxine]]** (Vitamin B6) is a necessary cofactor for the decarboxylase enzyme. If a patient on Levodopa monotherapy takes a multivitamin containing Pyridoxine, peripheral metabolism accelerates, completely abolishing the therapeutic effect of Levodopa. A Peripheral Decarboxylase Inhibitor successfully blocks this interaction, allowing patients to safely consume Pyridoxine.
4. **Improved Plasma Half-Life:** By halting peripheral destruction, the biological half-life of Levodopa is prolonged, offering a more sustained and consistent clinical response.

### Comparison Table: Levodopa Alone vs. Combination Therapy

| Pharmacological Parameter | Levodopa Monotherapy | Levodopa + Carbidopa |
| :--- | :--- | :--- |
| **Peripheral Conversion to Dopamine** | High (~95-99%) | Low |
| **Amount Reaching Central Nervous System** | Very Low (~1-3%) | Significantly Increased (~10%) |
| **Required Daily Dose** | Extremely High (e.g., >2 g/day) | Low (reduced by ~75%) |
| **Incidence of Peripheral Emesis** | Very High | Considerably Lower |
| **Risk of Cardiac Arrhythmias** | High | Low |
| **Interaction with Pyridoxine** | Reverses therapeutic efficacy | No negative interaction |

### Important Clinical Pearls
*   **Unchanged Central Side Effects:** It is crucial to remember that while peripheral side effects are dramatically reduced, **central side effects** caused by the increased availability of dopamine inside the brain are *not* decreased. Consequently, complications such as **Dyskinesias**, **Behavioral changes**, **Hallucinations**, and **Psychosis** may occur earlier or appear more pronounced if the dosage is not carefully titrated.

### Mnemonic
To easily recall the benefits of adding Carbidopa to Levodopa, remember that it gives the prescriber **PRIDE**:
*   **P** - **Prevents** Pyridoxine interaction
*   **R** - **Reduces** the required dose of Levodopa
*   **I** - **Increases** the amount of Levodopa crossing the blood-brain barrier
*   **D** - **Decreases** peripheral side effects like postural hypotension and cardiac arrhythmias
*   **E** - **Eliminates** severe emesis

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
