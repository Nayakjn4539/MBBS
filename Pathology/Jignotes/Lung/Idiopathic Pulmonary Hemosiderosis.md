---
status: pending
tags: []
subject: Pathology
topic: Lung
up: 534
---

# Idiopathic Pulmonary Hemosiderosis

*Disclaimer: The following comprehensive medical notes contain information from outside of the given sources, as the specific condition Idiopathic Pulmonary Hemosiderosis is not detailed in the provided text. You may want to independently verify this information. General concepts like hemosiderin-laden macrophages and iron stains are supported by the provided pathology sources.*

### **Idiopathic Pulmonary Hemosiderosis (IPH)**

**1. Overview and Definition**
*   **Idiopathic pulmonary hemosiderosis** is a rare, immune-mediated respiratory disorder of unknown etiology. 
*   It is characterized by recurrent, episodic bleeding into the alveolar spaces, leading to the accumulation of hemosiderin in the lungs and eventually causing irreversible pulmonary fibrosis.

**2. Epidemiology**
*   **Age group:** Predominantly affects children (usually presenting before the age of 10), but can occasionally occur in adults.
*   **Gender:** In the pediatric population, the incidence is equal among males and females. In adult-onset cases, there is a slight male predominance.

**3. Etiology and Pathogenesis**
*   The exact cause remains unknown (idiopathic), but an abnormal immune response is highly suspected.
*   **Autoimmune Associations:** It is frequently associated with other autoimmune conditions such as [[celiac disease]] (often presenting with [[dermatitis herpetiformis]]), [[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]], and [[Hashimoto Thyroiditis|autoimmune thyroiditis]].
*   **Heiner Syndrome:** A specific pediatric variant of IPH driven by a severe hypersensitivity to cow's milk proteins.
*   *Key Pathological Rule:* Unlike other causes of pulmonary hemorrhage, IPH shows an absolute **lack** of underlying [[vasculitis]], [[granulomatous inflammation]], or detectable anti-GBM antibodies.

**4. Clinical Features**
Presentations range from acute, life-threatening catastrophic bleeds to chronic, insidious symptoms like progressive fatigue and dyspnea.
*   **Classic Clinical Triad:**
    1.  **[[Common Respiratory symptoms#Hemoptysis|Hemoptysis]]** (coughing up blood; may be swallowed in young children leading to hematemesis).
    2.  **[[Iron deficiency anemia]]** (due to iron being sequestered within the lung macrophages, rendering it unavailable for systemic hematopoiesis).
    3.  **Diffuse pulmonary infiltrates** (seen on chest X-ray or HRCT).

> **Mnemonic for the Classic Triad of IPH:**
> **"HIP"**
> **H**emoptysis
> **I**ron deficiency anemia
> **P**ulmonary infiltrates

**5. Morphological Features**

> [!warning] Diagram Alert
> Microscopic illustration showing alveolar spaces filled with hemosiderin-laden macrophages, thickened alveolar septa, and intact pulmonary capillaries without any signs of vasculitis

*Gross Pathology:*
*   The lungs are heavy, boggy, and enlarged.
*   The cut surface displays a characteristic red-brown to dark brown discoloration due to the mixture of fresh blood and old hemosiderin pigment.

*Microscopic Pathology:*
*   **Alveolar Spaces:** Packed with free red blood cells and numerous **hemosiderin-laden macrophages** (also known as heart failure cells or siderophages).
*   **Alveolar Septa:** Exhibit marked thickening, reactive hyperplasia of **Type II pneumocytes**, and variable degrees of interstitial fibrosis in chronic, late-stage cases.
*   **Vessels:** Intact pulmonary vasculature with *no* evidence of capillaritis or immune complex deposition.

**6. Diagnostic Investigations**

| Investigation | Key Findings |
| :--- | :--- |
| **Bronchoalveolar Lavage (BAL)** | Fluid remains persistently hemorrhagic on sequential aliquots; cytology reveals abundant hemosiderin-laden macrophages. |
| **Complete Blood Count (CBC)** | Shows a classic hypochromic, microcytic iron deficiency anemia. |
| **Radiology (CXR/HRCT)** | *Acute:* Diffuse, patchy alveolar infiltrates. <br> *Chronic:* Reticulonodular interstitial pattern indicating pulmonary fibrosis. |
| **Lung Biopsy (Gold Standard)** | Demonstrates intra-alveolar hemorrhage and macrophages. Special histochemical stains like the **Prussian blue stain** (or Perl's stain) specifically highlight the iron/hemosiderin as deep blue. |
| **[[Immunofluorescence]] (IF)** | Negative for immune complexes or linear IgG deposition (Crucial for ruling out other syndromes). |

**7. Differential Diagnosis of Diffuse Alveolar Hemorrhage**
It is critical to differentiate IPH from other pulmonary hemorrhage syndromes:

| Disease Entity | Key Distinguishing Pathological Features |
| :--- | :--- |
| **[[Goodpasture Syndrome]]** | Linear IgG deposits on the basement membrane; positive anti-GBM antibodies; concomitant renal involvement (glomerulonephritis). |
| **[[Wegener Granulomatosis]]** | Necrotizing granulomatous vasculitis; positive c-ANCA (PR3 antibodies); upper respiratory tract involvement. |
| **[[Microscopic Polyangiitis]]** | Leukocytoclastic vasculitis; positive p-ANCA (MPO antibodies); renal involvement. |
| **Idiopathic Pulmonary Hemosiderosis** | Exclusively pulmonary; **NO vasculitis**; **NO autoantibodies**; Immunofluorescence is definitively negative. |

**8. Treatment and Prognosis**
*   **Acute Management:** Supportive care, supplemental oxygen, and blood transfusions for severe anemia.
*   **Medical Therapy:** Systemic [[Topical and Systemic Corticosteroids|corticosteroids]] are the primary treatment during acute bleeding episodes. Immunosuppressive agents (e.g., [[azathioprine]], [[cyclophosphamide]]) are utilized for steroid-refractory cases.
*   **Dietary Modifications:** A strict gluten-free diet if associated with celiac disease, or complete avoidance of dairy if Heiner syndrome is diagnosed.
*   **Prognosis:** The clinical course is characterized by intermittent exacerbations and remissions. Recurrent hemorrhages inevitably lead to progressive interstitial lung disease, pulmonary hypertension, and eventually cor pulmonale.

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
