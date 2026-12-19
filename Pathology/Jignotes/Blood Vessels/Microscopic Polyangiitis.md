---
status: pending
tags: []
subject: Pathology
topic: Blood Vessels
up: 372
---

# Microscopic Polyangiitis

### Microscopic Polyangiitis (MPA)

**Microscopic polyangiitis** is a type of systemic **necrotizing vasculitis** that typically affects small-sized blood vessels, including **capillaries**, **venules**, and **arterioles**. It is also known in medical literature as **hypersensitivity vasculitis** or **[[leukocytoclastic vasculitis]]**. Unlike other forms of systemic vasculitis, it is fundamentally characterized by the absence of **granulomas** and the presence of minimal immune deposits.

### Etiology and Pathogenesis
*   **Immune-Mediated Mechanism:** The disease is driven by a strong immunologic response, specifically associated with circulating **antineutrophil cytoplasmic antibodies** (ANCAs).
*   **Target Antigen:** The specific antibodies involved are **antimyeloperoxidase antibodies**, traditionally referred to as **p-ANCA** (perinuclear ANCA). These autoantibodies are directed against the **myeloperoxidase** (MPO) enzyme found within the granules of circulating **[[Leukocyte Classification#Neutrophils|neutrophils]]**.
*   **Disease Activity:** The serum levels of **p-ANCA** strongly correlate with clinical disease activity and severity.
*   **Triggers:** The aberrant production of these antibodies is thought to be induced by certain therapeutic agents or drugs in susceptible individuals.

### Clinical Features
The clinical presentation of **microscopic polyangiitis** shares similarities with **[[Wegener granulomatosis]]**, but strictly lacks nasopharyngeal involvement (such as sinusitis or saddle-nose deformity). It commonly affects multiple organ systems simultaneously:
*   **Lungs**: Patients frequently develop **pulmonary capillaritis**, which can manifest clinically as life-threatening **[[Common Respiratory symptoms#Hemoptysis|hemoptysis]]**.
*   **Kidneys**: Renal involvement is universally characterized by **necrotizing glomerulonephritis**, often presenting clinically as rapidly progressive glomerulonephritis (**RPGN**).
*   **Other Sites:** The **skin**, **mucous membranes**, **brain**, **[[heart]]**, **[[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]]** (GIT), and **skeletal muscles** are also frequently affected by the vasculitic process.

### Pathology and Morphology

> [!warning] Diagram Alert
> microscopic illustration showing leukocytoclastic vasculitis with fragmented neutrophils and fibrinoid necrosis in a small vessel wall

*   **Vessel Types:** Specifically involves small-caliber blood vessels (**capillaries**, **arterioles**, **venules**).
*   **Histological Stage:** A defining and distinguishing feature of **microscopic polyangiitis** is that all active vascular lesions tend to be in the *same histopathological stage* of inflammation. This is a sharp contrast to **[[polyarteritis nodosa]]** (PAN), where lesions of varying stages coexist.
*   **Leukocytoclasis:** Microscopic examination reveals the fragmentation of **neutrophils** (leaving behind scattered nuclear debris) in and around the blood vessel walls, a hallmark process termed **leukocytoclasia**.
*   **Necrosis:** Focal **fibrinoid necrosis** is present within the affected vessel walls.
*   **Absence of Granulomas:** Unlike **Wegener granulomatosis** or **[[Churg-Strauss syndrome]]**, there is no evidence of **[[granulomatous inflammation]]**.
*   **Immune Deposits:** Immunofluorescence testing typically demonstrates a "pauci-immune" pattern, meaning there is minimal or absent immune complex deposition within the vessel walls.

### Differential Diagnosis

It is crucial for pathologists to distinguish **microscopic polyangiitis** from other similar systemic vasculitides, particularly **polyarteritis nodosa** and **Wegener granulomatosis** (granulomatosis with polyangiitis).

| Feature | **Microscopic Polyangiitis** | **Polyarteritis Nodosa** (PAN) | **Wegener Granulomatosis** |
| :--- | :--- | :--- | :--- |
| **Vessel Size Affected** | Small vessels (**capillaries**, **venules**) | Small to medium muscular arteries | Small to medium vessels |
| **Granulomas** | Absent | Absent | Present |
| **Antibody Marker** | **p-ANCA** (**MPO-ANCA**) | Not typically ANCA-associated | **c-ANCA** (PR3-ANCA) |
| **Lung Involvement** | Common (**pulmonary capillaritis**) | Spared (Never involves pulmonary circulation) | Common (Nodules, cavities) |
| **Lesion Staging** | All lesions in the *same* stage | Lesions of *varying* stages coexist | Lesions of varying stages |
| **Nasopharyngeal Disease**| Absent | Absent | Present (Saddle nose, sinusitis) |

### Treatment and Prognosis
*   **Management:** The standard therapeutic approach relies on heavy immunosuppression utilizing **[[Topical and Systemic Corticosteroids|corticosteroids]]** and **[[cyclophosphamide]]**.
*   **Prognosis:** While the disease typically responds well to initial immunosuppressive therapy, clinical relapses are highly common.

### Mnemonic for Microscopic Polyangiitis
Remember the acronym **"MPA"**:
*   **M** - **Myeloperoxidase** antibodies (**p-ANCA** / **MPO-ANCA**) are the primary drivers.
*   **P** - **Pulmonary capillaritis** & **Pauci-immune** (minimal immune deposits).
*   **A** - **All lesions** are in the *same* histopathological stage (which differentiates it from PAN).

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
