---
status: pending
tags: []
subject: Pharmacology
topic: Antiepileptics
up: 420
---

# Gabapentin

### Chemistry and Classification
Gabapentin is a highly lipid-soluble analogue of [[gamma-aminobutyric acid]] (GABA) specifically designed to cross the [[Blood-Brain Barrier\|blood-brain barrier]]. Despite its structural similarity to GABA, it does *not* act at GABA receptors, does not enhance GABA actions directly, and does not convert to GABA in the body.

### Mechanism of Action
*   **Primary Action:** Binds with high affinity to the $\alpha_2\delta-1$ subunit of presynaptic voltage-gated calcium channels.
*   **Effect on Neurotransmission:** By interacting with this subunit, it reduces neuronal calcium influx, which subsequently decreases the release of excitatory neurotransmitters (specifically glutamate) into the [[synaptic cleft]]. 
*   **Secondary Action:** It has also been shown to bind to voltage-gated K+ channels (such as KCNQ2/3 channels), leading to neuronal hyperpolarization and reduced excitability.

> [!warning] Diagram Alert
> flowchart showing gabapentin binding to alpha2delta subunit of voltage-gated calcium channels leading to decreased calcium influx and decreased glutamate release

### Pharmacokinetics
*   **Absorption:** Exhibits *nonlinear pharmacokinetics* (saturation kinetics). This is due to its uptake by a saturable L-amino acid carrier transport system in the gut. Because of this, absorption does not increase proportionally with dose escalations.
*   **Distribution:** Highly lipid-soluble and rapidly distributes into the [[central nervous system]]. It exhibits zero plasma protein binding.
*   **Metabolism:** Gabapentin undergoes no hepatic metabolism and does not induce cytochrome P450 enzymes.
*   **Excretion:** Eliminated entirely unchanged via the kidneys. 
*   **Half-life:** The elimination half-life is approximately 5 to 9 hours.
*   **Clinical Pearl:** **Dose reduction is absolutely required in renal disease or renal dysfunction** due to its exclusive renal clearance.

| Pharmacokinetic Parameter | Profile for Gabapentin |
| :--- | :--- |
| **Protein Binding** | 0% |
| **Hepatic Metabolism** | None |
| **Enzyme Induction** | None |
| **Excretion** | Renal (unchanged) |
| **Half-life** | 5 - 9 hours |
| **Drug Interactions** | Rare / Clinically insignificant |

### Clinical Indications
*   **Epilepsy:** Approved as an adjunct therapy (and occasionally monotherapy) for focal seizures (partial-onset seizures).
*   **Neuropathic Pain:** Highly effective and widely used for diabetic peripheral neuropathy, postherpetic neuralgia, and pain secondary to spinal cord injury.
*   **Other Uses:** Indicated for [[fibromyalgia]], restless leg syndrome (persistent leg movement), and certain anxiety disorders (such as phobic states).

*Mnemonic for Gabapentin Indications: **P-A-R-F-N***
*   **P**artial seizures (focal seizures)
*   **A**nxiety disorders
*   **R**estless leg syndrome
*   **F**ibromyalgia
*   **N**europathic pain (diabetic, postherpetic)

### Adverse Effects
Gabapentin is generally well tolerated, especially in the elderly, due to its mild side effect profile. 
*   **CNS Effects:** The most common side effects are somnolence (drowsiness), dizziness, [[diplopia]] (double vision), ataxia, fatigue, and headache.
*   **Metabolic Effects:** High doses are associated with weight gain.
*   **Seizure Exacerbation:** It may occasionally worsen [[myoclonic seizures]] and is not indicated for [[absence seizures]].
*   **Idiosyncratic Reactions:** Remarkably, no serious idiosyncratic reactions (e.g., [[Stevens-Johnson syndrome]] or [[aplastic anemia]]) have been reported with its use.

*Mnemonic for Adverse Effects: **SADD-W***
*   **S**omnolence
*   **A**taxia
*   **D**iplopia
*   **D**izziness
*   **W**eight gain

### Drug Interactions
Because it completely lacks protein binding and relies on no hepatic metabolism, gabapentin has a virtually non-existent drug interaction profile. This absence of interactions makes it a highly favorable and safe choice for older patients or patients managing polypharmacy.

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
