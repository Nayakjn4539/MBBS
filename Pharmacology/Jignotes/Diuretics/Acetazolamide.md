---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 651
Date: 2026-09-18
Time: 19:14
video link:
---

# Acetazolamide

Acetazolamide is the prototype of the [[carbonic anhydrase inhibitors]] class of diuretics. Chemically, it is a sulfonamide derivative that acts as a non-competitive, reversible inhibitor of the enzyme carbonic anhydrase.

#### Site and Mechanism of Action
*   **Site of Action:** The primary site of action is the [[proximal convoluted tubule]] (PCT) of the [[nephron]].
*   **Mechanism:** By inhibiting carbonic anhydrase, the drug significantly reduces the absorption of bicarbonate ions from the glomerular filtrate. 
*   **Secondary Actions:** Beyond the [[kidney]], it decreases the formation of [[aqueous humor]] in the eye and reduces the production and pH of the [[cerebrospinal fluid]] (CSF).

> [!warning] Diagram Alert
> flowchart showing the mechanism of action of acetazolamide in the proximal convoluted tubule highlighting carbonic anhydrase inhibition and bicarbonate loss

#### Pharmacological Effects
| Physiological Parameter | Effect of Acetazolamide |
| :--- | :--- |
| **Urine pH** | Highly alkaline (due to increased bicarbonate excretion) |
| **Blood pH** | Decreased (leads to [[metabolic acidosis]]) |
| **[[Potassium]]** | Increased excretion leading to [[hypokalemia]] |
| **[[Calcium]]** | Reduced excretion (risk of [[hypercalcemia]]) |

#### Clinical Indications
Despite being classified as a diuretic, acetazolamide has a low efficacy as a single agent for inducing diuresis, because its effectiveness decreases as plasma bicarbonate is depleted. It is primarily used for specific conditions rather than routine fluid mobilization:

1.  **[[Glaucoma]]:** It is a major indication for the drug. It is utilized in open-angle glaucoma and preoperatively in acute-angle closure glaucoma to lower intraocular pressure.
2.  **[[Acute mountain sickness]]:** Used prophylactically and symptomatically. It works by altering carbon dioxide transport and decreasing the formation of cerebrospinal fluid while lowering its pH.
3.  **[[Metabolic alkalosis]]:** Highly effective in correcting alkalosis, especially when induced by other diuretics leading to severe hydrogen ion loss.
4.  **[[Epilepsy]]:** Used as an adjuvant therapy because it increases the seizure threshold. It is occasionally used for [[absence seizures]], though its usefulness is limited by the rapid development of pharmacological tolerance.
5.  **Familial periodic paralysis:** Provides relief in this rare genetic syndrome.
6.  **Renal conditions:** Off-label use for the prevention of cystine renal calculi and treating severe [[hyperphosphatemia]] by increasing urinary phosphate excretion.

#### Adverse Effects
When used in moderate dosages, adverse effects are generally minimal, but long-term or high-dose therapy can lead to significant complications:
*   **Metabolic & Electrolyte:** Metabolic acidosis and hypokalemia are very common. 
*   **Neurological:** Drowsiness, fatigue, and paresthesias.
*   **Gastrointestinal:** Abdominal discomfort and [[Epidemiology & control of acute diarrheal disease|diarrhea]].
*   **Hypersensitivity:** Because it is a sulfonamide derivative, it can cause [[fever]] and skin rashes.
*   **Hematological:** Bone marrow depression is a rare but extremely serious complication.

#### Contraindications
*   **Liver disease / [[Chronic Liver Disease|Cirrhosis]]:** Strictly contraindicated. The alkaline urine prevents the urinary elimination of [[ammonia]], which can precipitate hepatic encephalopathy and hepatic coma.
*   **Chronic obstructive pulmonary disease (COPD):** Should be avoided as it increases the risk of worsening [[acidosis]].
*   **Sulfonamide hypersensitivity:** Cross-reactivity can occur. 

#### Mnemonics for Acetazolamide
**Uses: "GAME"**
*   **G**laucoma
*   **A**cute mountain sickness / Alkalosis (Metabolic)
*   **M**uscle weakness (Familial periodic paralysis)
*   **E**pilepsy (Absence seizures)

**Adverse Effects: "BASH P"**
*   **B**one marrow depression
*   **A**cidosis (Metabolic)
*   **S**ulfonamide hypersensitivity
*   **H**ypokalemia
*   **P**aresthesias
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
