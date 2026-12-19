---
status: pending
tags: []
subject: Physiology
topic: Gastric Secretion
up: 629
---

# Composition of Gastric Juice

### Overview and Physical Properties of Gastric Juice

Gastric juice is a highly acidic fluid secreted by the various gastric glands and surface cells of the stomach. It plays a critical role in the initial stages of digestion, the absorption of essential vitamins, and immune defense.

*   **Volume:** Approximately **1 to 2.5 liters** per day (averaging ~1500 mL/day).
*   **pH:** Highly acidic, ranging from **0.7 to 4.0** (typically between 1.0 and 3.5 in the fasting state).
*   **Water Content:** 99.5%.
*   **Solid Content:** 0.5% (comprising both inorganic and organic substances).

### Chemical Composition

The solid components of gastric juice are broadly divided into inorganic and organic constituents. 

| Category | Constituents |
| :--- | :--- |
| **Inorganic Cations** | Hydrogen ions (H+), Sodium ions (Na+), Potassium ions (K+), [[Calcium\|Calcium ions]] (Ca2+), Magnesium ions (Mg2+) |
| **Inorganic Anions** | Chloride ions (Cl-), Phosphate ions (PO4 3-), Sulfate ions (SO4 2-), Bicarbonate ions (HCO3-) |
| **Organic Enzymes** | Pepsinogen, [[Rennin]], Gastric lipase, Gelatinase, Carbonic anhydrase, Lysozyme |
| **Other Organic Compounds** | [[Vitamin B12\|Intrinsic factor]], Mucin (Mucus) |

> [!warning] Diagram Alert
> Flowchart detailing the components of gastric juice divided into water, inorganic solids, and organic solids

*Mnemonic to remember the major organic constituents:*
**"PIG MRL"** 
*   **P**epsinogen
*   **I**ntrinsic factor
*   **G**elatinase
*   **M**ucin
*   **R**ennin
*   **L**ipase / **L**ysozyme

### Major Constituents and Their Functions

The functionality of gastric secretion relies heavily on the specific actions of its organic components and [[Nitric Acid and Hydrochloric Acid|hydrochloric acid]].

#### 1. Hydrochloric Acid (HCl)
*   **Secretion site:** Secreted by the [[parietal cells]] (oxyntic cells) located in the body and fundus of the stomach.
*   **Concentration:** Normal concentration is 40-60 mEq/L, but it can reach a maximum of up to 150 mEq/L during active secretion.
*   **Functions:** 
    *   Provides the highly acidic pH (1.8 to 3.5) necessary to convert inactive pepsinogen into active [[pepsin]].
    *   Provides the optimal acidic environment for pepsin to perform protein digestion.
    *   Acts as an antimicrobial agent to sterilize the ingested meal and kill microorganisms.

#### 2. Pepsinogen
*   **Secretion site:** Synthesized and secreted by the [[chief cells]] (peptic cells) located deeper in the gastric glands.
*   **Functions:** It is the inactive proenzyme (zymogen) form of pepsin. Once activated by hydrochloric acid, pepsin initiates the hydrolysis and digestion of dietary [[Protein|proteins]] by cleaving peptide bonds.

#### 3. Intrinsic Factor (IF)
*   **Secretion site:** Secreted by the parietal cells alongside HCl.
*   **Functions:** It is a crucial glycoprotein required for the binding and subsequent absorption of [[Vitamin B12]] (extrinsic factor) in the terminal ileum. 
*   **Clinical correlation:** Lack of intrinsic factor (e.g., due to gastric atrophy or gastrectomy) prevents Vitamin B12 absorption, leading to [[megaloblastic anemia]] (specifically [[pernicious anemia]]).

#### 4. Mucus (Mucin) and Bicarbonate
*   **Secretion site:** Secreted by mucous neck cells within the glands and surface mucous cells lining the entire gastric epithelium.
*   **Functions:** 
    *   Forms a thick, viscous, and alkaline mucosal barrier (often more than 1 mm thick) over the stomach lining.
    *   Buffers the secreted hydrochloric acid and protects the gastric mucosa from auto-digestion and mechanical excoriation.
    *   Provides lubrication for the smooth transport of chyme.

#### 5. Gastric Lipase
*   **Secretion site:** Secreted by the chief cells.
*   **Functions:** An enzyme that initiates the digestion of dietary [[fats]] (triglycerides) into fatty acids and glycerol, functioning alongside lingual lipase.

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
