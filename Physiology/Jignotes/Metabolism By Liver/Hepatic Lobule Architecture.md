---
status: pending
tags: []
subject: Physiology
topic: Metabolism By Liver
up: 740
---

# Hepatic Lobule Architecture

# Architecture of the Hepatic Lobule

The hepatic lobule serves as the fundamental structural and functional unit of the liver. The human liver is composed of approximately 50,000 to 100,000 of these individual lobules. Structurally, they are cylindrical, hexagon-like arrangements measuring 0.8 to 2 millimeters in diameter, meticulously organized to optimize the filtration of blood and the execution of extensive metabolic processes.

### Structural Organization and Blood Flow

The lobule is architecturally designed around a central axis that governs the direction of both blood and bile flow. 

*   **Central Vein**: Located at the absolute core of the lobule, the central vein receives filtered blood and eventually empties into the hepatic veins and subsequently the inferior vena cava.
*   **Hepatic Plates**: Radiating outward from the central vein like the spokes of a wheel are anastomosing cords known as hepatic plates. These plates are typically two cells thick and are composed of parenchymal liver cells.
*   **Portal Triad**: Located at the peripheral corners of the hexagonal lobule, the portal triad is a critical vascular bundle comprising three main structures:
    1.  A branch of the portal vein (delivering nutrient-rich blood from the digestive tract).
    2.  A branch of the hepatic artery (delivering oxygen-rich blood).
    3.  A branch of the bile duct (collecting bile for excretion).

> **Mnemonic:** To remember flow directions within the lobule, use **BIBO**: **B**lood flows **IN** (from the portal triad to the central vein), **B**ile flows **OUT** (from the hepatocytes to the portal triad).

> [!warning] Diagram Alert
> diagrammatic representation of a hepatic lobule showing the central vein radiating hepatic plates sinusoids and the portal triads at the periphery

### Microscopic Spaces and Channels

To facilitate intense metabolic exchange, the lobule contains specialized channels and fluid-filled spaces:

*   **Hepatic Sinusoids**: These are highly permeable capillary networks that run between the hepatic plates. Blood from both the portal vein and hepatic artery percolates through these sinusoids to reach the central vein. 
*   **Sinusoidal Endothelium**: The endothelial cells lining the sinusoids are highly specialized, featuring large fenestrations (openings up to 600 to 3000 nm in diameter) and lacking a continuous basement membrane. This porous architecture easily permits the passage of large molecules, including [[albumin]] and other plasma proteins.
*   **Space of Disse (Perisinusoidal Space)**: This is a thin layer of loose connective tissue that physically separates the sinusoidal endothelial cells from the basolateral membranes of the surrounding [[Bilirubin Metabolism|hepatocytes]]. It serves as a major exchange route where liver cells extract substances from the blood and discharge metabolic products back into the circulation.
*   **Bile Canaliculi**: Minute, specialized channels formed by the apical membranes of adjacent hepatocytes within a plate. They collect newly synthesized bile and transport it outward to the interlobular bile ducts.

### Cellular Composition of the Lobule

The functional capacity of the lobule relies on the synergistic interactions of several distinct cell types.

| Cell Type | Location | Primary Function |
| :--- | :--- | :--- |
| **Hepatocytes** | Hepatic plates | The primary parenchymal cells responsible for the vast majority of metabolic, detoxification, and synthetic (e.g., bile, plasma proteins) functions. |
| **[[Kupffer Cells]]** | Lumen of hepatic sinusoids | Specialized resident tissue macrophages that phagocytize blood-borne bacteria, old red blood cells, and cellular debris. |
| **Hepatic Stellate Cells** | Space of Disse | Also known as Ito cells; in health, they store retinoids ([[vitamin A]]) and provide key growth factors. During chronic liver injury, they activate to secrete excessive collagen, driving hepatic fibrosis and cirrhosis. |
| **Cholangiocytes** | Bile duct lining | Epithelial cells that line the bile ducts and modify bile composition. |

### Functional Zonation: The Hepatic Acinus

While the classic lobule describes anatomical structure, the **hepatic acinus** represents the functional vascular unit of the liver. It is conceptualized as a diamond or berry-shaped mass of tissue situated between two central veins, with the terminal branches of the portal triad serving as its central vascular stalk. 

Blood flows from the center of this functional unit outward to the terminal branches of the hepatic veins, creating a strict oxygen and nutrient gradient that divides the acinus into three distinct metabolic zones:

| Acinar Zone | Alternative Name | Oxygenation Status | Clinical Vulnerability |
| :--- | :--- | :--- | :--- |
| **Zone 1** | Periportal | Most highly oxygenated and nutrient-rich. | Highly active in detoxification; most sensitive to **oxidative injury**. |
| **Zone 2** | Midzonal | Moderately oxygenated. | Intermediate vulnerability. |
| **Zone 3** | Pericentral / Centrilobular | Least oxygenated (oxygen-poor). | Most susceptible to **anoxic injury** or [[Acute Limb ischemia\|ischemia]]. |

> [!warning] Diagram Alert
> concept of the hepatic acinus highlighting zones 1 2 and 3 based on oxygen gradient from the portal triad to the central vein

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
