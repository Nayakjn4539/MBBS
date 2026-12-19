---
status: pending
tags: []
subject: Pharmacology
topic: Antitubercular Drugs
up: 1031
---

# Para-Aminosalicylic Acid

### Para-Aminosalicylic Acid (PAS)

Para-Aminosalicylic Acid (PAS) was discovered in 1943 and introduced in 1946 as the second effective drug for the treatment of [[tuberculosis]]. Currently, it is categorized as a Group C drug or second-line antitubercular drug reserved for the management of Multidrug-Resistant Tuberculosis (MDR-TB). 

#### Mechanism of Action
Para-Aminosalicylic Acid acts primarily as a bacteriostatic agent against [[Mycobacterium tuberculosis]]. 
*   **Classical Theory**: Structurally related to para-aminobenzoic acid (PABA) and [[sulfonamides]], it acts as a competitive inhibitor of dihydropteroate synthase (folP1/P2) / folate synthase. 
*   **Modern Insight**: Recent metabolomics evidence reveals that PAS actually acts as a prodrug whose active metabolites inhibit the growth of Mycobacterium tuberculosis downstream of the dihydropteroate synthase step.
*   It does not significantly add to the primary efficacy of other active tuberculocidal drugs but helps to delay the development of [[drug resistance]], possibly by directly inhibiting episomal resistance transfer.

> [!warning] Diagram Alert
> Flowchart demonstrating the mechanism of action of Para-Aminosalicylic acid acting as a prodrug to disrupt the folate synthesis pathway of Mycobacterium tuberculosis

#### Antimicrobial Spectrum and Resistance
*   **Spectrum**: PAS is exclusively a tuberculostatic drug. It has no clinical activity against other bacteria, which may be attributed to differences in the affinity of its target [[Enzyme|enzymes]] in Mycobacterium tuberculosis compared to other organisms. Most strains are sensitive in vitro to a concentration of 1 mg/L.
*   **Bacterial Resistance**: Resistance to PAS is slow to develop. Genetic mechanisms include mutations in specific [[Gene|genes]] such as **thyA** (thymidylate synthase gene), **folC**, and **ribD**. Mutations or deletions in the folate pathway genes (like dfrA and thyA) lead to PAS resistance in up to 61% of isolates. 

#### Pharmacokinetics (ADME)
*   **Absorption**: Oral bioavailability exceeds 90%. Administering PAS with a meal increases the $C_{max}$ 1.5-fold and the Area Under the Curve (AUC) 1.7-fold compared to the fasting state. Taking it with food also greatly reduces gastric irritation.
*   **Distribution**: It distributes widely into most body tissues and fluids, except for the [[cerebrospinal fluid]] (CSF), where its penetration is poor. Plasma protein binding ranges from 50% to 60%.
*   **Metabolism**: About 50% of the drug undergoes extensive N-acetylation in the liver to form N-acetyl PAS, which is a potential hepatotoxin. 
    *   *Drug Interaction*: PAS competes with the acetylation of [[Isoniazid]] (INH), thereby prolonging the plasma half-life of INH.
*   **Excretion**: Over 80% is rapidly excreted via the kidneys through [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]] and [[tubular secretion]]. More than half of this is in the form of the acetylated compound. The elimination half-life is very short (approximately 1 to 2 hours). Doses must be reduced in patients with renal dysfunction.

#### Clinical Uses and Administration
*   **Indications**: PAS is indicated strictly for resistant tuberculosis / Multidrug-Resistant Tuberculosis (MDR-TB). It is typically utilized when standardized regimens containing Group A and B drugs are not possible or cannot be used.
*   **Dosage**:
    *   **Adults**: 10 to 12 grams (or 200 mg/kg) per day given orally in divided doses (typically divided into three equal portions after meals).
    *   **Children**: 150 to 300 mg/kg per day administered in three or four divided doses.
*   **Formulations**: Frequently administered as a sodium salt or calcium salt (to improve gastric tolerance). Note that the sodium salt requires monitoring for sodium overload.

#### Adverse Effects
Patient acceptability of PAS is notoriously poor, with 10% to 30% of patients experiencing untoward effects, primarily affecting the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].
*   **Gastrointestinal**: Severe anorexia, nausea, epigastric pain, and vomiting are the most prominent and frequent dose-limiting side effects.
*   **Hypersensitivity**: Skin rashes, [[fever]], and malaise.
*   **Hepatic**: Liver dysfunction and hepatotoxicity (linked to its acetylated metabolite).
*   **Endocrine**: Prolonged use can induce [[goiter]] (enlarged [[thyroid gland]]).
*   **Others**: [[Hypokalemia]], fluid retention (due to sodium load from sodium PAS), and rarely blood dyscrasias.

> **Mnemonic for PAS Adverse Effects: "PASTA"**
> **P** - Peptic pain / GI intolerance (very common)
> **A** - Allergic reactions (rashes, fever)
> **S** - Sodium overload (with Sodium-PAS)
> **T** - Thyroid enlargement (Goiter)
> **A** - Acetylation interactions (prolongs INH half-life; hepatotoxicity)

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
