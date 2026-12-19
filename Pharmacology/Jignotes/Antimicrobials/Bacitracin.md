---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 888
---

# Bacitracin

### Overview & Classification
*   **Class:** Antibacterial agent belonging to the group of [[Antimicrobial action - Inhibit cell wall Synthesis#Cell Wall Synthesis Inhibitors|cell wall synthesis inhibitors]].
*   **Subclass:** Peptide antibiotic acting specifically as a transport inhibitor.

### Mechanism of Action
*   **Target:** Inhibits **bactoprenol**, a specialized lipid carrier molecule.
*   **Process:** During normal bacterial cell wall synthesis, bactoprenol is responsible for transporting peptidoglycan precursors (the structural building blocks of the cell wall) across the bacterial cell membrane to the exterior growing cell wall. 
*   By inhibiting this carrier, **Bacitracin** halts the assembly of the cell wall, ultimately leading to bacterial cell death.

> [!warning] Diagram Alert
> flowchart illustrating the bacterial cell wall synthesis pathway and the specific site of action of bacitracin blocking the bactoprenol lipid carrier

### Antimicrobial Spectrum
*   It exerts its antibacterial activity primarily against **gram-positive bacteria**.
*   Key susceptible organisms include:
    *   *Staphylococcus* species
    *   *Streptococcus* species

### Route of Administration & Pharmacokinetics
*   **Route:** Strictly restricted to **topical application** (e.g., ointments, creams, dusting powders) due to its high potential for severe systemic toxicity.
*   **Absorption:** It is poorly absorbed from the skin, mucous membranes, and the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], making it safe and effective for localized surface use without risking systemic side effects.

### Clinical Uses
**Bacitracin** is widely used in topical formulations, often in combination with other antibiotics to provide broad-spectrum empirical coverage. 
*   **Bacterial Skin Infections:** Used topically for the prevention and treatment of superficial skin infections, minor cuts, scrapes, and burns.
*   **Staphylococcal Nasal Carriage:** Can be used to eradicate *Staphylococcus* colonization in the anterior nares (though [[Mupirocin]] is often the preferred drug for this indication).
*   **Combination Therapy:** Frequently combined with [[Neomycin]] (an aminoglycoside targeting gram-negative bacteria) and [[Polymyxin B]] (targeting gram-negative bacteria) in over-the-counter topical ointments (e.g., Neosporin, Nebasulf) to cover both gram-positive and gram-negative pathogens.

| Combination Therapy | Components | Target Spectrum |
| :--- | :--- | :--- |
| **Triple Antibiotic Ointment** | Bacitracin + Neomycin + Polymyxin B | Broad spectrum (Gram-positive and Gram-negative bacteria) |

### Adverse Effects & Toxicity
*   **Systemic Toxicity:** It is highly **nephrotoxic** if administered systemically. This severe toxicity profile is the primary reason it is never used via intravenous or intramuscular routes.
*   **Local Reactions:** It is generally well-tolerated when applied topically, but can occasionally cause localized [[Hypersensitivity#Hypersensitivity Reactions|hypersensitivity reactions]] such as [[allergic contact dermatitis]], itching, or redness.

> **Mnemonic for Mechanism of Action:**
> **B**acitracin **B**locks **B**actoprenol (preventing the building of the bacterial wall).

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
