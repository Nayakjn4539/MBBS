---
status: pending
tags: []
subject: Pharmacology
topic: Beta-Lactam Antibiotics
up: 950
---

# Ticarcillin

### Overview and Classification

Ticarcillin is a semisynthetic antipseudomonal penicillin belonging to the [[Carboxy-Penicillin#Carboxypenicillins|carboxypenicillins]] subgroup of the broader class of beta-lactam antibiotics. It was developed to treat serious infections caused by challenging gram-negative pathogens, primarily functioning by disrupting bacterial cell wall synthesis.

> [!warning] Diagram Alert
> Flowchart detailing the classification of extended-spectrum penicillins, separating carboxypenicillins (ticarcillin, carbenicillin) and ureidopenicillins (piperacillin)

### Spectrum of Antimicrobial Activity

The clinical utility of ticarcillin relies heavily on its targeted action against specific gram-negative bacilli. 

*   *[[Pseudomonas aeruginosa]]*: Ticarcillin exhibits stronger antipseudomonal activity than [[carbenicillin]], though it is less potent against this organism than [[piperacillin]].
*   **Combination with [[Clavulanic acid]]:** Because ticarcillin is susceptible to destruction by beta-lactamases, it is frequently combined with clavulanate potassium (a beta-lactamase inhibitor). This combination significantly broadens its spectrum of activity to include:
    *   Additional gram-negative aerobic organisms.
    *   Anaerobic organisms.
    *   *Stenotrophomonas maltophilia*.

### Clinical Uses

Historically, ticarcillin combined with clavulanic acid has been utilized to manage severe and complicated infections, including:
1.  **Intra-abdominal infections**
2.  **Urinary tract infections**

### Pharmacokinetics and Administration

Ticarcillin cannot be administered orally and must be given parenterally.
*   **Route of Administration:** Given strictly via intravenous injection (i.v.) or intramuscular injection (i.m.).
*   **Formulation:** It was commonly supplied as a dry powder requiring reconstitution before injection.
*   **Standard Dosage:** 3 g administered i.m. or i.v. every 6 hours.

### Preparations and Availability

| Drug / Combination | Component Breakdown | Commercial Brand Name |
| :--- | :--- | :--- |
| **Ticarcillin/Clavulanate** | Ticarcillin disodium (3 g) + Clavulanate potassium (0.1 g) | Timentin |

*Note on Current Status:* Due to the emergence of newer, more effective agents and rising resistance, the manufacture of ticarcillin alone, as well as in combination with clavulanic acid, has been completely discontinued in the United States.

### Mnemonic for Antipseudomonal Penicillins
To remember the primary extended-spectrum penicillins that cover *Pseudomonas*: **TCP** (Takes Care of Pseudomonas)
*   **T** - Ticarcillin
*   **C** - Carbenicillin
*   **P** - Piperacillin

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
