---
status: pending
tags: []
subject: Pathology
topic: Yeast Infections
up: 298
---

### Pneumocystis Infections

**Introduction and Pathogenesis**
*   **Causative Agent:** The infection is caused by [[HIV  AIDS|Pneumocystis jirovecii]] (formerly known as Pneumocystis carinii), which is a yeast-like fungus. 
*   **Clinical Significance:** It is a major opportunistic infection that primarily targets the lungs, leading to a rapidly progressive, bilateral pneumonia.
*   **Affected Population:** It is highly significant in immunosuppressed hosts, most notably in patients with [[acquired immunodeficiency syndrome]] ([[AIDS]]), despite overall improvements seen with modern antiretroviral therapies. 

**Morphology and Developmental Forms**
Although it is a fungus, it was originally classified as a protozoal parasite, and the terminology for its developmental stages reflects this historical classification. The organism exists in three primary morphological forms:
1.  **Trophozoites:** Measure 1 to 4 µm in size. These trophic forms are *not* visible with standard fungal cell wall stains like the silver methenamine stain.
2.  **Sporocytes (Ascus forms):** Measure 5 to 6 µm in size and are visible with cell wall stains.
3.  **Cysts:** Measure 5 to 8 µm in size. They typically exhibit a characteristic cup-shaped appearance or appear as oval structures with a central dot. The cysts are strongly visualized with cell wall stains.

*   **Clustering:** In clinical specimens like bronchoalveolar lavage fluid, clusters of these organisms can form aggregates up to 200 µm in diameter.

**Histopathology of the Lung**
When examining infected lung tissue, key microscopic features include:
*   **Alveolar interstitial thickening:** The walls of the alveoli are thickened due to interstitial inflammation.
*   **Eosinophilic honeycombed exudate:** The alveolar spaces are typically filled with a characteristic, frothy, pink (eosinophilic) and honeycombed exudate containing the organisms. 

> [!warning] Diagram Alert
> Microscopic image of lung tissue showing alveoli filled with a frothy, eosinophilic honeycombed exudate (H&E stain), alongside a Gomori methenamine silver (GMS) stain demonstrating the cup-shaped, black-stained cysts of Pneumocystis jirovecii

**Laboratory Diagnosis**
The diagnosis relies heavily on the morphological identification of the organism in respiratory specimens, such as sputum or bronchoalveolar lavage fluid.
*   **Staining Techniques:**
    *   **Silver methenamine stain (e.g., GMS):** This is the classic stain used to identify the fungal cell walls. It stains the cysts and sporocytes black against a lighter background.
    *   **Wright-Giemsa stain:** Useful for visualizing the internal structures, such as the nucleus and mitochondria of the organism, including the trophozoites.
    *   **Fluorescein-conjugated antibody stains:** Direct immunofluorescence using specific antibodies is now commonly used for rapid and definitive morphological diagnosis.
*   **Other Diagnostic Modalities:**
    *   **[[Molecular Diagnostics|Polymerase chain reaction]] (PCR):** Highly sensitive and specific molecular tests are available and are increasingly used for diagnosis.
    *   **Beta-D-glucan Assay:** Serum levels of Beta-D-glucan are typically elevated during an infection. However, while sensitive, this test is not specific to *Pneumocystis* spp. and can be elevated in other fungal infections.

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
