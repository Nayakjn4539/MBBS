---
status: pending
tags: []
subject: Physiology
topic: Renal Tubular Reabsorption And Secretion
up: 343
---
# Tubular Secretion

### Basic Concept of Tubular Secretion

Tubular secretion is the highly selective transfer of substances from the [[peritubular capillaries]] into the tubular lumen of the [[nephron]]. While [[renal anatomy and Physiology#Glomerular Filtration|glomerular filtration]] and [[tubular reabsorption]] dictate the bulk of urine formation, secretion is the primary mechanism for clearing the blood of specific metabolic wastes, excess electrolytes, and foreign chemicals (drugs and toxins). 

This process is critical for:
*   Disposing of xenobiotics and protein-bound drugs that are poorly filtered by the glomerulus.
*   Regulating the plasma concentrations of $K^+$ and $H^+$.
*   Eliminating metabolic end-products like [[Routine urine analysis|creatinine]] and urea.

---

### Segmental Distribution of Tubular Secretion

#### 1. Proximal Tubule Secretion
The [[proximal convoluted tubule]] (PCT) is the major site for the secretion of organic anions and organic cations. Because many of these substances are bound to plasma proteins, they cannot be adequately filtered and must be actively secreted to be cleared from the body.

*   **Organic Anions and Cations**:
    *   *Endogenous substances*: Creatinine, [[bile salts]], oxalate, urate, [[Dopamine Precursor - Levodopa|dopamine]], [[epinephrine]], and [[norepinephrine]].
    *   *Exogenous substances (Drugs)*: [[Antibacterials that Inhibit Cell Wall Synthesis\|Penicillin]], [[Aspirin (Acetyl Salicylic Acid)|salicylates]], NSAIDs (NSAIDs), and various diuretics.
*   **Hydrogen Ion ($H^+$) Secretion**: 
    *   Occurs via secondary active transport using the Na+-H+ exchanger (NHE3) on the apical membrane. 
    *   Secreted $H^+$ combines with filtered bicarbonate ($HCO_3^-$) to facilitate bicarbonate reabsorption.
*   **Ammonium ($NH_4^+$) Secretion**: 
    *   Generated within the PCT cell from glutamine metabolism.
    *   Secreted into the lumen via a $Na^+$-$NH_4^+$ exchanger to aid in acid-base balance.

> [!warning] Diagram Alert
> Cellular mechanism of organic anion and cation transporters in the basolateral and apical membranes of proximal tubule cells

#### 2. Distal Tubule and Collecting Duct Secretion
The late [[distal convoluted tubule]] and the cortical collecting duct fine-tune electrolyte and acid-base balance through two specialized cell types:

**A. Principal Cells (Potassium Secretion)**
*   **Mechanism**: A two-step process. First, the basolateral Na+/K+ ATPase pump actively brings $K^+$ into the cell while extruding $Na^+$ into the interstitium. Second, $K^+$ diffuses passively from the cell interior into the tubular lumen down its concentration gradient through apical ROMK channels (renal outer medullary potassium channels) and BK channels ("big" potassium channels).
*   **Regulation**: Stimulated heavily by [[Aldosterone]], hyperkalemia, and increased tubular fluid flow rates.

**B. Type A Intercalated Cells (Hydrogen Secretion)**
*   **Mechanism**: Primary active transport. These cells possess an apical H+-ATPase and an H+-K+ ATPase pump that secrete $H^+$ into the tubular lumen.
*   **Gradient capability**: Unlike the PCT, the [[intercalated cells]] can secrete $H^+$ against a massive concentration gradient (up to 1000:1), lowering the urine pH to its maximal acidity of approximately 4.5.

> [!warning] Diagram Alert
> Mechanisms of potassium secretion by principal cells and hydrogen ion secretion by Type A intercalated cells in the late distal and collecting tubules

---

### Important Substances Secreted by the Kidney

| Substance | Primary Secretion Site | Mechanism / Clinical Note |
| :--- | :--- | :--- |
| **Para-aminohippuric acid (PAH)** | Proximal tubule | Secreted so rapidly that 90% is cleared from plasma in a single pass. Used clinically to calculate Renal Plasma Flow (RPF). |
| **[[Potassium]] ($K^+$)** | Late Distal Tubule & Collecting Duct | Key for preventing life-threatening [[hyperkalemia]]. Tightly regulated by Aldosterone. |
| **Hydrogen ions ($H^+$)** | Proximal Tubule & Intercalated Cells | Vital for maintaining blood pH. Secreted alongside urinary buffers like phosphate and ammonia. |
| **Creatinine** | Proximal Tubule | Mostly filtered, but a small fraction (approx 10%) is secreted. This slight secretion overestimates Glomerular Filtration Rate (GFR) slightly when measured via creatinine clearance. |
| **Drugs (Penicillin, Diuretics)** | Proximal Tubule | [[Loop diuretics]] (e.g., [[furosemide]]) and [[thiazide diuretics]] must be secreted into the tubular lumen to reach their active targets. |

---

### Applied Physiology & Clinical Significance

**1. Drug Interactions at the Secretory Pump**
Because multiple drugs utilize the same organic anion transporters (OATs) in the proximal tubule, they can compete for secretion.
*   *Historical context*: During World War II when penicillin was scarce, it was co-administered with hippuric acid or probenecid. The competitor blocked the tubular secretion of penicillin, drastically prolonging its half-life and therapeutic effect in the blood.

**2. Delivery of Diuretics**
Diuretics such as furosemide (acting on the thick ascending limb) and thiazide diuretics (acting on the early distal tubule) are highly protein-bound and poorly filtered. They must be actively secreted by the proximal tubule organic anion transporters to reach their luminal sites of action. In advanced [[Acute renal failure|renal failure]], accumulated endogenous organic anions competitively block diuretic secretion, causing diuretic resistance.

**3. Aldosterone Paradox and Potassium Homeostasis**
Conditions that stimulate Aldosterone release (like volume depletion) normally increase $K^+$ secretion. However, during volume depletion, tubular fluid flow rate decreases, which counteracts and inhibits $K^+$ secretion. This prevents dangerous [[hypokalemia]] during states of dehydration.

> **Mnemonic for Secreted Substances:**
> Remember the **"5 P's"** of Tubular Secretion:
> *   **P**rotons ($H^+$)
> *   **P**otassium ($K^+$)
> *   **P**enicillin (and other drugs)
> *   **P**AH (Para-aminohippuric acid)
> *   **P**oisons (toxins/metabolites)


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
