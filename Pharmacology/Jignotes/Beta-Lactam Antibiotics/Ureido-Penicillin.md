---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 951
---

# Ureido-Penicillin

### Ureido-Penicillins: Overview and Classification

Ureidopenicillins are a subgroup of extended-spectrum penicillins (often referred to as antipseudomonal penicillins) that belong to the broader class of beta-lactam antibiotics. Structurally, they possess both positive and negative charges, giving them maximum water solubility and making them highly effective against gram-negative bacteria. 

**Drugs in this class include:**
*   [[Piperacillin]]
*   [[Mezlocillin]]
*   Azlocillin

> **Mnemonic:** Use a **MAP** to navigate through tough [[Pseudomonas infections]]:
> **M** - Mezlocillin
> **A** - Azlocillin
> **P** - Piperacillin

---

### Antimicrobial Spectrum and Clinical Uses

Piperacillin is the prototype and most clinically relevant drug in this class. It extends the spectrum of [[ampicillin]] and is uniquely distinguished by its potent antipseudomonal activity—being approximately 8 times more active than [[carbenicillin]] against [[Pseudomonas aeruginosa]]. 

*   **Gram-Negative Coverage:** Highly active against [[Klebsiella]], most Enterobacteriaceae (non-β-lactamase producing), and Pseudomonas aeruginosa.
*   **Gram-Positive Coverage:** Active against Enterococcus faecalis.
*   **Anaerobic Coverage:** Effective against many Bacteroides species.

**Primary Clinical Indications:**
*   Empiric treatment for serious gram-negative infections in neutropenic patients, immunocompromised patients, and burn patients.
*   Often administered concurrently with aminoglycoside antibiotics like [[gentamicin]] or [[tobramycin]] for severe [[pseudomonal infections]] to achieve synergistic bacterial killing.

> [!warning] Diagram Alert
> spectrum of activity of piperacillin versus older generation penicillins highlighting pseudomonas coverage

---

### Combination with Beta-Lactamase Inhibitors

Because ureidopenicillins are susceptible to hydrolysis by bacterial beta-lactamases, piperacillin is frequently co-formulated with [[tazobactam]], a beta-lactamase inhibitor.

*   **Broadest Spectrum:** The piperacillin/tazobactam combination boasts the broadest antibacterial spectrum among all [[penicillins]].
*   **Expanded Coverage:** The addition of tazobactam extends activity to include methicillin-susceptible Staphylococcus aureus (MSSA), [[Haemophilus influenzae]], Bacteroides fragilis, and beta-lactamase producing strains of [[Escherichia coli]] and Klebsiella.

---

### Pharmacokinetics (ADME)

| Parameter | Description |
| :--- | :--- |
| **Absorption / Route** | Only available for parenteral administration via intravenous injection (IV) or intramuscular injection (IM). |
| **Distribution** | Distributes widely into tissues and achieves high biliary concentrations. Distribution into the [[central nervous system]] (CNS) is similar to other penicillins. *Caution:* Tazobactam concentrations in the [[cerebrospinal fluid]] (CSF) may be inadequate to protect piperacillin against β-lactamase–producing organisms in the CNS. |
| **Metabolism & Half-life** | The elimination half-life (t½) of piperacillin is relatively short, approximately 1 hour. |
| **Excretion** | Primarily eliminated renally. Dose adjustment is strictly required in patients with renal dysfunction. |

---

### Dosage and Administration

*   **Piperacillin (Alone):** 100–150 mg/kg/day divided into 3 doses (maximum 16 g/day) via IM or IV. The IV route is preferred when a single dose exceeds 2 g.
*   **Piperacillin/Tazobactam:** The standard adult dose is 4 g of piperacillin combined with 0.5 g of tazobactam, administered as an IV infusion over 30 minutes every 8 hours. 

---

### Mechanisms of Resistance

Pathogens can develop resistance to ureidopenicillins through several mechanisms:
1.  **Enzymatic Degradation:** Production of beta-lactamases that hydrolyze the beta-lactam ring (can be countered by tazobactam).
2.  **Decreased Permeability:** Bacteria (especially gram-negatives) can develop resistance by downregulating or losing porin channels, thereby losing permeability to piperacillin.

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
