---
status: pending
tags: []
subject: Pharmacology
topic: Pharmacodynamics
up: 36
---

# Transmembrane JAK-STAT Binding Receptors

**1. Overview and Structure**
Transmembrane JAK-STAT binding receptors are a major class of enzyme-linked membrane receptors that regulate complex cellular functions. Unlike [[receptor tyrosine kinases]], these receptors lack an intrinsic intracellular catalytic domain. To transduce extracellular signals into the cell, they rely on a separate, non-covalently associated cytosolic [[BCR-ABL Tyrosine Kinase Inhibitors|tyrosine kinase]] known as Janus kinase (JAK).

**2. Endogenous Ligands**
Receptors utilizing the JAK-STAT signaling pathway are critical for host defense, growth, and cellular differentiation. They primarily respond to:

- [[Cytokines]]
- [[Interleukins]] (e.g., IL-2, IL-4, IL-7, IL-9, IL-15, IL-21)
- [[Growth hormone]]
- [[Prolactin]]

**3. Mechanism of Action / Signal Transduction**
The signaling cascade represents a direct and rapid route from the [[cell membrane]] to the [[nucleus]] to alter gene expression:

1. **Ligand Binding:** The binding of an agonist (such as a cytokine) to the extracellular domain causes receptor dimerization.
2. **JAK Activation:** Dimerization attracts and activates cytosolic JAK molecules associated with the intracellular domains of the receptor.
3. **Cross-Phosphorylation:** The activated JAK enzymes cross-phosphorylate each other, and subsequently phosphorylate specific tyrosine residues on the receptor tails.
4. **STAT Recruitment:** The newly formed phosphotyrosine groups act as specific docking sites for STAT (Signal Transducers and Activators of Transcription) proteins. STAT proteins bind to these sites via their highly specific SH2 domains.
5. **STAT Phosphorylation & Dimerization:** Once docked, the STAT proteins are phosphorylated by the adjacent JAK enzymes. This phosphorylation triggers STAT dimerization.
6. **Nuclear Translocation:** The phosphorylated, dimerized STAT proteins detach from the receptor, translocate into the nucleus, and act directly as [[Cellular Activation#Transcription Factors|transcription factors]] to initiate gene transcription.

> [!warning] Diagram Alert
> Flowchart illustrating the step-by-step mechanism of the JAK-STAT signaling cascade, showing ligand binding, receptor dimerization, JAK activation, STAT phosphorylation, dimerization, and nuclear translocation

**4. Clinical Pharmacology and Drug Targets**
Because the [[JAK-STAT pathway]] is heavily involved in immune system modulation, [[inflammation]], and hematopoiesis, it is a prime target for immunomodulators and targeted anticancer drugs.

| Drug Class                            | Examples                                          | Mechanism                                                                                                         | Clinical Indications                                                                                                                         |
| :------------------------------------ | :------------------------------------------------ | :---------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------- |
| **JAK Inhibitors (JAKinibs)** | Tofacitinib, Ruxolitinib, Baricitinib | Inhibit ATP binding to the JAK catalytic domain, preventing downstream STAT phosphorylation       | [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]], [[Ulcerative colitis]], [[Psoriasis]], [[Myelofibrosis]], [[Polycythemia vera]], [[Hematopoetic Stem cell Transplantation\|Graft-versus-host disease]] |
| **[[Monoclonal Antibodies]]**         | [[Daclizumab]]                                    | Block the IL-2 receptor (which normally signals via Jak1 and Jak3), preventing pathway activation | [[Multiple sclerosis]], preventing [[transplant rejection]]                                                                              |
| **Receptor Antagonists**          | Pegvisomant                                   | A pegylated recombinant growth hormone receptor antagonist that blocks downstream JAK-STAT signaling  | [[Acromegaly]] (due to [[growth hormone excess]])                                                                                        |

**5. Mnemonic to Remember the Ligands**
To easily remember the main endogenous ligands that utilize the JAK-STAT pathway:

> **"PIGS jump in the JAKuzzi STAT!"**

- **P** = Prolactin
- **I** = Interleukins
- **G** = Growth hormone
- **S** = Stimulating factors (e.g., Colony-stimulating factors / Cytokines)
- **JAKuzzi STAT** = JAK-STAT pathway

---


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
