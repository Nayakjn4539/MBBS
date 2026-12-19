---
status: pending
tags: []
subject: Microbiology
topic: Mycology
up: 252
---

# Aspergillus Fumigatus

**Classification & Characteristics**
*   *A. fumigatus* is an opportunistic fungal pathogen and a ubiquitous environmental saprophyte found in soil, dust, and decomposing organic matter.
*   It grows exclusively as a filamentous mold (not dimorphic) and does not possess a yeast phase in tissues.
*   Transmission occurs primarily via the inhalation of airborne conidiospores.

**Risk Factors for Invasive Infection**
*   Profound [[neutropenia]] and neutrophil dysfunction.
*   Prolonged glucocorticoid therapy (considered the most important risk factor).
*   Underlying structural lung disease (e.g., tuberculosis cavities, chronic obstructive pulmonary disease).
*   Anti-tumor necrosis factor therapy and other immunosuppressive regimens.

**Clinical Manifestations ([[Aspergillosis]])**
Depending on the host's immune status, *A. fumigatus* causes a wide spectrum of diseases:
*   **Allergic bronchopulmonary aspergillosis (ABPA):** A severe hypersensitivity reaction typically seen in patients with [[bronchial asthma]] or [[cystic fibrosis]].
*   **Aspergilloma (Fungal ball):** A non-invasive mass of hyphal tissue that colonizes pre-existing lung cavities (often derived from prior [[tuberculosis]]).
*   **Acute angio-invasive pulmonary aspergillosis:** A highly severe and frequently fatal infection in immunocompromised hosts. The fungus invades blood vessels, leading to tissue infarction and dissemination to the brain, [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]], and other organs.
*   **Extrapulmonary local infections:** Includes [[otomycosis]] (fungal infection of the external ear canal), [[keratitis]], endophthalmitis, and osteomyelitis.

**Laboratory Diagnosis**

> [!warning] Diagram Alert
> flowchart showing the diagnostic algorithm for Aspergillus fumigatus including sample collection, microscopy, fungal culture, and biomarker detection

*   **Specimen Collection:**
    *   Sputum, bronchoalveolar lavage (BAL) fluid, and tissue biopsies depending on the site of involvement.
*   **Direct Microscopy:**
    *   Specimens are examined using a **[[KOH Mount|Potassium hydroxide mount]]** (KOH mount) or stained with histopathological stains like Gomori methenamine silver stain (GMS), Periodic acid-Schiff stain (PAS), or Hematoxylin-eosin stain.
    *   **Key Finding:** Demonstrates characteristic **septate hyaline hyphae** with **acute angle branching** (V-shaped, 45-degree, dichotomous branches).
*   **Fungal Culture:**
    *   Grown on **Sabouraud dextrose agar** (SDA) without cycloheximide, incubated at 25°C.
    *   **Macroscopic appearance:** Rapidly growing, smoky green colonies with a velvety to powdery texture and a white reverse side.
    *   **Microscopic appearance (Lactophenol cotton blue mount):**
        *   The conidiophore terminates in a conical-shaped vesicle.
        *   **Phialides** are arranged in a single row and cover *only* the **upper third to half** of the vesicle.
        *   Long chains of hyaline conidia arise from the phialides.
*   **Biomarker/Antigen Detection:**
    *   Detection of **Galactomannan antigen** in serum or BAL fluid using ELISA is an excellent, highly specific early marker for invasive aspergillosis.
    *   **Beta-D-Glucan assay** is positive but non-specific (detects various invasive mycoses).

> [!warning] Diagram Alert
> microscopic appearance of Aspergillus fumigatus showing the conidiophore, conical vesicle, single row of phialides on the upper third, and radiating chains of conidia

**Treatment and Management**

| Clinical Condition | Recommended Management |
| :--- | :--- |
| **Invasive Aspergillosis** | **[[Voriconazole]]** is the drug of choice. Alternatives include **[[Amphotericin\|Liposomal amphotericin B]]**, [[Posaconazole]], or echinocandins like [[Caspofungin]]. |
| **Aspergilloma** | Surgical excision is the primary treatment; systemic antifungals have poor penetration into the cavity. |
| **Allergic bronchopulmonary aspergillosis** | Systemic [[Topical and Systemic Corticosteroids\|corticosteroids]] with or without oral [[Itraconazole]] to reduce the fungal burden and antigenic stimulus. |

**Memory Aids & Mnemonics**
*   *Morphology Trick:* **"A"** is for **[[Aspergillus]]** = **A**cute **A**ngle Branching.
*   *Species Differentiator Trick:* *A. **FUM**igatus* = **FUM**es rise **UP** (The phialides and conidia are located only on the **UPper** one-third of the vesicle).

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
