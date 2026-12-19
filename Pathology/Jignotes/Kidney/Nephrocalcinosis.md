---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 707
---

# Nephrocalcinosis

#### Definition
Nephrocalcinosis is a pathological condition characterized by the deposition of calcium salts within the renal parenchyma (specifically the renal tubules and renal interstitium). It is a classic manifestation of metastatic calcification, which occurs in apparently normal tissues secondary to systemic [[hypercalcemia]]. 

#### Etiology and Pathogenesis
The primary driver of nephrocalcinosis is prolonged or severe hypercalcemia. High levels of serum calcium lead to increased filtration and concentration of calcium by the kidneys, which eventually precipitates within the tubular structures.

*Mnemonic to remember causes of hypercalcemia leading to metastatic calcification:* **"MISHAP"**
*   **M**ultiple myeloma and metastatic bone tumors
*   **I**mmobilization
*   **S**arcoidosis
*   **H**yperparathyroidism (increased secretion of [[parathyroid hormone]])
*   **A**lkalosis (milk-alkali syndrome)
*   **P**aget's disease of bone / Primary hypercalcemia disorders

> [!warning] Diagram Alert
> flowchart showing pathogenesis of hypercalcemia leading to calcium precipitation in renal tubules and subsequent tubular damage

#### Morphologic Features
The morphological evaluation of the kidneys provides a definitive diagnosis of this condition.

*   **Gross Appearance:** The kidneys may appear normal in size initially but become shrunken in chronic stages. The cut surface reveals pale, chalky-white, gritty deposits primarily concentrated in the renal medulla, and occasionally in the renal cortex.
*   **Microscopic Appearance:** On standard H&E staining, calcium deposits appear as deeply basophilic (purplish-blue), amorphous, gritty, granular material. The deposits typically begin in the [[mitochondria]] of tubular epithelial cells and eventually accumulate in the tubular basement membranes and renal interstitium. *(Note: As an added pathological insight beyond the provided text, the presence of calcium may elicit a localized foreign body giant cell reaction and subsequent interstitial fibrosis)*.

#### Special Histochemical Stains
To definitively confirm the presence of calcium salts in the tissue, specific histochemical stains are employed in the pathology laboratory:
*   **Von Kossa stain:** Imparts a dense black color to the calcium deposits.
*   **Alizarin red S stain:** Imparts a red-orange color to the calcium deposits.

#### Clinical Manifestations and Complications
Patients may initially be asymptomatic, but progressive calcium deposition leads to significant structural and functional renal impairment. 

*   **Renal Insufficiency and [[Acute renal failure|Renal Failure]]:** Extensive calcification causes direct damage to the renal tubules, ultimately progressing to [[chronic renal failure]].
*   **Increased Susceptibility to Infection:** The structural damage and calcified debris act as a nidus for bacterial colonization. Patients are highly prone to developing [[acute pyelonephritis]] and [[chronic pyelonephritis]].
*   **Tubular Dysfunction:** Impaired concentrating ability often manifests as polyuria and polydipsia.

#### Differential Comparison

| Feature | Nephrocalcinosis | Nephrolithiasis |
| :--- | :--- | :--- |
| **Definition** | Deposition of calcium within the renal parenchyma | Formation of solid stones within the [[Pharmacological Actions and Adverse Effects of Direct Agonists of Cholinergics#Urinary Tract\|urinary tract]] collecting system |
| **Primary Location** | Renal tubules and interstitium | Renal pelvis, minor calyces, or [[ureters]] |
| **Pathogenesis** | Mostly secondary to hypercalcemia (metastatic calcification) | Supersaturation of urine (e.g., hypercalciuria, altered urine pH) |
| **Clinical Presentation** | Often asymptomatic early; slowly leads to renal failure | Presents acutely with severe renal colic and [[hematuria]] |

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
