---
status: pending
tags: []
subject: Biochemistry
topic: Transport Mechanisms
up: 48
---

# Aquaporins

### Overview of Aquaporins
Aquaporins (AQPs) are a specialized family of integral transmembrane proteins that function as highly selective water channels in the [[plasma membrane]] of cells. They facilitate the rapid, passive movement of water molecules across cell membranes down their osmotic gradient without the need for ATP, while maintaining strict control over the passage of other molecules.

> [!warning] Diagram Alert
> Structure of an aquaporin tetramer embedded in a lipid bilayer, highlighting a single monomer's central pore with water molecules passing through, specifically showing interaction with conserved asparagine residues

### Structural Characteristics and Mechanism
*   **Tetrameric Assembly:** AQPs form a tetramer within the membrane. However, each of the four individual monomers contains its own functional channel pore that independently transports water.
*   **Ion and Proton Exclusion:** A hallmark of aquaporins is their ability to transport water while strictly excluding ions and protons (like $H^+$ or hydronium ions, $H_3O^+$). This prevents the dissipation of the cellular electrochemical gradient and pH gradient.
*   **Mechanism of Exclusion:** The exclusion of protons is achieved via two highly conserved asparagine residues lining the narrowest part of the channel. The oxygen atom of a transiting water molecule binds to these residues, locking the water molecule in a conformation that prevents it from participating in a proton relay (Grotthuss mechanism). 
*   **Pharmacological Inhibition:** Certain aquaporins, notably AQP1, are reversibly inhibited by mercuric chloride ($HgCl_2$).

### Classification
Aquaporins are broadly divided into two subfamilies based on their permeability:
1.  **True Aquaporins:** Highly selective channels permeable *only* to water (e.g., AQP1, AQP2, AQP4, AQP5).
2.  **Aquaglyceroporins:** Permeable to water as well as small uncharged solutes such as [[glycerol]], urea, polyols, purines, and pyrimidines (e.g., AQP3, AQP7, AQP9).

### Tissue Distribution and Specific Functions
Mammals possess at least 11 identified AQPs (AQP0 to AQP10). Their tissue-specific expression reflects their diverse physiological roles.

| Aquaporin Type | Major Tissue Locations | Primary Functions |
| :--- | :--- | :--- |
| **AQP0** | Lens of the eye | Maintains fluid balance and transparency in lens fiber cells. |
| **AQP1** | [[Red Cells\|Erythrocytes]], Proximal tubules (kidney), Choroid plexus, Ciliary epithelium | Osmotic protection of red blood cells; [[cerebrospinal fluid]] production; [[aqueous humor]] production; major water reabsorption in the kidney. |
| **AQP2** | [[Collecting Duct\|Collecting ducts]] (kidney apical membrane) | ADH-dependent water reabsorption to concentrate urine. |
| **AQP3, AQP4** | Collecting ducts (basolateral membrane), Brain, Lungs | Reabsorption of water into the blood; cerebrospinal fluid balance; bronchial fluid secretion. |
| **AQP5** | [[Salivary glands]], Lacrimal glands, Sweat glands, Lungs | Production of saliva, tears, and sweat; alveolar hydration. |
| **AQP7, AQP9** | Adipose tissue, Liver, Leukocytes | Act as aquaglyceroporins mediating the transport of glycerol and urea for metabolism. |

### Hormonal Regulation (The AQP2 Model)
While many AQPs are constitutively expressed in the membrane, **AQP2** is uniquely regulated by [[Antidiuretic hormone]] (ADH, or Vasopressin):
1.  **Stimulation:** Under conditions of dehydration, the posterior pituitary releases ADH.
2.  **Signaling Cascade:** ADH binds to V2 receptors on the basolateral surface of renal collecting duct cells, activating adenylate cyclase and increasing intracellular [[Adenylyl Cyclase-cAMP System|cAMP]].
3.  **Translocation:** Protein kinase A (PKA) phosphorylates AQP2 subunits. This triggers intracellular vesicles containing AQP2 to fuse with the apical plasma membrane.
4.  **Action:** Water rapidly enters the cells from the tubular lumen to be reabsorbed into the blood, producing concentrated urine.
5.  **Recovery:** When ADH levels drop, AQP2 is resequestered into the cytoplasm via [[endocytosis]].

**Mnemonic:** 
To remember the ADH-regulated aquaporin: 
**"AQP-2 is for TWO much pee!"** 
*(If AQP-2 is defective, you get too much pee, as seen in Diabetes Insipidus. It is localized in the renal **Tubu**les).*

### Clinical Significance & Pathologies

*   **[[Nephrogenic Diabetes Insipidus]] (NDI):** 
    *   **Pathophysiology:** Caused by genetic mutations in the *AQP2* gene or a defective vasopressin receptor preventing AQP2 insertion into the apical membrane.
    *   **Clinical Presentation:** Severe polyuria (excretion of massive volumes of very dilute urine) and compensatory polydipsia. Patients cannot concentrate their urine even in the presence of high ADH. If water intake is insufficient, it leads to severe dehydration and [[hypernatremia]].
*   **Fluid Overload States:** 
    *   In conditions like [[Heart failure|congestive heart failure]], [[Primary Biliary Cirrhosis\|liver cirrhosis]], and normal pregnancy, there is an abnormal, continuous upregulation of AQP2. 
    *   This leads to excessive water retention, contributing to expansion of [[Normal maintenance fluid and electrolyte requirements|extracellular fluid volume]] and [[edema]].
*   **[[Congenital Cataract|Congenital Cataracts]]:** 
    *   Mutations in the gene encoding **AQP0** disrupt the delicate fluid and ion balance required in the lens of the eye, leading to opacification and early-onset cataracts.
*   **Erythrocyte Osmotic Regulation:** 
    *   Erythrocytes possess a massive density of AQP1 (approx. $2 \times 10^5$ copies per cell). This allows them to rapidly shrink or swell in response to extreme [[osmotic pressure]] changes, notably when traveling through the highly hypertonic renal medulla, preventing cell lysis.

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
