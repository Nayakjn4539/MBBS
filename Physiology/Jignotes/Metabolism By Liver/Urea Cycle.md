---
status: pending
tags: []
subject: Physiology
topic: Metabolism By Liver
up: 747
---

# Urea Cycle

### Urea Cycle (Krebs-Henseleit Cycle)

**Definition and Primary Function:**
The urea cycle is a series of biochemical reactions that occur exclusively in the [[Bilirubin Metabolism|hepatocytes]] of the liver. Its primary purpose is to convert highly toxic [[ammonia]] (NH3) or ammonium ions (NH4+)â€”which are generated from [[amino acid]] deamination and protein catabolismâ€”into non-toxic urea. This allows the metabolic waste to be safely transported in the bloodstream and excreted from the body by the kidneys.

> [!warning] Diagram Alert
> flowchart showing the compartmentalized steps of the urea cycle spanning the mitochondria and cytosol of a hepatocyte

### Compartmentalization
The cycle is uniquely split across two distinct cellular compartments within the hepatocyte:
*   **[[Mitochondria]]:** The first two steps occur here. 
*   **[[Cytosol]]:** The final three steps occur here.

### Substrates, Products, and Energy Cost
*   **Primary Inputs:** 2 molecules of ammonia (or ammonium), 1 molecule of carbon dioxide (CO2) or bicarbonate (HCO3-).
*   **Primary Outputs:** 1 molecule of urea, 1 molecule of water (H2O).
*   **Energy Consumption:** The overall sequence is highly energy-dependent, consuming 3 [[Adenosine Triphosphate|ATP]] molecules.

### Steps of the Urea Cycle

| Step | Location | Reactants | Enzyme | Products |
| :--- | :--- | :--- | :--- | :--- |
| **1** | Mitochondria | Ammonia + Carbon dioxide + 2 ATP | Carbamoyl synthetase | Carbamoyl phosphate |
| **2** | Mitochondria | Carbamoyl phosphate + Ornithine | Ornithine carbamoyltransferase | Citrulline |
| **3** | Cytosol | Citrulline + Aspartate + 1 ATP | Argininosuccinate synthetase | Argininosuccinate |
| **4** | Cytosol | Argininosuccinate | Argininosuccinate lyase | [[Arginine]] + Fumarate |
| **5** | Cytosol | Arginine + Water | Arginase | Urea + Ornithine |

*Note: Ornithine is regenerated in the final step and transported back across the mitochondrial membrane into the mitochondria to initiate the cycle again.*

### Metabolic Linkages
*   **Integration with the [[Citric acid cycle]]:** The urea cycle is intricately linked to the citric acid cycle (Krebs cycle) via the byproduct fumarate. The fumarate generated in step 4 can enter the citric acid cycle to yield energy, or it can be utilized in [[gluconeogenesis]] to produce [[glucose]].

### Applied Physiology and Clinical Significance

#### Hepatic Encephalopathy and Hepatic Coma
*   Because the liver is the *only* tissue capable of completing the conversion of ammonia to urea, severe [[Chronic Liver Disease|liver disease]] (such as cirrhosis or [[acute liver failure]]) critically impairs this detoxification pathway.
*   In the presence of hepatic failure, blood urea nitrogen (BUN) levels fall, and blood ammonia levels rise to dangerous concentrations.
*   Ammonia is a small, neutral molecule that freely crosses the Blood-Brain Barrier. 
*   Accumulation of ammonia is extremely toxic to the [[central nervous system]] (CNS), leading to hepatic encephalopathy (characterized by confusion and altered mental status) and eventually progressing to a fatal hepatic coma.

#### Congenital Enzyme Deficiencies
*   **Ornithine carbamoyltransferase deficiency:** An inherited metabolic disorder that prevents the proper transfer of the carbamoyl group to ornithine. 
*   This blockage halts the cycle and leads to rapid, severe ammonia intoxication shortly after birth or in early childhood, resulting in profound neurological damage if left untreated.

### Mnemonic for Urea Cycle Intermediates
To remember the sequence of substrates and intermediates, use: 
***"Orange Colored Cats Always Ask For Awesome Umbrellas"***
*   **O**range: Ornithine
*   **C**olored: Carbamoyl phosphate
*   **C**ats: Citrulline
*   **A**lways: Aspartate
*   **A**sk: Argininosuccinate
*   **F**or: Fumarate
*   **A**wesome: Arginine
*   **U**mbrellas: Urea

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
