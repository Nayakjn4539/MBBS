---
status: pending
tags: []
subject: Dermatology
topic: Lipid And Metabolic Disorders
up: 238
---

# Alkaptonuria

### Alkaptonuria (Ochronosis)

#### Overview & Pathophysiology
Alkaptonuria is a rare, inherited metabolic disorder characterized by the systemic accumulation and tissue deposition of homogentisic acid (HGA). The condition occurs due to a defect in the metabolism of the [[amino acids]] [[phenylalanine]] and [[tyrosine]]. Over time, HGA aggregates in connective tissues, cartilage, and vital organs, leading to a dark discoloration known as ochronosis and subsequent structural damage.

#### Clinical Features
The clinical presentation evolves over decades, with specific signs manifesting at different stages of life.

**Early Manifestations:**
*   **Dark Urine:** For many years, the only clinical indication of the disease may be urine that turns dark upon standing.

**Mucocutaneous Manifestations (Apparent by the 3rd Decade):**
*   **Osler's sign:** Pigmentation of the [[sclera]].
*   **Cartilage Discoloration:** Prominent darkening of the ear cartilage and nasal cartilage.
*   **Skin Macules:** Blue or mottled brown macules frequently appear on the fingers, ears, nose, genital regions, axillary apices, and the buccal mucosa and vaginal mucosa.
*   **Acral Pigmentation:** Palmoplantar pigmentation may occur, accented along the thenar eminences and hypothenar eminences as pigmented, pitted papules. 
*   **Glandular Secretions:** Apocrine sweat glands are rich in ochronotic pigment granules, which can lead to brown-black sweat, and the cerumen is frequently black.

**Systemic Involvement:**
*   **Ochronotic arthropathy:** An aggressive arthropathy that primarily involves the axial spine joints initially, eventually progressing to affect the knees, shoulders, and hips. Tendon rupture is a known complication.
*   **Cardiovascular Disease:** Results from the deposition of HGA in the aortic valves and mitral valves.
*   **Renal Disease:** Characterized by the formation of HGA stones in the urinary system, which can eventually progress to [[Acute renal failure|renal failure]].

> [!warning] Diagram Alert
> illustration of a human body highlighting the classic sites of ochronotic pigment deposition including ear cartilage, sclera, spine, heart valves, and kidneys

#### Radiographic Findings
Radiological assessment is highly characteristic, especially in the spine:
*   Early calcification of the intervertebral disks.
*   Progressive narrowing of the intervertebral spaces.
*   Eventual disk collapse.

#### Summary of Affected Organ Systems

| **Organ System** | **Primary Clinical / Pathological Finding** |
| :--- | :--- |
| **Genitourinary** | Dark urine, HGA stones, renal failure. |
| **Musculoskeletal** | Ochronotic arthropathy (spine, large joints), disk collapse, tendon rupture. |
| **Cardiovascular** | HGA deposition in aortic valves and mitral valves. |
| **Dermatologic/Ocular** | Scleral pigmentation (Osler's sign), dark ear cartilage, blue/brown macules, black cerumen. |

#### Management and Treatment
Currently, there is no completely effective cure for alkaptonuria. Management is largely supportive and preventative.

*   **Dietary Intervention:** Restriction of dietary tyrosine and phenylalanine is recommended, although it may not completely halt disease progression.
*   **Pharmacotherapy:** Nitisinone can dramatically reduce the excretion of HGA; however, it does not appear to reverse or be effective once joint disease has already been established. (Note: Nitisinone therapy carries a risk of inducing tyrosine keratopathy).
*   **Surgical Intervention:** Advanced systemic disease often necessitates joint replacement or cardiac valve replacement.

> **Mnemonic for Alkaptonuria Clinical Features:**
> **"BLACK"**
> *   **B**lack / dark urine
> *   **L**arge joint and axial arthropathy
> *   **A**ortic & mitral valve disease
> *   **C**artilage darkening (Ear/Nose/Sclera)
> *   **K**idney stones (HGA stones)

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
