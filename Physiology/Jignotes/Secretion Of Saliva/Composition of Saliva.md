---
status: pending
tags: []
subject: Physiology
topic: Secretion Of Saliva
up: 619
---

# Composition of Saliva

### General Properties of Saliva

Saliva is a complex fluid produced by the major salivary glands (parotid gland, submandibular gland, sublingual gland) and numerous minor salivary glands located throughout the [[oral cavity]]. 

| Parameter | Normal Value/Characteristic |
| :--- | :--- |
| **Daily Volume** | 1.0 to 1.5 Liters (1000 - 1500 mL) |
| **pH** | 6.0 to 7.0 (Slightly acidic to neutral; optimal for ptyalin activity) |
| **Tonicity** | Always **hypotonic** to plasma (though tonicity increases with higher flow rates) |
| **Water Content** | 99.5% |
| **Solids Content** | 0.5% (Organic and Inorganic constituents) |

---

### Constituents of Salivary Solids (0.5%)

The solid portion of saliva is divided into organic and inorganic components, each serving specialized roles in digestion, lubrication, and oral immunity.

#### 1. Organic Constituents
Organic solids primarily consist of [[Enzyme|enzymes]], [[glycoproteins]], and immunologic markers.

*   **Enzymes:**
    *   **Ptyalin (Salivary $\alpha$-amylase):** Secreted mainly by the parotid gland; initiates carbohydrate digestion by cleaving $\alpha$-1,4-glycosidic linkages in [[starch]].
    *   **Lingual lipase:** Secreted by the von Ebner glands on the tongue; initiates lipid digestion.
    *   **Lysozyme:** Attacks bacterial cell walls, playing a crucial role in antibacterial defense.
    *   **Lactoperoxidase:** Acts in conjunction with thiocyanate ions as a potent bacteriostatic agent.
    *   **Other enzymes:** Carbonic anhydrase, RNAase, and DNAase.
*   **Other Organic Molecules:**
    *   **Mucin:** Highly glycosylated [[Protein|protein]] that hydrates to form mucus, providing thick lubrication for swallowing and protecting the gastric mucosa.
    *   **Secretory Immunoglobulin A (IgA):** Provides localized [[B Cells#Mucosal Immunity|mucosal immunity]] against oral pathogens.
    *   **Kallikrein:** An enzyme that cleaves kininogen to form [[bradykinin]], a potent vasodilator that increases salivary blood flow during active secretion.
    *   **Proline-rich proteins:** Protect dental enamel and bind to toxic tannins from food.
    *   **Blood group substances** and **Nerve growth factor**.

> **Mnemonic for major organic constituents:**
> **PALMS**
> **P**tyalin
> **A**ntibodies ([[IgA]])
> **L**ysozyme / Lingual Lipase
> **M**ucin
> **S**pecialized proteins (Kallikrein, Lactoperoxidase)

#### 2. Inorganic Constituents (Electrolytes)
The electrolyte composition of saliva is markedly different from that of [[extracellular fluid]] or plasma. 

*   **Cations (+):**
    *   **[[Potassium]] ($K^+$):** Concentration is very high (~30 mEq/L), which is about **seven times greater** than in plasma.
    *   **[[Sodium]] ($Na^+$):** Concentration is significantly lower than in plasma.
    *   **[[Calcium]] ($Ca^{2+}$) and [[Magnesium]] ($Mg^{2+}$):** Present in small amounts; $Ca^{2+}$ is vital for preventing the dissolution of dental enamel.
*   **Anions (-):**
    *   **[[Bicarbonate Buffer|Bicarbonate]] ($HCO_3^-$):** Concentration is high (50 to 70 mEq/L), about **two to three times greater** than in plasma. It acts as a crucial buffer to neutralize gastric acid reflux and acidic bacterial byproducts.
    *   **Chloride ($Cl^-$):** Concentration is lower than in plasma, but it is required for the optimal activation of ptyalin.
    *   **Other anions:** [[Phosphate]] ($PO_4^{3-}$), Sulfate ($SO_4^{2-}$), Bromide, [[Fluoride]] (important for dental caries prevention), and Thiocyanate.

---

### Effect of Flow Rate on Salivary Composition

The composition of saliva, particularly its electrolyte profile, changes dramatically depending on the salivary flow rate due to the two-stage model of [[salivary secretion]].

> [!warning] Diagram Alert
> flowchart showing the primary isotonic acinar secretion being modified into hypotonic secondary ductal secretion

1.  **Resting State (Low Flow Rate):**
    *   Primary secretion produced by the acinar cells is isotonic and closely resembles plasma electrolyte levels.
    *   As the fluid moves slowly through the intercalated ducts and striated ducts, there is ample time for ionic modification. 
    *   The ductal epithelial cells actively absorb $Na^+$ and $Cl^-$ from the lumen while actively secreting $K^+$ and $HCO_3^-$ into the lumen. 
    *   Because the ducts are relatively impermeable to water, the massive reabsorption of $Na^+$ and $Cl^-$ without water follow-up makes the resting saliva highly **hypotonic**.
2.  **Stimulated State (High Flow Rate):**
    *   During maximal salivation (e.g., cephalic or oral phase of a meal), the flow of the primary secretion through the ducts is too rapid for complete ionic modification.
    *   Consequently, the final saliva more closely resembles the primary secretion: $Na^+$ and $Cl^-$ concentrations rise (reaching about 1/2 to 2/3 of plasma levels), while the $K^+$ concentration falls (dropping to about 4 times that of plasma).
    *   Despite these changes, the final secretion remains **hypotonic** to plasma at all flow rates. Interestingly, $HCO_3^-$ secretion is actively stimulated during high flow, so its concentration remains consistently high.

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
