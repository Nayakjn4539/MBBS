---
status: pending
tags: []
subject: Physiology
topic: Renal Tubular Reabsorption And Secretion
up: 340
---


# Principal Cells of the Collecting Duct

Principal cells are the predominant epithelial cell type found in the late distal tubule and the [[collecting duct]] of the [[nephron]]. They play a vital physiological role in the fine-tuning of renal tubular reabsorption and renal tubular secretion, specifically governing the homeostasis of [[sodium]] (Na+), [[potassium]] (K+), and water. 

### Major Functions
*   **Reabsorption:** Sodium (Na+) and Water (H2O)
*   **Secretion:** Potassium (K+)

> [!warning] Diagram Alert
> schematic of a principal cell in the collecting duct showing apical ENaC, ROMK, AQP2 channels and basolateral Na-K-ATPase and AQP3, AQP4 channels

---

### Mechanism of Ion Transport

The movement of ions in the principal cells relies on the establishment of a favorable electrochemical gradient, primarily driven by basolateral active transport.

#### 1. Basolateral Membrane Transport
*   **Na+,K+-ATPase pump:** Located on the basolateral membrane, this pump actively extrudes 3 Na+ out of the cell into the [[Chemical acid-base buffer systems|interstitial fluid]] and pumps 2 K+ into the cell. 
*   **Function:** It maintains a *low intracellular Na+ concentration* and a *high intracellular K+ concentration*, creating the primary chemical gradients required for apical transport.

#### 2. Apical (Luminal) Membrane Transport
*   **Epithelial Na+ channels (ENaC):** Na+ enters the principal cell from the tubular fluid across the apical membrane via diffusion through these highly selective channels. The negative intracellular voltage facilitates this entry.
*   **Renal outer medullary potassium channels (ROMK):** The primary channel mediating K+ secretion into the tubular lumen, driven by the high intracellular K+ concentration established by the basolateral pump.
*   **BK channels (Big Potassium channels):** Another type of apical K+ channel that is activated by elevations in intracellular [[calcium]] ([Ca2+]) and increased tubular fluid flow rate.
*   **K+/Clâˆ’ symporter (KCC1):** Contributes to K+ secretion coupled with Cl- extrusion.

#### 3. Paracellular Transport
*   **Chloride reabsorption:** The influx of positively charged Na+ ions through ENaC leaves the tubular lumen with a net negative charge (lumen-negative transepithelial voltage). This negative luminal voltage provides the electrical driving force for the paracellular reabsorption of chloride (Cl-) through the tight junctions.

---

### Mechanism of Water Transport

Unlike the proximal tubule, the collecting duct is relatively impermeable to water at baseline. Water reabsorption here is strictly facultative and hormonally regulated.

*   **Apical Membrane:** Contains **Aquaporin-2 (AQP2)** water channels. The insertion of these channels into the apical membrane is highly dependent on hormonal signaling.
*   **Basolateral Membrane:** Contains **Aquaporin-3 (AQP3)** and **Aquaporin-4 (AQP4)** water channels, which are constitutively expressed and allow water that has entered the cell to exit into the [[peritubular capillaries]].

---

### Hormonal Regulation 

The transport pathways in the principal cells are under strict endocrine control to maintain [[Normal maintenance fluid and electrolyte requirements|extracellular fluid volume]] and [[blood pressure]].

| Hormone | Source | Primary Action on Principal Cells | Cellular Mechanism |
| :--- | :--- | :--- | :--- |
| **[[Aldosterone]]** | [[Zona glomerulosa]] of the [[adrenal cortex]] | â†‘ Na+ reabsorption <br> â†‘ K+ secretion | 1. Upregulates and inserts more apical ENaC <br> 2. Increases apical ROMK channels <br> 3. Increases basolateral Na+,K+-ATPase pumps <br> *Result: Drives Na+ retention and K+ loss.* |
| **[[Antidiuretic hormone]] ([[Antidiuretic Hormone\|ADH]] / Arginine vasopressin)** | Synthesized in [[Adrenal Gland\|hypothalamus]], secreted by posterior pituitary | â†‘ Water reabsorption | Binds to basolateral **V2 receptors** â†’ activates adenylyl cyclase/[[Adenylyl Cyclase-cAMP System\|cAMP]] pathway â†’ causes vesicles containing **AQP2** to fuse with the apical membrane. |

---

### Applied Physiology & Clinical Correlates

#### Genetic Channelopathies
*   **[[Regulation of ECF volume#Liddle Syndrome|Liddle syndrome]]:** A rare autosomal dominant disorder caused by an *activating mutation* in the Î² or Î³ subunit of ENaC. This leads to continuous, unregulated Na+ reabsorption resulting in severe [[Systemic hypertension|hypertension]], [[hypokalemia]], and [[metabolic alkalosis]] (resembling hyperaldosteronism, but with extremely low aldosterone levels).
*   **Pseudohypoaldosteronism (PHA):** Characterized by renal resistance to aldosterone. 
    *   *Autosomal recessive form:* Caused by *inactivating mutations* in ENaC subunits.
    *   *Autosomal dominant form:* Caused by an inactivating mutation in the mineralocorticoid receptor.
    *   *Presentation:* Hypotension, salt wasting, and [[hyperkalemia]] despite markedly elevated plasma aldosterone levels.

#### Pharmacology
*   **[[Potassium-sparing diuretics]]:** These drugs target the principal cells to promote mild diuresis while preventing the K+ loss typically seen with [[loop diuretics]] or [[thiazide diuretics]].
    *   *ENaC inhibitors:* **Amiloride** and **Triamterene** directly block the apical Na+ channels.
    *   *Mineralocorticoid receptor antagonists:* **Spironolactone** and **Eplerenone** competitively bind to the aldosterone receptor, preventing the aldosterone-induced transcription of ENaC, ROMK, and Na+,K+-ATPase.

---

**Mnemonic:**
To remember the functions of the Principal Cells, remember they are the **PAL**s of the collecting duct:
*   **P**otassium secretion
*   **A**ldosterone and **A**DH responsive
*   **L**iquid (Water) & Na+ reabsorption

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
