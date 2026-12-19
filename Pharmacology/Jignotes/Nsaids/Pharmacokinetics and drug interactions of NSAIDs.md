---
status: pending
tags: []
subject: Pharmacology
topic: Nsaids
up: 167
---

# Pharmacokinetics and drug interactions of NSAIDs

### Pharmacokinetics of NSAIDs

The pharmacokinetic properties of Nonsteroidal anti-inflammatory drugs (NSAIDs) govern their onset, duration of action, and susceptibility to certain interactions and adverse effects. 

#### Absorption
*   **Oral Administration:** Most NSAIDs are rapidly and completely absorbed from the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]] following oral administration. 
*   **Rectal Administration:** Drugs like naproxen and [[indomethacin]] are also well absorbed rectally, though the rate of absorption may be slower compared to the oral route.
*   **Food Effect:** The presence of food in the stomach may delay the absorption of NSAIDs and prolong the time to reach peak plasma concentration, but it generally does not decrease the total bioavailability.

#### Distribution
*   **Protein Binding:** A hallmark feature of NSAIDs is that they are highly bound to [[plasma proteins]] (usually >90-99%), predominantly to [[albumin]]. 
*   **Volume of Distribution:** Due to high protein binding, they typically have a small [[volume of distribution]].
*   **Tissue Penetration:** They effectively penetrate synovial fluid, which is crucial for their anti-inflammatory action in conditions like[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]]. They also cross the placental barrier and are excreted in [[Breast milk is ideal & only food for infants till 6 months of age|breast milk]] in low concentrations.

#### Metabolism
*   **Hepatic Biotransformation:** Most NSAIDs undergo extensive metabolism in the liver. 
*   **Metabolic Pathways:** They undergo Phase I reactions (such as oxidation or demethylation via [[cytochrome P450]] enzymes) and Phase II reactions (primarily glucuronidation) to form water-soluble, inactive metabolites. 

#### Excretion
*   **Renal Clearance:** The metabolites and a very small fraction of unchanged drug are excreted primarily by the kidneys in the urine. 
*   **Age and Renal Impairment:** In elderly patients or those with declining [[Renal Function Tests|renal function]], the elimination half-life of NSAIDs is prolonged, necessitating dose reductions to avoid accumulation and toxicity.

> [!warning] Diagram Alert
> Flowchart showing the ADME pathway of NSAIDs, highlighting the extensive plasma protein binding and hepatic metabolism steps

---

### Drug Interactions of NSAIDs

Because of their high protein binding and their mechanism of inhibiting cyclooxygenase (COX) and prostaglandin synthesis, NSAIDs participate in numerous clinically significant drug interactions. 

#### 1. Pharmacokinetic Interactions
These interactions primarily occur at the levels of protein binding and renal excretion.

| Interacting Drug | Mechanism of Interaction | Clinical Consequence |
| :--- | :--- | :--- |
| **Warfarin** | NSAIDs compete for binding sites on plasma albumin, displacing warfarin. | Transiently increases free warfarin levels, escalating the risk of hemorrhage. |
| **[[Sulfonylureas]] (e.g., glibenclamide)** | Displacement from plasma proteins. | Increased free fraction of the drug, leading to an increased risk of [[Hypoglycemia in neonate\|hypoglycemia]]. |
| **[[Phenytoin]]** | Displacement from plasma albumin. | Increased free phenytoin levels, potentially causing phenytoin toxicity (e.g., ataxia, nystagmus). |
| **[[Methotrexate]]** | NSAIDs compete for the organic anion transporter in the renal tubules, decreasing the renal clearance of methotrexate. | Elevated methotrexate levels, leading to severe bone marrow suppression and [[Alcohol Toxicity\|hepatotoxicity]]. |
| **[[Lithium]]** | NSAIDs reduce renal blood flow via PG inhibition, decreasing the renal excretion of lithium. | Increased serum lithium levels, causing lithium toxicity (tremors, confusion, arrhythmias). |

#### 2. Pharmacodynamic Interactions
These interactions are largely related to the suppression of [[prostaglandins]] (PGs), which normally maintain renal perfusion, gastric mucosal integrity, and vascular tone.

*   **Diuretics (e.g., [[Furosemide]], Thiazides):** NSAIDs inhibit the synthesis of renal vasodilator prostaglandins (PGE2 and PGI2), which blunts the natriuretic and diuretic efficacy of [[loop diuretics]] and [[thiazide diuretics]].
*   **Antihypertensive Drugs (e.g., ACE inhibitors, Beta-blockers):** By causing sodium retention and water retention, NSAIDs antagonize the blood pressure-lowering effects of these medications.
*   **[[Potassium-sparing diuretics]] & ACE inhibitors:** Concurrent use with NSAIDs impairs renin and [[aldosterone]] secretion, significantly increasing the risk of life-threatening [[hyperkalemia]].
*   **Corticosteroids & Other NSAIDs:** Co-administration dramatically increases the risk of [[peptic ulcer disease]], [[Upper GI bleeding|gastrointestinal bleeding]], and mucosal damage.
*   **[[Antiplatelet Drugs]] (e.g., [[Clopidogrel]], low-dose [[Aspirin#Aspirin|Aspirin]]):** Concurrent use increases the risk of severe gastrointestinal hemorrhage due to combined inhibition of [[Platelets|platelet aggregation]] and depletion of cytoprotective gastric prostaglandins. 

> **Mnemonic for NSAID Interactions:** 
> Remember the acronym **"ALARM"** for the most critical drugs that interact with NSAIDs:
> *   **A**nticoagulants / **A**ntihypertensives (Warfarin risk increases; BP meds lose efficacy)
> *   **L**ithium (Clearance decreases, toxicity increases)
> *   **A**sthma meds / **A**ntacids (NSAIDs can trigger bronchospasm in susceptible patients; antacids alter absorption)
> *   **R**enal clearance drugs (Methotrexate toxicity)
> *   **M**etabolic drugs (Sulfonylureas displaced, causing hypoglycemia)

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
