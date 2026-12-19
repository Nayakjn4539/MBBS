---
status: pending
tags: []
subject: Biochemistry
topic: Lipid Chemistry
up: 205
---

# Phosphatidylcholine

### Phosphatidylcholine (Lecithin)

**Phosphatidylcholine** (commonly known as **Lecithin**) is the most abundant **glycerophospholipid** found in **[[Cell Membrane|cell membranes]]** and plasma **[[lipoproteins]]**. The term "lecithin" is derived from the Greek word *lekithos*, meaning egg yolk, which is a rich dietary source. 

#### Chemistry and Structure
Lecithin is structurally derived from **phosphatidic acid** combined with the nitrogenous base **choline**.
*   **Backbone:** A **[[glycerol]]** molecule.
*   **Position 1 (sn-1):** Esterified usually by a saturated **fatty acid** (e.g., palmitic acid or stearic acid).
*   **Position 2 (sn-2):** Esterified usually by an unsaturated **fatty acid** (e.g., oleic, linoleic, or arachidonic acid).
*   **Position 3 (sn-3):** Esterified by a **phosphate group**, which is in turn linked to **choline**.
*   **Charge:** At physiologic pH, the phosphate group carries a negative charge, and the quaternary nitrogen of choline carries a positive charge, making the molecule a **[[zwitterion]]** (isoelectric pH ~ 6.7).
*   **Nature:** It is a classic **amphipathic lipid**, containing a hydrophilic (polar) head and a hydrophobic (non-polar) tail, enabling the formation of the **lipid bilayer**.

> [!warning] Diagram Alert
> structure of phosphatidylcholine molecule showing glycerol backbone, fatty acid chains at sn-1 and sn-2, and phosphocholine at sn-3

#### Biosynthesis
Phosphatidylcholine is synthesized primarily in the **liver** and **intestinal mucosal cells** through two main pathways:
1.  **Salvage Pathway (Kennedy Pathway):** **Choline** is activated by ATP to phosphocholine, which then reacts with CTP to form **CDP-choline**. CDP-choline then transfers its phosphocholine group to **1,2-diacylglycerol** to form phosphatidylcholine.
2.  **De Novo Methylation Pathway:** It can also be synthesized from **[[phosphatidylethanolamine]]** (cephalin) by three sequential methylation reactions using **[[S-adenosylmethionine]]** (SAM) as the methyl donor.

#### Biological Functions and Importance

| Function Category | Description |
| :--- | :--- |
| **Membrane Structure** | It is the primary structural component of the outer leaflet of the **[[plasma membrane]]**, maintaining membrane fluidity and permeability. |
| **Lung Surfactant** | **Dipalmitoyl phosphatidylcholine** (DPPC), where both sn-1 and sn-2 positions are occupied by palmitate, is the major active component of **[[lung surfactant]]** secreted by **Type II pneumocytes**. It lowers alveolar surface tension and prevents alveolar collapse. |
| **Lipid Transport** | It provides the hydrophilic outer shell for **lipoproteins** (like **[[chylomicrons]]**, **[[Very low density Lipoprotein\|VLDL]]**, **[[Low Density Lipoprotein\|LDL]]**, and **[[High Density Lipoprotein\|HDL]]**), allowing the transport of hydrophobic triglycerides and cholesterol in the blood. |
| **Bile Composition** | Secreted into **[[bile]]**, it acts as a powerful detergent alongside **[[bile salts]]** to solubilize **[[cholesterol]]**. Decreased lecithin in bile leads to the precipitation of cholesterol and formation of **gallstones**. |
| **Lipotropic Factor** | Lecithin acts as a **lipotropic factor** by mobilizing fat from the liver. It represents the storage form of choline, preventing the development of **[[fatty liver]]**. |
| **Second Messengers** | Cleavage of membrane phosphatidylcholine releases **[[arachidonic acid]]**, the primary precursor for the synthesis of **[[eicosanoids]]** (**[[prostaglandins]]**, **[[leukotrienes]]**). |

#### Role in Cholesterol Metabolism (Reverse Cholesterol Transport)
Lecithin is crucial for the esterification of cholesterol in the plasma, a process essential for **[[reverse cholesterol transport]]** mediated by **HDL**.
*   The enzyme **[[Lecithin-cholesterol acyltransferase]]** (LCAT) catalyzes the transfer of a polyunsaturated fatty acid from the sn-2 position of lecithin to free **cholesterol**.
*   **Products:** This reaction produces a **cholesteryl ester** (which moves to the hydrophobic core of the HDL particle) and **lysolecithin**.

#### Enzymatic Degradation by Phospholipases
Specific **[[phospholipases]]** hydrolyze the ester bonds in phosphatidylcholine to regulate cell signaling and lipid remodeling.

*   **Phospholipase A1**: Cleaves the fatty acid at the sn-1 position.
*   **Phospholipase A2**: Cleaves the fatty acid at the sn-2 position, releasing **arachidonic acid** and forming **lysolecithin**. This enzyme is present in pancreatic juice and also in snake venom.
*   **Phospholipase C**: Cleaves the bond before the phosphate group, yielding **1,2-diacylglycerol** (DAG) and phosphorylcholine.
*   **Phospholipase D**: Cleaves after the phosphate group, yielding **phosphatidic acid** and free **choline**.

*Mnemonic for Phospholipases:* 
**A1** cuts at position **1**
**A2** cuts at position **2** (releasing **A**rachidonic **A**cid)
**C** cuts **C**ompletely before the phosphate (Leaves DAG)
**D** **D**etaches the head group (Leaves phosphatidic acid)

#### Clinical Significance
1.  **[[Respiratory Distress Syndrome]] (RDS):** Premature infants often lack sufficient **Type II pneumocytes** to produce adequate **dipalmitoyl phosphatidylcholine** (DPPC). Without this surfactant, the alveoli collapse, causing severe respiratory distress.
2.  **[[Acute Respiratory Distress Syndrome|Lecithin-Sphingomyelin Ratio]] (L/S Ratio):** Clinically used to assess fetal lung maturity from amniotic fluid. A ratio greater than 2.0 indicates full lung maturity and adequate surfactant production.
3.  **Snake Venom Toxicity:** The venom of vipers and cobras contains high levels of **Phospholipase A2**. When injected, it rapidly converts lecithin into **lysolecithin**. Lysolecithin acts as a powerful biological detergent, causing massive lysis of erythrocyte membranes (**hemolysis**) and potentially fatal renal failure.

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
