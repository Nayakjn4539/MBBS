---
status: pending
tags: []
subject: Pharmacology
topic: Sulfonamides, Cotrimoxazole And Quinolone
up: 931
---

# Sparfloxacin

Sparfloxacin is a member of the fluoroquinolone antibiotics class, primarily recognized for its activity against certain resistant and atypical pathogens, but heavily limited by its severe adverse effect profile. 

> [!warning] Diagram Alert
> flowchart showing the clinical indications, major adverse effects including phototoxicity and prolonged QTc, and the current clinical status and withdrawal of sparfloxacin

#### Antimicrobial Spectrum and Clinical Indications
Sparfloxacin has an extended spectrum compared to earlier [[Fluroquinolones|fluoroquinolones]] and is notable for its specific clinical applications:
*   **Target Organisms:** It exhibits strong activity against Gram-positive bacteria.
*   **Respiratory Infections:** It is indicated for the treatment of [[atypical pneumonia]] and acute exacerbations of [[chronic bronchitis]].
*   **ENT Infections:** Used in the management of sinusitis and other ENT infections.
*   **Other Infections:** Highly effective against [[chlamydial infections]].

#### Major Adverse Effects
The clinical utility of Sparfloxacin is severely restricted due to its high propensity for dangerous toxicities:
*   **Phototoxic reactions:** These occur very frequently. Patients prescribed this medication must be strongly cautioned to avoid exposure to the sun.
*   **Cardiotoxicity:** Prolongation of QTc interval has been recorded in approximately 3% of recipients. This significant electrocardiographic abnormality has led to fatal [[Common pre-operarive problems and management#Arrhythmias|arrhythmias]] in some patients.

#### Current Clinical Status
*   Due to the unacceptable risk of fatal arrhythmias and severe phototoxicity, Sparfloxacin has been largely discontinued in many parts of the world, including the United States.
*   However, it has not yet been withdrawn and remains available for use in India.

#### Dosage, Administration, and Formulations
| Parameter | Details |
| :--- | :--- |
| **Oral Dosage** | 200–400 mg once daily (OD). |
| **Oral Formulations (Tablets)** | Available under brand names such as TOROSPAR (200 mg, 400 mg), SPARTA, SPARQUIN, and SPAR-DAC (100 mg, 200 mg). |
| **Ophthalmic Formulations** | Available as 0.3% eye drops under brand names like ZOSPAR, SPARC, and EYPAR. |

#### Memory Aid: Mnemonic for Sparfloxacin
To easily remember the defining characteristics and toxicities of Sparfloxacin, use the mnemonic **SPAR**:
*   **S**unlight sensitivity (Severe phototoxic reactions)
*   **P**neumonia (Atypical pneumonia)
*   **A**rrhythmias (Fatal QTc interval prolongation)
*   **R**espiratory & ENT (Used for chronic bronchitis and sinusitis)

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
