---
status: pending
tags: []
subject: Physiology
topic: Lipid Metabolism And Transport
up: 726
---

# Phospholipids

Phospholipids are a vital class of lipids that play indispensable structural, transport, and signaling roles within the human body. Chemically, they are composed of one or more fatty acid molecules, a phosphoric acid radical, and typically a nitrogenous base. This unique structure makes them amphipathic (both water-soluble and lipid-soluble), allowing them to form the foundation of biological membranes and facilitate the transport of hydrophobic molecules in aqueous environments like blood.

> [!warning] Diagram Alert
> chemical structure and components of major phospholipids including lecithin, cephalin, and sphingomyelin

#### Major Types of Phospholipids
The body utilizes several specific types of phospholipids, each tailored for distinct physiological functions:

| Phospholipid Type | Primary Location(s) | Key Physiological Function |
| :--- | :--- | :--- |
| **Lecithin** (e.g., [[Phosphatidylcholine]], DPPC) | Cell membranes, Pulmonary [[Pulmonary Surfactant\|surfactant]] | Maintains membrane fluidity; prevents alveolar collapse in the lungs. |
| **[[Sphingomyelin]]** | [[Examination of the Newborn#Nervous System\|Nervous system]], Minor part of surfactant | Acts as an electrical insulator in the myelin sheath around nerve fibers. |
| **Cephalins** | Blood plasma, Tissues | Major component of thromboplastin, essential for the clotting process. |
| **[[Phosphatidylinositol]]** | Inner leaflet of [[cell membrane]] | Integral part of the second messenger system (cleaved into IP3 and DAG). |
| **[[Phosphatidylserine]]** | Inner leaflet of cell membrane | Triggers [[macrophages]] to initiate [[apoptosis]] if expressed on the outer cell surface. |

#### Specific Physiological Functions

To easily remember the diverse and critical functions of phospholipids, use the following mnemonic: 
*Mnemonic:* **MILCS** (Membranes, Insulation, Lipoproteins, Clotting, Surfactant)

*   **M - Membranes:** They are the primary structural elements of the lipid bilayer in cells and organelles throughout the body. Repair of a damaged cell membrane is achieved by rapidly resealing the lipid bilayer.
*   **I - Insulation:** Large quantities of **sphingomyelin** are present in the nervous system. It acts as a highly effective electrical insulator within the **myelin sheath**, enabling rapid saltatory conduction of nerve impulses.
*   **L - [[Lipoproteins]]:** Phospholipids are an essential constituent of blood lipoproteins (like [[Very low density Lipoprotein|VLDL]], [[Low Density Lipoprotein|LDL]], and [[High Density Lipoprotein|HDL]]). Without them, serious abnormalities in the transport of **[[cholesterol]]** and other hydrophobic lipids would occur.
*   **C - Clotting:** Blood coagulation relies on **thromboplastin**, a substance composed mainly of **cephalins**, to initiate the clotting cascade.
*   **S - Surfactant:** **Dipalmitoylphosphatidylcholine** (DPPC), a type of **lecithin**, is the major lipid in pulmonary **surfactant**. It dramatically reduces alveolar surface tension, preventing alveolar collapse during expiration.

*Additional Functions:*
*   **Phosphate Donors:** Phospholipids act as donors of **phosphate radicals** when these radicals are required for various intracellular chemical reactions.
*   **Bile Composition:** Phosphatidylcholine is secreted into **[[bile]]** (maintaining a normal ratio of [[bile acids]]:phosphatidylcholine:cholesterol of ~10:3:1) where it helps form mixed micelles to solubilize dietary lipids and excrete cholesterol.

#### Clinical Applications & Pathophysiology

*   **Hyaline Membrane Disease (Neonatal Respiratory Distress Syndrome):** 
    Premature infants often lack sufficient production of **lecithin**, leading to a critical deficiency in pulmonary **surfactant**. This results in widespread alveolar collapse and severe respiratory distress. 
    *   *Diagnostic Marker:* The **Lecithin-Sphingomyelin ratio** (L/S ratio) in amniotic fluid is measured to assess fetal lung maturity. An L/S ratio > 2 indicates adequate lung maturity.
*   **Apoptosis Signaling:** 
    Under normal conditions, **phosphatidylserine** is restricted to the inner surface of the cell membrane. If a cell is damaged or aging, it flips this phospholipid to the outer surface, serving as an "eat-me" signal that triggers local immune cells to execute apoptosis (programmed cell death) without inciting inflammation. 
*   **Gallstone Formation:**
    A disruption in the ratio of phospholipids, bile acids, and cholesterol inside the gallbladder can lead to the precipitation of cholesterol, precipitating the formation of **cholesterol gallstones**.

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
