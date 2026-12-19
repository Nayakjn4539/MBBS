---
status: pending
tags: []
subject: Pathology
topic: Skin
up: 939
---

# Verrucae - Warts

### Definition and Aetiology
Verrucae, commonly referred to as warts, are frequent, benign, self-limiting viral lesions of the skin and mucous membranes. 
*   **Causative Agent:** They are caused by the [[human papilloma virus]] (HPV), which is a double-stranded DNA oncogenic virus belonging to the papovavirus group. 
*   **Target Cells:** The virus predominantly targets and infects [[keratinocytes]].
*   **Diversity:** More than 100 distinct HPV types have been identified, and different types are associated with specific morphologic lesions and varying oncogenic potentials.

### Transmission and Clinical Course
*   **Transmission:** Infection is typically acquired through direct physical contact or via autoinoculation.
*   **Prognosis:** Most lesions are self-limiting and undergo spontaneous regression within a period of 6 months to 2 years. However, some variants can persist, spread to other sites, or rarely undergo malignant transformation.

---

### Clinical Classification of Verrucae

Based on clinical appearance, anatomical location, and associated HPV types, verrucae are classified into several distinct variants.

| Clinical Variant | Associated HPV types | Clinical Presentation and Location | Complications / Notes |
| :--- | :--- | :--- | :--- |
| **[[Human Papilloma Virus\|Verruca vulgaris]]** (Common wart) | 1, 2, 4, 7 | Most common type. Presents as circumscribed, firm, elevated, flesh-coloured papules (<1 cm) with a rough, pebble-like surface. Commonly found on the dorsal surfaces of hands and periungual areas. | Usually benign and self-resolving. |
| **Verruca plana** (Flat wart) | 3, 10 | Flat or slightly elevated, smooth tan macules. Usually located on the face and the dorsum of hands. | Usually benign and self-resolving. |
| **Verruca plantaris** and **Verruca palmaris** | 1, 2 | Occur on the soles (plantaris) and palms (palmaris). Present as rough, scaly lesions (1–2 cm) covered by a thick callus. | Can be painful. May clinically resemble calluses or [[verrucous carcinoma]]. |
| **Epidermodysplasia verruciformis** | 5, 8 | Resembles verruca plana but has a familial occurrence with an autosomal recessive inheritance pattern. | High risk of malignant transformation into Bowen’s disease or [[squamous cell carcinoma]]. |
| **[[Condyloma acuminatum]]** (Anogenital wart) | 6, 11 (Low-risk) | Soft, papillary, cauliflower-like masses located on the penis, vulva, vagina, urethra, and perianal region. | May grow into a massive lesion known as a giant condyloma acuminatum (Buschke-Löwenstein tumour), which can transform into verrucous carcinoma. |

---

### Histopathology of Verrucae

The microscopic examination of a classic common viral wart (verruca vulgaris) reveals characteristic structural and cellular alterations. 

**Architectural Changes:**
*   **Papillomatosis:** Exophytic, finger-like papillary folding of the [[epidermis]] with fibrovascular cores.
*   **Acanthosis:** Marked hyperplasia and thickening of the stratum malpighii.
*   **Hyperkeratosis and Parakeratosis:** Prominent thickening of the stratum corneum, featuring vertical tiers of parakeratosis (retained nuclei in the cornified layer) often situated between adjacent papillae.
*   **Elongated rete ridges:** The epithelial rete ridges are elongated, and their lower tips characteristically bend inwards, appearing to point towards the centre of the lesion.

**Cellular Changes:**
*   **Koilocytosis:** This is the histopathologic hallmark of HPV infection, representing the viral cytopathic effect. Koilocytes are virus-infected keratinocytes located in the upper stratum malpighii, characterized by a hyperchromatic, crinkled nucleus surrounded by a prominent clear perinuclear halo (vacuolation).
*   **Keratohyaline granules:** Irregular clumps of coarse keratohyaline granules are conspicuously present in the granular cell layer, particularly in the "valleys" between the mucosal papillae.
*   **Electron microscopy:** High-resolution imaging can reveal numerous intranuclear viral particles within the infected cells.

> [!warning] Diagram Alert
> histologic cross-section of a verruca showing exophytic papillomatosis, acanthosis, koilocytosis in the upper layers, and elongated rete ridges pointing inwards toward the center of the lesion

---

**Mnemonic for Histological Features of Warts:**
Remember **PHAKK** to recall the characteristic microscopic findings of a wart:
*   **P** - Papillomatosis
*   **H** - Hyperkeratosis (with parakeratosis)
*   **A** - Acanthosis
*   **K** - Koilocytosis (the viral hallmark)
*   **K** - Keratohyaline granules (clumped)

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
