---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 957
---
# Tazobactam

### Overview of Tazobactam

Tazobactam is a potent beta-lactamase inhibitor that is combined with specific beta-lactam antibiotics to protect them from degradation by bacterial beta-lactamases. By neutralizing these destructive enzymes, tazobactam significantly expands the [[Tobramycin#Antibacterial Spectrum|antibacterial spectrum]] of its companion drugs, making them highly effective against a wide variety of resistant pathogens.

### Common Drug Combinations

Tazobactam is not used as a standalone antibacterial agent; it is always co-formulated with a primary antibiotic. The two major combinations utilizing tazobactam are:

1.  **Piperacillin/Tazobactam**: A combination of an extended-spectrum antipseudomonal penicillin with tazobactam.
2.  **Ceftriaxone/Tazobactam**: A combination of a third-generation [[cephalosporin]] with tazobactam to overcome resistance.

> [!warning] Diagram Alert
> Flowchart demonstrating the synergistic mechanism of Piperacillin and Tazobactam against beta-lactamase producing bacteria

### Mechanism of Action
*   **Protection:** Tazobactam acts as a "suicide inhibitor" by irreversibly binding to and inhibiting bacterial beta-lactamases. 
*   **Synergy:** This protective blockade prevents the enzymatic destruction of the companion beta-lactam antibiotic (e.g., [[piperacillin]] or ceftriaxone), allowing the primary antibiotic to successfully disrupt bacterial cell wall synthesis.

### Spectrum of Activity

When combined with piperacillin, the resulting Piperacillin/Tazobactam formulation yields the broadest antibacterial spectrum among all the [[penicillins]]. The combination is highly active against:

*   **Gram-Positive Organisms:** Includes methicillin-susceptible Staphylococcus aureus (MSSA) and Enterococcus faecalis.
*   **Gram-Negative Aerobes:** Includes [[Pseudomonas aeruginosa]], [[Haemophilus influenzae]], and most [[Escherichia coli]] and [[Klebsiella]] species.
*   **Anaerobes:** Includes strong activity against many Bacteroides species, notably Bacteroides fragilis.

### Pharmacokinetics and Administration

*   **Route:** Piperacillin/Tazobactam and Ceftriaxone/Tazobactam are strictly limited to parenteral administration (intravenous injections or infusions).
*   **Distribution:** The drug combination successfully achieves high biliary concentrations. 
*   **Blood-Brain Barrier:** While piperacillin penetrates into the [[central nervous system]] similarly to other penicillins, the [[cerebrospinal fluid]] (CSF) concentrations of tazobactam may be inadequate. Consequently, it may fail to protect the primary antibiotic against beta-lactamase-producing organisms within the central nervous system.
*   **Excretion:** The drug is eliminated renally. 
*   **Dose Adjustments:** Because of renal clearance, prompt dose adjustment is required in patients suffering from renal dysfunction.

### Clinical Dosage and Trade Names

| Combination Formulation | Typical Adult Dosage | Prominent Trade Names |
| :--- | :--- | :--- |
| **Piperacillin + Tazobactam** | 4 g piperacillin + 0.5 g tazobactam, injected I.V. over 30 minutes, every 8 hours. | PYBACTUM, TAZACT, TAZOBID, TAZAR |
| **Ceftriaxone + Tazobactam** | 1 g ceftriaxone + 125 mg tazobactam per vial. | MONTAZ, EXTACEF-TAZO, FINECEF-T |

*Note: Bacteria may still develop resistance by losing permeability to piperacillin, bypassing the protective effect of tazobactam.*

### Mnemonic for Tazobactam Features

**TAZO**
*   **T**hwart enzymes (Inhibits beta-lactamases)
*   **A**ll-encompassing spectrum (Broadest spectrum when paired with piperacillin)
*   **Z**ero oral form (Given via parenteral administration only)
*   **O**ut via kidneys (Renally excreted; needs dose adjustment in renal dysfunction)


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
