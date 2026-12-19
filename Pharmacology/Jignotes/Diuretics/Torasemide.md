---
status: pending
tags: []
subject: Pharmacology
topic: Diuretics
up: 638
---

# Torasemide

### Torasemide (Torsemide)

Torasemide is a highly efficacious loop diuretic (also known as a high-ceiling diuretic). It is chemically a sulfonamide derivative and is utilized primarily for the management of fluid overload and edematous conditions.

#### Mechanism of Action
*   **Site of Action:** Torasemide acts primarily on the thick ascending limb of the [[loop of Henle]].
*   **Target Receptor:** It reversibly blocks the Na+/K+/2Cl- cotransporter on the luminal membrane of the renal tubules.
*   **Physiological Effect:** 
    *   By inhibiting this transporter, it prevents the reabsorption of [[sodium]], [[potassium]], and chloride.
    *   It abolishes the lumen-positive transepithelial potential difference, which normally drives the paracellular reabsorption of divalent cations. This leads to a marked increase in the excretion of [[calcium]] and [[magnesium]].
    *   The high sodium load reaching the distal tubule and [[collecting duct]] results in profound [[Water diuresis and osmotic diuresis#Water Diuresis|water diuresis]] and further potassium secretion, leading to [[hypokalemia]].

> [!warning] Diagram Alert
> diagram illustrating the nephron highlighting the thick ascending limb and the mechanism of the na k 2cl symporter blockade by loop diuretics

#### Pharmacokinetics
*   **Absorption:** It is well absorbed orally. Compared to [[furosemide]], torasemide has better and more predictable oral bioavailability.
*   **Duration of Action:** It is the longest-acting drug among the [[loop diuretics]].
*   **Dosage:** The typical oral dose is 2.5–20 mg/day.

#### Clinical Indications
1.  **Congestive Heart Failure (CHF):** Used to relieve symptoms of pulmonary congestion and peripheral edema. It reduces circulating volume and preload.
2.  **Acute Pulmonary Edema:** Acts rapidly to reduce fluid volume and provide symptomatic relief.
3.  **Renal Insufficiency:** Remains effective even in patients with a low Glomerular Filtration Rate (GFR < 40 ml/min), where [[thiazide diuretics]] typically fail.
4.  **Hepatic Cirrhosis:** Used to manage [[ascites]] and cirrhotic edema, often in combination with spironolactone (a potassium-sparing diuretic) to counteract hypokalemia.
5.  **[[Cardiovascular Diseases|Hypertension]]:** Not typically a first-line antihypertensive but used when hypertension is complicated by [[chronic kidney disease]] or fluid retention.

#### Adverse Effects
*   **Hypokalemia:** Profound potassium loss can lead to [[cardiac arrhythmias]] and muscle cramps.
*   **[[Metabolic Alkalosis]]:** Due to enhanced secretion of [[Chemical acid-base buffer systems|hydrogen ions]] and potassium ions in the distal segments.
*   **[[Ototoxicity]]:** Can cause hearing loss or [[tinnitus]], especially when administered in high doses or with other ototoxic drugs.
*   **[[Gout and Hyperuricemia|Hyperuricemia]]:** Decreases the excretion of [[Uric Acid Synthesis Inhibitors\|uric acid]] by competing for proximal tubular secretion and increasing proximal reabsorption due to volume contraction, potentially precipitating gout.
*   **[[Hypocalcemia]] and [[Hypomagnesemia]]:** Increased urinary loss of calcium and magnesium.
*   **Hypovolemia and [[Metabolic Acidosis\|Dehydration]]:** Excessive diuresis can lead to volume depletion and [[Postural Hypotension|hypotension]].
*   **[[Diabetes Mellitus|Hyperglycemia]]:** Can cause a mild rise in blood sugar levels (though less marked than with thiazides).

#### Important Drug Interactions
*   **[[Digoxin]]:** Torasemide-induced hypokalemia heavily predisposes the patient to digoxin toxicity (increased binding of digoxin to the Na+/K+-ATPase pump). 
*   **[[Aminoglycosides]]:** Additive ototoxicity and nephrotoxicity when used concurrently.
*   **NSAIDs (e.g., [[Indomethacin]]):** Can blunt the diuretic effect by inhibiting prostaglandin synthesis, which normally helps maintain renal blood flow.

#### Comparison of Common Loop Diuretics

| Feature | Torasemide | Furosemide | [[Bumetanide]] |
| :--- | :--- | :--- | :--- |
| **Oral Absorption** | Excellent / Highly predictable | Variable / Often incomplete | Excellent / Highly predictable |
| **Duration of Action** | Longest acting | Shorter acting | Short acting |
| **Potency** | High | High | Most potent |
| **Chemical Class** | Sulfonamide | Sulfonamide | Sulfonamide |

#### Mnemonic for Torasemide & Loop Diuretics
To remember the key side effects, use the mnemonic **LOOP**:
*   **L**oss of electrolytes (Hypokalemia, Hypocalcemia, Hypomagnesemia)
*   **O**totoxicity (ringing in the ears)
*   **O**ver-diuresis (Dehydration, Hypotension)
*   **P**oor clearance of Uric Acid (Hyperuricemia / Gout)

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
