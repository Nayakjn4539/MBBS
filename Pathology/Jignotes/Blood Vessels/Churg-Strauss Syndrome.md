---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 374
---

# Churg-Strauss Syndrome

**Overview**
*   Also known as **allergic granulomatosis and angiitis**.
*   A rare **small vessel vasculitis** that is characterized by multisystem disease. 
*   It is classified under the umbrella of **[[Vasculitis|ANCA-associated vasculitis]]** and is a specific type of **granulomatous vasculitis**.

**Vessels Affected**
*   **Small-sized arteries**
*   **Medium-sized arteries**
*   **Capillaries**
*   **Veins**

**Clinical Associations**
*   The syndrome has a strong and characteristic association with:
    *   **[[Allergic rhinitis]]**
    *   **[[Bronchial asthma]]**
    *   **Lung infiltrates**
    *   **[[Pulmonary Eosinophilia|Eosinophilia]]** (elevation of **[[Neutrophil Structure and Function|eosinophils]]** in the peripheral blood)

**Serologic Markers**
*   The condition is associated with the presence of **p-ANCA** (**perinuclear anti-neutrophil cytoplasmic antibodies**), which are typically **anti-MPO** (**anti-myeloperoxidase antibodies**).

**Histopathology and Morphology**
*   **Necrotizing vasculitis**: Inflammation leading to the destruction of the vessel wall.
*   **Granulomas**: Presence of granulomatous inflammation in and around the affected blood vessels.
*   **Eosinophilic necrosis**: The inflammatory infiltrate characteristically requires the presence of **eosinophils** to make the diagnosis.
*   Other cells present in the inflammatory infiltrate include **[[lymphocytes]]**, **[[macrophages]]**, and **[[Leukocyte Classification#Neutrophils|neutrophils]]**.

**Organ Involvement**
*   **Commonly affected organs:**
    *   **Lungs**
    *   **[[Heart]]**
    *   **[[Spleen]]**
    *   **Peripheral nerves**
    *   **Skin**
*   **Less commonly affected:**
    *   **Kidneys** (**Renal disease** is less frequent in Churg-Strauss syndrome compared to other small vessel vasculitides).

> [!warning] Diagram Alert
> Flowchart detailing the clinical progression of Churg-Strauss Syndrome from allergic rhinitis and asthma to eosinophilic tissue infiltration and systemic necrotizing granulomatous vasculitis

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
