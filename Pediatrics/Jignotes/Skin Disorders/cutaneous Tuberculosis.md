---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 534
---
# cutaneous Tuberculosis

### Classification and Pathogenesis

Cutaneous tuberculosis is caused by an infection with the bacteria **[[Mycobacterium tuberculosis]]**. The clinical presentation and morphological variant of the disease depend entirely on two major factors:
1.  **Immune status** of the host (specifically [[Cell Mediated Immunity#Cell-Mediated Immunity|cell-mediated immunity]])
2.  **Route of inoculation** or spread of the bacteria (e.g., direct inoculation, hematogenous spread, or contiguous spread from an underlying focus).

Based on these factors, cutaneous tuberculosis is broadly classified into four major types:
*   **[[Lupus vulgaris]]**
*   **[[Scrofuloderma]]**
*   **[[Tuberculosis verrucosa cutis]]**
*   **[[Tuberculids]]**

> [!warning] Diagram Alert
> clinical photographs illustrating the characteristic lesions of cutaneous tuberculosis including the annular plaque of lupus vulgaris, the discharging serpiginous sinuses of scrofuloderma, and the warty plaque of tuberculosis verrucosa cutis

---

### Clinical Features of Cutaneous Tuberculosis Variants

The different types of cutaneous tuberculosis present with distinct morphological features and have specific sites of predilection.

| Variant | Immune Status of Host | Route of Spread | Morphology of Lesions | Sites of Predilection |
| :--- | :--- | :--- | :--- | :--- |
| **Lupus vulgaris** | Moderate | Hematogenous or contiguous | Solitary, well-defined, annular/arcuate plaque with an atrophic/scarred center.<br><br>Periphery shows pink-brown, deep-seated nodules which exhibit a characteristic **apple-jelly appearance** on **diascopy**. | Head, neck, and buttocks |
| **Scrofuloderma** | Poor | Contiguous from underlying [[lymph nodes]], bones, or joints | Firm, subcutaneous nodules which break open to form sinuses.<br><br>The mouth of the [[Secondary Skin Lesions#Sinus\|sinus]] is serpiginous with undermined edges and remains fixed to the underlying [[lymph node]]. | Cervical lymph nodes (most frequently), tibia, and sternoclavicular joints |
| **Tuberculosis verrucosa cutis** | Excellent | Direct inoculation | Single, warty firm plaque with a violaceous halo.<br><br>The surface has clefts and fissures that discharge pus. There may be scarring at the center. | Sites of trauma |
| **Tuberculids** | Excellent | Hypersensitivity reaction | Papular or papulonecrotic lesions. | Trunk |

---

### Diagnosis

*   **Histopathology**: A skin biopsy is the cornerstone for confirming the diagnosis, usually demonstrating typical tuberculous findings like granuloma formation and varying degrees of caseation necrosis.
*   **Systemic Evaluation**: All patients diagnosed with cutaneous tuberculosis must undergo a thorough clinical and radiological evaluation to rule out underlying **systemic tuberculosis** (e.g., [[Tuberculosis#Pulmonary Tuberculosis|pulmonary tuberculosis]], lymph node tuberculosis, or osteoarticular tuberculosis).

---

### Treatment Protocol

The treatment of cutaneous tuberculosis strictly follows standard **antitubercular therapy (ATT)** regimens. 

**Standard Regimen Structure:**
*   **Intensive Phase (8 weeks / 2 months):** Utilizes four antitubercular medications to rapidly reduce the bacterial load.
    *   **[[Isoniazid]]**
    *   **[[Rifampicin]]**
    *   **[[Ethambutol]]**
    *   **[[Pyrazinamide]]**
*   **Continuation Phase (16 weeks / 4 months):** Utilizes three agents to eliminate the remaining dormant bacilli and prevent relapse.
    *   **Isoniazid**
    *   **Rifampicin**
    *   **Ethambutol**

*Mnemonic for Intensive Phase Drugs*: **HRZE** (H = Isoniazid, R = Rifampicin, Z = Pyrazinamide, E = Ethambutol).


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
