---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 938
---

# Erythema Induratum

*Please note that the specific details regarding Erythema Induratum are not from the provided sources and you may want to independently verify that information. General concepts of granulomatous inflammation and tuberculosis are supported by the sources.*

### Definition
Erythema induratum (also classically known as Bazin disease) is a chronic, relapsing, nodular skin eruption that predominantly affects the lower extremities of young to middle-aged women. Pathologically, it is characterized by a lobular panniculitis (inflammation of the subcutaneous fat lobules) associated with prominent [[vasculitis]].

### Aetiopathogenesis
*   **Hypersensitivity Reaction:** It is widely considered to be a tuberculid—a robust [[type IV hypersensitivity reaction]] (cell-mediated delayed hypersensitivity) to the [[Mycobacterium tuberculosis]] antigen, rather than a primary direct active infection of the skin.
*   **Molecular Evidence:** While routine acid-fast stains (like [[National Tuberculosis Elimination Program\|Ziehl-Neelsen stain]]) and cultures are typically negative for the bacilli, advanced [[Recombinant DNA technology and polymerase chain reaction|polymerase chain reaction]] (PCR) techniques can frequently detect mycobacterial DNA within the lesions.
*   **Terminology:** When identical clinical and histological lesions occur without any association to a tuberculosis infection, the condition is usually termed [[nodular vasculitis]].

### Clinical Features
*   **Lesion Morphology:** Presents as recurrent, tender, erythematous to violaceous subcutaneous nodules and plaques.
*   **Location:** Classically involves the posterior aspect of the lower legs (calves). 
*   **Progression:** Unlike other common forms of panniculitis, the nodules of Erythema induratum frequently undergo central necrosis, ulcerate, and discharge a serosanguinous fluid. 
*   **Healing:** Lesions heal slowly, leaving behind characteristic atrophic, hyperpigmented scars.
*   **Aggravating Factors:** Symptoms are often exacerbated by cold weather and venous stasis.

> [!warning] Diagram Alert
> Microscopic features of Erythema Induratum showing lobular panniculitis, necrotizing vasculitis, and granuloma formation in the subcutaneous fat layer

### Histopathology (Morphology)
The diagnosis is confirmed via a deep wedge biopsy (punch biopsies are usually inadequate to visualize the deep subcutaneous fat).
*   **Type of Panniculitis:** Chiefly a lobular panniculitis, meaning the inflammatory infiltrate primarily targets the fat lobules rather than the septa.
*   **Inflammatory Infiltrate:** Early lesions show an influx of neutrophils. This quickly transitions to a chronic phase dominated by lymphocytes, plasma cells, and macrophages.
*   **Granuloma Formation:** The formation of epithelioid cell granulomas is a hallmark. These granulomas often contain multinucleated giant cells (such as Langhans giant cells) and may exhibit central caseous necrosis.
*   **Vascular Changes:** A prominent necrotizing vasculitis is present, affecting small- to medium-sized arteries and venules within the subcutaneous adipose tissue. Vessel walls show fibrinoid necrosis and luminal thrombosis.
*   **Tissue Destruction:** Extensive fat necrosis and coagulative necrosis occur secondary to the vascular occlusion and intense inflammation.

### Differential Diagnosis

| Feature | Erythema Induratum | [[Erythema Nodosum]] |
| :--- | :--- | :--- |
| **Site of Predilection** | Posterior lower legs (calves) | Anterior lower legs (shins) |
| **Ulceration** | Common | Extremely rare / Absent |
| **Scarring** | Leaves atrophic scars | Heals without scarring |
| **Pathologic Pattern** | Lobular panniculitis | Septal panniculitis |
| **Vasculitis** | Present (prominent) | Absent |
| **Association** | Strong association with [[Tuberculosis]] | Infections (e.g., Streptococcal), Drugs, Sarcoidosis, IBD |

### Mnemonic
To easily remember the key features of Erythema Induratum, use the mnemonic **Bazin's LUV**:
*   **L** - **L**obular panniculitis
*   **U** - **U**lcerating lesions
*   **V** - **V**asculitis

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
