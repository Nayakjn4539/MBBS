---
status: pending
tags: []
subject: Pathology
topic: Environmental And Nutritional Diseases
up: 317
---

# Cadmium

### Cadmium Exposure and Toxicity

**Cadmium** is a relatively modern toxic agent and a significant environmental pollutant that primarily affects the kidneys, [[Anantomical development of lungs|lungs]], and skeletal system. 

#### Sources of Exposure
Human exposure to cadmium occurs through two main routes: **inhalation** and **ingestion**.

*   **Industrial and Occupational Sources:**
    *   Used as a plasticizer and a pigment.
    *   Manufacturing of alloys and rechargeable nickel-cadmium batteries.
    *   Electroplating of other metals (e.g., automobile parts, musical instruments).
    *   **Welding:** Cadmium oxide fumes are heavily released during the welding of steel parts previously plated with a cadmium anticorrosive.
*   **Environmental and Dietary Sources:**
    *   Contamination of soil and plants directly or via chemical fertilizers and irrigation water.
    *   Consumption of contaminated plant-derived foodstuffs and animal-derived foodstuffs.

#### Toxicokinetics and Pathogenesis
*   **Accumulation:** Cadmium accumulates in the human body and is rarely recycled or eliminated. It possesses a very long half-life of over 20 years.
*   **Cellular Injury:** The primary mechanism of cellular damage involves the increased generation of [[Reactive Oxygen Species]] (**ROS**), leading to oxidative stress and subsequent tissue injury.

#### Target Organs and Clinical Effects
Cadmium toxicity manifests primarily in the following systems:

1.  **[[Examination of the Newborn#Respiratory System|Respiratory System]]:**
    *   Exposure to airborne cadmium dust or fumes strongly predisposes individuals to chronic obstructive pulmonary disease (**COPD**) and obstructive lung disease.
2.  **Renal System:**
    *   Cadmium is highly nephrotoxic, causing significant kidney damage over time due to its accumulation and poor excretion.
3.  **Skeletal System:**
    *   Contributes to bone toxicity and broad skeletal system dysfunction.
4.  **[[Omega-3 Fatty Acid#Cardiovascular System|Cardiovascular System]]:**
    *   Associated with the development of heart disease and vascular system defects.

> [!warning] Diagram Alert
> Flowchart illustrating the environmental and occupational sources of cadmium exposure, its absorption routes (ingestion vs. inhalation), and the subsequent downstream toxic effects mediated by ROS on the kidneys, lungs, heart, and bones

#### Summary of Cadmium Toxicity

| Feature | Description |
| :--- | :--- |
| **Primary Routes of Entry** | Ingestion (food/water), Inhalation (fumes/dust) |
| **Major Occupational Risks** | Welding, battery manufacturing, electroplating |
| **Pathogenic Mechanism** | Overproduction of Reactive Oxygen Species (ROS) |
| **Half-life in Body** | > 20 years |
| **Main Target Organs** | Kidneys, Lungs (COPD), Skeletal system, [[Heart]] |

#### Mnemonic for Cadmium Toxicity
Remember the keyword **CADMIUM** to recall its clinical features and pathology:

*   **C** - Chronic obstructive pulmonary disease (**COPD**)
*   **A** - Accumulates long-term (Half-life > 20 years)
*   **D** - Damages kidneys (Nephrotoxicity)
*   **M** - Meals (Ingestion) & Metallic fumes (Inhalation)
*   **I** - Irrigation water and chemical fertilizers (Sources)
*   **U** - Unregulated Reactive Oxygen Species (ROS) production
*   **M** - Musculoskeletal and Myocardial (Heart) disease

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
