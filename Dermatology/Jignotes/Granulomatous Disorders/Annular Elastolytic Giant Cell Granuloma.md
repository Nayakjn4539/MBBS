---
status: pending
tags: []
subject: Dermatology
topic: Granulomatous Disorders
up: 300
---

# Annular Elastolytic Giant Cell Granuloma

### Annular Elastolytic Giant Cell Granuloma (Actinic Granuloma)

*(Note: While the core of this section is derived directly from the provided text, some supplementary details are drawn from general medical knowledge to provide a fully comprehensive, exam-ready response. Such additions are explicitly marked for independent verification.)*

### Overview & Nomenclature
Annular elastolytic giant cell granuloma (AEGCG) is a rare, chronic granulomatous dermatosis primarily affecting sun-damaged skin. 
*   **Synonyms/Variants:** Often referred to as actinic granuloma or [[granuloma annulare]] of sun-exposed skin. 
*   **Disease Spectrum:** It shares significant clinical and histological overlap with granuloma multiforme (Leiker), and some authorities consider the two to be identical disorders. It has also been proposed that AEGCG may represent a prodromal stage of mid-dermal elastolysis.

### Clinical Presentation
The clinical course is chronic and slowly progressive. 
*   **Morphology:** It typically begins as small papules that expand peripherally to form an atrophic annular plaque. 
    *   **Active Edge:** The advancing border can be elevated up to 4 mm in height.
    *   **Center:** The central area is characteristically slightly depressed and hypopigmented, representing atrophy.
    *   **Configuration:** Coalescing lesions frequently form unusual polycyclic shapes.
*   **Distribution:** Lesions predominantly affect sun-exposed areas (e.g., face, neck, upper trunk, arms). Interestingly, the condition has been noted to spare burn scars.
*   **Symptoms:** Lesions are often asymptomatic, though pruritus may occur in some patients.

### Systemic Associations
While mostly an isolated cutaneous finding, AEGCG has been documented to herald the onset and recurrence of acute myelogenous leukemia (AML). 

### Histopathology
The defining feature of AEGCG is the destruction and phagocytosis of elastic fibers by giant cells.
*   **Cellular Infiltrate:** The histology strongly resembles granuloma annulare (GA) but is distinguished by the prominent presence of multinucleated giant cells.
*   **Elastophagocytosis:** These giant cells typically contain phagocytosed connective tissue. 
*   **Elastin Loss:** A marked decrease or complete absence of elastic tissue is observed in the central areas affected by the granulomas.
*   *Independent medical knowledge:* Unlike typical GA, classic AEGCG lacks significant dermal mucin deposition or widespread collagen necrobiosis.

> [!warning] Diagram Alert
> Histological flowchart comparing Annular Elastolytic Giant Cell Granuloma (prominent elastophagocytosis, loss of elastic fibers, absent mucin) vs. Granuloma Annulare (palisading granulomas, prominent mucin, collagen degeneration) vs. Sarcoidosis (naked non-caseating granulomas)

### Differential Diagnosis

| Condition | Distinguishing Clinical Features | Distinguishing Histological Features |
| :--- | :--- | :--- |
| **Annular Elastolytic Giant Cell Granuloma** | Sun-exposed areas, prominent central atrophy and hypopigmentation. | Elastophagocytosis, prominent loss of elastic tissue, multinucleated giant cells. |
| **Granuloma Annulare (GA)** | Often on distal extremities (knuckles, dorsal feet), less prominent central atrophy. | Palisading granuloma around altered collagen, prominent mucin deposition. |
| **Granuloma Multiforme** | Endemic primarily in central Africa, older adults, upper trunk/arms. | Considered practically identical to AEGCG, with identical loss of elastic tissue. |
| **[[Necrobiosis Lipoidica]]** | Yellow-brown waxy plaques with prominent telangiectasias, usually on anterior shins. | Full-thickness dermal necrobiosis, parallel layering of granulomas, associated with [[diabetes mellitus]]. |

### Treatment and Management
Treatment can be challenging due to the chronic nature of the disease.
*   **Antimalarials:** Systemic therapy with [[chloroquine]] has been reported as a successful treatment for AEGCG.
*   *Independent medical knowledge:* Other therapies frequently utilized include topical and intralesional [[Topical and Systemic Corticosteroids|corticosteroids]], calcineurin inhibitors (like [[tacrolimus]]), systemic [[cyclosporine]], and [[phototherapy]] (such as [[Psoriasis|PUVA]]). Sun protection is universally recommended given the actinic etiology.

### Mnemonic
To remember the key high-yield facts about AEGCG, think of the word **ACTINIC**:
*   **A**nnular atrophic plaques
*   **C**hloroquine (successful treatment option)
*   **T**issue (elastic) phagocytosed by giant cells (elastophagocytosis)
*   **I**dentical to Granuloma multiforme
*   **N**o mucin (*helps differentiate from GA*)
*   **I**lluminated areas (sun-exposed skin)
*   **C**onnected to AML (Acute myelogenous leukemia)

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
