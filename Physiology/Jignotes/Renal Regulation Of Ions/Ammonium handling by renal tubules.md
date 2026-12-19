---
status: pending
tags: []
subject: Physiology
topic: Renal Regulation Of Ions
up: 367
---

### Ammonium Handling by Renal Tubules

The handling of ammonium ($NH_4^+$) and [[ammonia]] ($NH_3$) by the renal tubules is a critical component of acid-base homeostasis. It provides the primary mechanism for the kidney to excrete non-volatile acids and replenish depleted stores of bicarbonate ($HCO_3^-$). 

#### Ammoniagenesis (Production of Ammonium)
The production of $NH_4^+$ occurs predominantly within the epithelial cells of the [[proximal convoluted tubule]] (PCT). 
*   **Substrate:** The primary precursor is the amino acid [[glutamine]], which is transported into the tubular cells.
*   **Enzymatic Reactions:**
    1.  **Glutaminase** catalyzes the breakdown of glutamine into glutamate and $NH_3$ (ammonia).
    2.  **Glutamate dehydrogenase** then converts glutamate into **$\alpha$-ketoglutarate** and an additional $NH_4^+$ ion.
    3.  Subsequent metabolism of $\alpha$-ketoglutarate utilizes 2 $H^+$ ions, which ultimately frees up 2 $HCO_3^-$ molecules.
*   **Net Result:** The metabolism of one glutamine molecule yields two molecules of $NH_4^+$ and two molecules of new $HCO_3^-$. 

> [!warning] Diagram Alert
> Flowchart showing the intracellular metabolism of Glutamine in the proximal tubule cell, yielding alpha-ketoglutarate, NH4+, and new HCO3- which enters the peritubular capillary

#### Segmental Handling of Ammonium

Ammonium handling is a complex, multi-step process involving secretion, reabsorption, and secondary secretion across different segments of the [[nephron]].

| Nephron Segment | Major Role in Ammonium Handling | Mechanism of Action |
| :--- | :--- | :--- |
| **Proximal Tubule** | Production and Initial Secretion | $NH_4^+$ is secreted into the tubular lumen via a Na+-NH4+ exchanger in the apical membrane. Meanwhile, newly generated $HCO_3^-$ is transported across the basolateral membrane into the bloodstream. |
| **Thick Ascending Limb (Loop of Henle)** | Reabsorption and Interstitial Accumulation | Secreted $NH_4^+$ is reabsorbed from the tubular fluid. It substitutes for $K^+$ on the apical **Na+-K+-2Cl- symporter (NKCC2)**. This causes $NH_4^+$ to accumulate heavily in the [[medullary interstitium]]. |
| **[[Collecting Duct]]** | Final Secretion and Trapping | $NH_3$ diffuses from the hyperosmotic medullary interstitium into the collecting duct lumen via specialized Rhesus glycoproteins (**Rhbg** and **Rhcg**). It is then "trapped" in the lumen as $NH_4^+$. |

#### The Concept of Diffusion Trapping in the Collecting Duct
The final excretion of ammonium relies heavily on the physicochemical properties of $NH_3$ and $NH_4^+$ in the collecting duct:
1.  **H+ Secretion:** The type A intercalated cells of the late distal tubule and collecting duct actively secrete $H^+$ into the tubular lumen via apical **H+-ATPase** and **H+-K+-ATPase** pumps. 
2.  **NH3 Diffusion:** Because $NH_3$ is lipid-soluble, it readily diffuses down its concentration gradient from the medullary interstitium into the acidic tubular fluid. 
3.  **Protonation and Trapping:** In the highly acidic environment of the lumen, $NH_3$ binds with the secreted $H^+$ to form $NH_4^+$. The $pK'$ of this reaction is 9.0, meaning at normal urine pH, the equilibrium strongly favors $NH_4^+$.
4.  **Excretion:** Because the tubular membrane is relatively impermeable to the charged, lipid-insoluble $NH_4^+$ ion, it remains "trapped" in the tubular fluid and is excreted in the urine, effectively eliminating a proton ($H^+$) from the body.

#### Regulation of Ammonium Excretion
The renal ammonium-ammonia buffer system is highly adaptable and physiologically controlled:
*   **Response to Acidosis:** A drop in systemic pH (acidemia) strongly stimulates renal glutamine metabolism and increases ammoniagenesis. Excretion of acid as $NH_4^+$ can increase significantly to balance the non-volatile acid load.
*   **Urinary pH:** In chronic acidosis, the amount of $NH_4^+$ excreted at any given urine pH increases because more $NH_3$ enters the tubular urine to act as a buffer.

#### Clinical Significance
*   **[[Metabolic Acidosis|Renal Tubular Acidosis]] (RTA):** In conditions like **Fanconi syndrome** (proximal RTA), there is a generalized defect in the proximal tubule. The failure to produce and excrete adequate $NH_4^+$ disrupts acid-base balance, leading to metabolic acidosis because the kidneys cannot excrete the daily non-volatile acid load.
*   **Hepatic Encephalopathy:** While the kidneys excrete $NH_4^+$, the liver is responsible for converting circulating ammonia into urea via the [[Urea Cycle\|urea cycle]]. In severe liver disease, ammonia accumulates in the blood and crosses the Blood-Brain Barrier, causing significant central nervous system toxicity.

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
