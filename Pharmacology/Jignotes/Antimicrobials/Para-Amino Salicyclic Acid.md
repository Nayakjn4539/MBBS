---
status: pending
tags: []
subject: Pharmacology
topic: Antimicrobials
up: 910
---
# Para-Amino Salicyclic Acid

### Para-Amino Salicylic Acid (PAS)

[[Para-aminosalicylic acid]] (PAS) is a synthetic, second-line antitubercular drug that was discovered in 1943 and served as the second effective drug against [[tuberculosis]] (TB). Currently, it is categorized as a World Health Organization (WHO) Group C drug, reserved for the management of multidrug-resistant tuberculosis (MDR-TB) when regimens using Group A and B drugs cannot be formulated.

---

### Mechanism of Action
Para-aminosalicylic acid is a structural analogue of para-aminobenzoic acid (PABA), utilizing the folate synthesis pathway to exert its antimicrobial effects.

*   **Primary Action:** It acts as a competitive inhibitor of the bacterial enzyme dihydropteroate synthase (DHPS), which normally utilizes PABA to synthesize dihydrofolic acid.
*   **Prodrug Activity:** Recent metabolomics studies indicate that PAS functions as a prodrug. Its active metabolites block the growth of *[[Mycobacterium tuberculosis]]* downstream of dihydropteroate synthase. 
*   **Synergistic Resistance Delay:** When given alongside other antitubercular medications, PAS delays the development of resistance, likely by directly inhibiting episomal resistance transfer. 

> [!warning] Diagram Alert
> Flowchart demonstrating the structural similarity of PAS to PABA and its competitive inhibition in the mycobacterial folate synthesis pathway, specifically targeting dihydropteroate synthase (DHPS) and downstream enzymes

---

### Antimicrobial Spectrum and Resistance
*   **Spectrum:** PAS is highly selective for *Mycobacterium tuberculosis*. It exerts a **bacteriostatic** (tuberculostatic) effect against extracellular and intracellular bacilli. Most strains of *M. tuberculosis* are sensitive at concentrations around 1 mg/L.
*   **Lack of Broad Activity:** It possesses no clinically relevant activity against other bacteria, suggesting a unique affinity difference for the folate synthase of *M. tuberculosis* compared to other organisms.
*   **Resistance:** Resistance to PAS is generally slow to develop. When it occurs, it is driven by mutations in genes involved in the folate synthesis pathway or thymine nucleotide biosynthesis:
    *   Mutations in *thyA*, *folC*, and *ribD* account for up to 61% of PAS-resistant clinical isolates.
    *   Deletions of the entire *dfrA* and *thyA* genes have also been identified in some MDR-TB strains.

---

### Pharmacokinetics (ADME)

| Parameter | Pharmacokinetic Profile |
| :--- | :--- |
| **Absorption** | Nearly complete oral bioavailability (>90%). Co-administration with food increases the maximal plasma concentration ($C_{max}$) by 1.5-fold and the area under the curve ($AUC$) by 1.7-fold. |
| **Distribution** | Widely distributed throughout the body tissues but exhibits poor penetration into the [[cerebrospinal fluid]] (CSF). Protein binding is 50% to 60%. |
| **Metabolism** | Undergoes extensive hepatic metabolism (roughly 50%) via N-acetylation to form N-acetyl PAS, which is a potential hepatotoxin. |
| **Excretion** | Rapidly excreted in the urine (>80%) via both [[renal anatomy and Physiology#Glomerular Filtration\|glomerular filtration]] and [[tubular secretion]]. Over half is excreted as the acetylated metabolite. The half-life ($t_{1/2}$) is short (approximately 1 hour). |

**Important Drug Interaction:** PAS competes with [[Isoniazid]] (INH) for the same hepatic acetylation pathways. Co-administration of PAS decreases the acetylation of INH, thereby prolonging the half-life of INH.

---

### Clinical Uses and Dosing
*   **Indications:** Restricted primarily to the treatment of multidrug-resistant tuberculosis (MDR-TB) when safer or more efficacious first-line and second-line drugs (like [[Fluroquinolones|fluoroquinolones]] or injectable agents) cannot be used. 
*   **Dosage:** 
    *   *Adults:* 10 to 12 g (200 mg/kg) per day administered orally in 2 to 3 divided doses.
    *   *Pediatrics:* 150 to 300 mg/kg per day administered in 3 or 4 divided doses.
*   **Administration Guidelines:** Should be taken after meals to minimize gastrointestinal irritation and optimize absorption. It is often supplied as a sodium salt or calcium salt (which claims better gastric tolerance).

---

### Adverse Effects
Patient acceptability of PAS is notoriously poor, primarily due to a high incidence (10% to 30%) of adverse effects.

*   **Gastrointestinal:** Anorexia, nausea, vomiting, and severe epigastric pain are the most frequent dose-limiting toxicities.
*   **Metabolic & Endocrine:** [[Hypokalemia]] and drug-induced [[goiter]] (thyroid enlargement).
*   **Electrolyte Overload:** Risk of sodium overload if the sodium salt formulation is used in large doses (up to 12 g/day). 
*   **Hepatic:** Liver dysfunction including reversible elevation in transaminases; N-acetyl PAS is hepatotoxic.
*   **Hypersensitivity & Hematologic:** Skin rashes, drug fever, malaise, and rarely blood dyscrasias. 
*   **Renal Caution:** Dose reduction is strictly required in patients with renal dysfunction to prevent toxic accumulation of the drug and its acetylated metabolites.

#### **Mnemonic for PAS Side Effects: GOITER**
*   **G**astrointestinal intolerance (anorexia, nausea, severe epigastric pain)
*   **O**verload of Sodium (if Sodium-PAS salt is used)
*   **I**NH half-life prolonged (competes for hepatic acetylation)
*   **T**hyroid enlargement (Goiter)
*   **E**xtra/Allergic reactions (Skin rashes, fever)
*   **R**enal excretion (Requires dose adjustment in [[Acute renal failure|renal failure]])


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
