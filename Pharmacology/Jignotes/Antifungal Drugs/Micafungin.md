---
status: pending
tags: []
subject: Pharmacology
topic: Antifungal Drugs
up: 1059
---
# Micafungin

### Overview of Micafungin

Micafungin is a water-soluble, semisynthetic antifungal agent belonging to the echinocandin class, derived from the fungus *Coleophoma empedri*. It acts as a potent treatment for systemic yeast infections and is administered exclusively via the intravenous route. 

### Mechanism of Action
Micafungin disrupts the structural integrity of the fungi by inhibiting the synthesis of **1,3-beta-D-glucan**. 
*   1,3-beta-D-glucan is an essential polysaccharide component of the fungal cell wall.
*   Inhibition weakens the cell wall, leading to osmotic susceptibility, cellular instability, and ultimately fungal cell death.

> [!warning] Diagram Alert
> Mechanism of action of echinocandins showing the targeted inhibition of 1,3-beta-D-glucan synthase enzyme at the fungal cell wall

### Antimicrobial Spectrum
*   **Fungicidal:** Highly active against *[[Candida Albicans|Candida]]* species, including both albicans and non-albicans strains.
*   **Fungistatic:** Demonstrates static activity against *[[Aspergillus]]* species (though not primarily approved or indicated for [[aspergillosis]]).
*   **Lack of Activity:** It lacks clinically useful activity against dimorphic fungi (e.g., *[[Histoplasma capsulatum]]*), *[[Cryptococcus neoformans]]*, *Trichosporon* spp., *Fusarium* spp., and the agents causing [[mucormycosis]].

### Pharmacokinetics (ADME)
*   **Absorption & Administration:** Has linear pharmacokinetics over a wide range of doses (1–3 mg/kg) but is not absorbed orally; it must be infused via intravenous administration over 1 hour. 
*   **Distribution:** Extremely high plasma protein binding (~98-99%), primarily to alpha1-acid glycoprotein. 
*   **Metabolism:** Only small amounts are metabolized in the liver, predominantly by arylsulfatase and catechol O-methyltransferase. Hydroxylation by CYP3A4 is barely detectable. 
*   **Excretion:** Extensively undergoes biliary excretion. The terminal half-life is roughly 12 to 15 hours.
*   **Special Populations:** 
    *   Exhibits age-dependent clearance in pediatric patients: rapid clearance in premature infants and intermediate clearance in children aged 2 to 8 years, compared to adults.
    *   Unlike [[caspofungin]], **no dose reduction is required** for patients with moderate hepatic failure or renal insufficiency.

### Therapeutic Uses and Dosage
Micafungin is considered a first-line option for systemic *Candida* infections and does not require a loading dose. 

| Indication | Adult Dosage |
| :--- | :--- |
| **[[Invasive candidiasis]]** (including **candidemia**) | 100 mg IV once daily |
| **Esophageal candidiasis** | 150 mg IV once daily |
| **Prophylaxis of *Candida* infections** (in patients undergoing hematopoietic stem cell transplantation) | 50 mg IV once daily |

### Drug Interactions
*   Echinocandins generally have a very clean interaction profile compared to azole antifungal drugs because they are not major substrates for cytochrome P450 enzymes.
*   In normal volunteers, micafungin acts as a mild inhibitor of CYP3A4, which can slightly increase the area under the curve (AUC) of nifedipine (by 18%) and [[sirolimus]] (by 21%).
*   Importantly, it has **no effect** on the clearance of [[tacrolimus]].

### Adverse Effects
Echinocandins are generally well tolerated, though patients may occasionally experience:
*   Histamine-mediated infusion reactions (e.g., flushing, rash, or pruritus) if infused too rapidly, though less frequent than with other lipopeptides.
*   Phlebitis at the injection site.
*   Mild gastrointestinal upset or minor laboratory abnormalities (e.g., slight elevations in hepatic transaminases). 

### Exam-Ready Mnemonic
To easily recall the core features of Micafungin, remember **MICA**:
*   **M** - **M**acromolecule inhibitor (*1,3-beta-D-glucan* in the fungal wall).
*   **I** - **I**V administration exclusively.
*   **C** - **C**andidiasis treatment (Esophageal, Invasive, & Prophylaxis).
*   **A** - **A**rylsulfatase metabolism (No hepatic failure dose adjustment needed!).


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
