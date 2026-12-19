---
status: pending
tags: []
subject: Physiology
topic: Renal Tubular Reabsorption And Secretion
up: 341
---

# Intercalated Cells

### Intercalated Cells of the [[Collecting Duct]]

Intercalated Cells (I cells) are specialized epithelial cells located primarily in the late distal tubule and the cortical collecting duct of the [[nephron]]. While they represent a smaller population of cells in these segments compared to the more abundant [[principal cells]], they are absolutely essential for the regulation of acid-base balance and potassium homeostasis.

#### Morphological Features
Unlike principal cells, Intercalated Cells possess distinct ultrastructural characteristics designed for active transport:
*   **Apical Surface:** They lack cilia but have numerous, prominent, long [[microvilli]].
*   **Cytoplasm:** They contain abundant cytoplasmic vesicles (which store transport proteins that can be rapidly inserted into the membrane) and a high density of [[mitochondria]] to supply the [[adenosine triphosphate]] (ATP) required for active ion pumping.

> [!warning] Diagram Alert
> Histological and ultrastructural comparison between a principal cell and an intercalated cell in the collecting duct

---

### Classification and Functions

Depending on the body's systemic acid-base status, the kidneys utilize two distinct subtypes of intercalated cells to either excrete acid or excrete base. 

#### 1. Type A Intercalated Cells ($\alpha$-intercalated cells)
These cells are the **acid-secreting** cells of the nephron and are highly active during states of [[acidosis]] (e.g., [[metabolic acidosis]] or [[respiratory acidosis]]). 

*   **Primary Function:** Secretion of [[Chemical acid-base buffer systems|hydrogen ions]] ($H^+$) into the tubular fluid and reabsorption of bicarbonate ions ($HCO_3^-$) and potassium ions ($K^+$) into the blood.
*   **Mechanism of Action:**
    *   **Intracellular Reaction:** Inside the cell, carbonic anhydrase (CA-II) catalyzes the hydration of $CO_2$ to form carbonic acid ($H_2CO_3$), which immediately dissociates into $H^+$ and $HCO_3^-$.
    *   **Apical (Luminal) Membrane:** The generated $H^+$ is actively pumped into the tubular lumen against a massive concentration gradient (up to 1000:1) by two primary active transporters:
        1.  **H+-ATPase** (vacuolar proton pump)
        2.  **H+,K+-ATPase** (exchanges luminal $K^+$ for intracellular $H^+$)
    *   **Basolateral (Blood-facing) Membrane:** The $HCO_3^-$ generated in the cell is reabsorbed into the [[peritubular capillaries]] via a **Cl--HCO3- exchanger** (also known as AE1). This process generates "new" bicarbonate for the blood to buffer systemic acid.
*   **Role in Potassium Balance:** During severe [[hypokalemia]] (potassium depletion), the apical H+,K+-ATPase is upregulated, allowing the cell to actively reabsorb much-needed $K^+$ from the urine at the expense of secreting more $H^+$.

#### 2. Type B Intercalated Cells ($\beta$-intercalated cells)
These cells are the **base-secreting** cells and are active during states of [[alkalosis]] (e.g., [[metabolic alkalosis]]). They function almost as the exact mirror image of Type A cells.

*   **Primary Function:** Secretion of bicarbonate ions ($HCO_3^-$) into the tubular fluid and reabsorption of hydrogen ions ($H^+$) and chloride ions ($Cl^-$) into the blood.
*   **Mechanism of Action:**
    *   **Apical (Luminal) Membrane:** Contains a specific **Cl--HCO3- exchanger** called **[[pendrin]]**. It secretes $HCO_3^-$ into the tubular lumen in exchange for luminal $Cl^-$.
    *   **Basolateral (Blood-facing) Membrane:** Contains the **H+-ATPase** pump, which actively extrudes $H^+$ into the interstitial fluid and blood to lower the systemic pH back toward normal.

> [!warning] Diagram Alert
> Cellular transport mechanisms comparing Type A intercalated cells (acid-secreting) and Type B intercalated cells (base-secreting) showing apical and basolateral ion channels

---

### Summary Comparison Table

| Feature | Type A Intercalated Cells | Type B Intercalated Cells |
| :--- | :--- | :--- |
| **Systemic Trigger** | Acidosis ($pH < 7.35$) | Alkalosis ($pH > 7.45$) |
| **Net Effect** | Excretes Acid ($H^+$), Reabsorbs Base ($HCO_3^-$) | Excretes Base ($HCO_3^-$), Reabsorbs Acid ($H^+$) |
| **Apical Transporters** | H+-ATPase, H+,K+-ATPase | Pendrin (Cl--HCO3- exchanger) |
| **Basolateral Transporters**| Cl--HCO3- exchanger (AE1) | H+-ATPase |
| **Potassium Handling** | Reabsorbs $K^+$ (via H+,K+-ATPase) | Minimal role in K+ handling |

---
### Mnemonic for Memorization
*   **Type A** cells deal with **A**cidosis (secrete **A**cid).
*   **Type B** cells deal with **B**ase (secrete **B**icarbonate).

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
