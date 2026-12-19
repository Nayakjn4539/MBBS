---
status: pending
tags: []
subject: Microbiology
topic: Antimicrobials
up: 103
---

# Intrinsic Antimicrobial resistance

### Definition
Intrinsic antimicrobial resistance refers to the innate, natural ability of a bacterium to resist a specific class of antimicrobial agents. 

### Pathogenesis and Mechanisms
Unlike acquired resistance (which occurs via genetic mutation or horizontal gene transfer), intrinsic resistance is universally present in all strains of a particular bacterial species or group. It is mediated by inherent structural or functional characteristics. 

**Major Mechanisms include:**
*   **Lack of Drug Target:** The bacterium naturally lacks the specific biological structure or enzyme that the antibiotic attacks.
*   **Innate Impermeability:** The bacterial cell envelope (e.g., the outer membrane of Gram-negative bacteria) acts as a natural physical barrier, preventing the antimicrobial agent from entering the cell and reaching its target site.
*   **Innate Efflux Pumps:** Naturally occurring efflux pumps actively transport the drug out of the cell before it can exert its effect.

> [!warning] Diagram Alert
> Schematic flowchart illustrating a bacterial cell with three distinct intrinsic resistance mechanisms: (1) an absent target site, (2) an impermeable outer membrane blocking large drug molecules, and (3) an active efflux pump expelling the drug

### Clinical Significance
*   **Low Global Threat:** Because it is an innate and highly predictable trait, intrinsic resistance imposes relatively little threat globally compared to acquired resistance.
*   **Therapeutic Guidance:** Knowledge of intrinsic resistance is crucial for clinicians when selecting empirical antibiotic therapy. Pathogens isolated from clinical specimens must be evaluated for acquired resistance, but drugs to which the organism is intrinsically resistant are automatically excluded from treatment protocols.

### Examples of Intrinsic Resistance
One answer may have multiple tables, but the classic associations of intrinsic resistance are outlined below:

| Organism / Bacterial Group | Intrinsically Resistant To | Mechanism / Reason |
| :--- | :--- | :--- |
| **Anaerobic bacteria** | [[Aminoglycosides]] | Lack the oxidative metabolism pathways required for the active cellular uptake of the drug. |
| **Aerobic bacteria** | [[Metronidazole]] | Unable to reduce the drug to its active, cytotoxic form. |
| **Gram-negative bacteria** | [[Vancomycin]] | The drug molecule is too large to pass through the porin channels of the outer membrane. |
| ***[[Klebsiella]]* species** | [[Ampicillin]] | Innate chromosomal production of species-specific beta-lactamase enzymes. |
| ***[[Pseudomonas Aeruginosa\|Pseudomonas]]* species** | [[Sulfonamides]], [[Trimethoprim]], [[Antibacterials that Cause misreading of m-RNA\|Tetracycline]], [[Chloramphenicol]] | Inherent membrane impermeability and natural efflux pumps. |
| ***Proteus* species** | [[Nitrofurantoin]], Tetracycline, [[Polymyxin]] | Innate structural and functional properties characteristic of the tribe Proteeae. |
| ***[[Mycoplasma Pneumoniae\|Mycoplasma]]* & *Ureaplasma*** | [[Penicillins]], Cephalosporins, Vancomycin | Naturally lack a peptidoglycan cell wall, meaning there is no target for [[Antimicrobial action - Inhibit cell wall Synthesis#Cell Wall Synthesis Inhibitors\|cell wall synthesis inhibitors]]. |
| ***[[Chlamydia Trachomatis\|Chlamydia]]* species** | Beta-lactam antibiotics | Lack detectable peptidoglycan in their cell envelope, making beta-lactams ineffective. |
| ***Erysipelothrix rhusiopathiae***| Vancomycin | Inherent structural resistance to this glycopeptide. |

### Mnemonic for Major Intrinsic Resistances
To easily remember the absolute contraindications due to intrinsic resistance, remember **"A-A-G-M"**:
*   **A**naerobes Avoid **A**minoglycosides
*   **A**erobes Avoid **M**etronidazole
*   **G**ram-negatives Veto **V**ancomycin
*   **M**ycoplasmas Pass on **P**enicillin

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
