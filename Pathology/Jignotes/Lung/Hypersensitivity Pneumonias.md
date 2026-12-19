---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 528
---

# Hypersensitivity Pneumonias

### Hypersensitivity Pneumonitis (Allergic Alveolitis)

**Definition**
Hypersensitivity pneumonitis (HP) is an immunologically mediated inflammatory disease affecting the lung parenchyma, specifically the [[alveoli]] and the pulmonary interstitium. It is triggered by an abnormal sensitivity to the repeated inhalation of specific organic antigens or occupational dusts. 

#### Etiopathogenesis and Immunology
The pathogenesis of HP is distinct from [[bronchial asthma]] (which is a Type I hypersensitivity) and instead involves a dual immunological mechanism:
*   **Early Phase**: Driven primarily by a **[[Hypersensitivity|Type III hypersensitivity]]** reaction. Inhaled antigens combine with pre-formed antibodies to form an immune complex that deposits in the lung, triggering acute inflammation.
*   **Late/Chronic Phase**: Prolonged or repeated exposure initiates a **[[Type IV hypersensitivity]]** (cell-mediated/delayed) response. T-lymphocytes and [[macrophages]] orchestrate the formation of granulomas and subsequent tissue scarring.

> [!warning] Diagram Alert
> Flowchart illustrating the stepwise pathogenesis of Hypersensitivity Pneumonitis, transitioning from initial acute Type III immune-complex deposition to the chronic Type IV T-cell mediated granulomatous response

#### Common Etiological Variants
Various occupational and environmental exposures lead to classically named syndromes based on the source of the extrinsic antigen:

| Variant | Source of Exposure | Causative Antigen |
|---|---|---|
| **Farmer's lung** | Moldy hay | *Micropolyspora faeni* / Thermophilic actinomycetes |
| **Pigeon breeder's lung** (Bird fancier's lung) | Bird droppings and feathers | Avian proteins |
| **Humidifier lung** (Air-conditioner lung) | Contaminated aerosols from ACs or humidifiers | Thermophilic bacteria |
| **[[Factories Act\|Byssinosis]]** | Cotton mills | Cotton dust |

*Mnemonic:* 
To remember the hypersensitivity mechanisms involved in HP, use: **"In HP, 3 comes before 4"** 
*(Early acute phase = **Type 3** hypersensitivity; Late chronic phase = **Type 4** hypersensitivity).*

#### Clinical Features
The clinical presentation depends on the intensity and duration of the exposure:
*   **Acute Exposure**: 
    *   Patients present with sudden onset of [[fever]], cough, and [[Common Respiratory symptoms#Dyspnea|dyspnea]].
    *   Symptoms characteristically develop hours (usually 4 to 8 hours) *after* exposure to the offending antigen.
    *   **Hallmark**: The symptoms spontaneously resolve upon complete removal of the exposure.
*   **Chronic Exposure**: 
    *   Results from insidious, continuous, or repetitive low-dose exposure.
    *   Manifests as progressive, unrelenting exertional dyspnea, chronic cough, fatigue, and profound weight loss.
    *   Removal of the antigen at this stage may not yield complete resolution due to irreversible lung scarring.

#### Morphologic Features (Pathology)
*   **Gross (Macroscopic) Pathology**:
    *   *Early*: The lungs may appear relatively normal or show non-specific pulmonary congestion and [[Hemodynamic Pulmonary Edema|pulmonary edema]].
    *   *Late/Chronic*: The lungs become firm, contracted, and rubbery due to heavy scarring, eventually resulting in an end-stage **honeycomb lung**.
*   **Microscopic (Histopathology)**:
    *   **Interstitial inflammation**: The alveolar septa are widened by a dense inflammatory infiltrate predominantly composed of [[lymphocytes]], plasma cells, and macrophages.
    *   **Granulomatous reaction**: A classic finding is the presence of small, loosely formed, non-caseating granulomas scattered within the interstitium.
    *   **Interstitial fibrosis**: Progressive deposition of [[Alveolar-Capillary Membrane|collagen]] and fibroblastic proliferation obliterates the normal alveolar architecture in chronic disease.

#### Complications
If left untreated or if exposure continues, the chronic inflammatory response leads to:
1.  **[[Idiopathic pulmonary fibrosis]]** (irreversible restrictive lung disease).
2.  **[[Pulmonary hypertension]]**.
3.  **Cor pulmonale** (right-sided heart failure secondary to the lung pathology).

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
