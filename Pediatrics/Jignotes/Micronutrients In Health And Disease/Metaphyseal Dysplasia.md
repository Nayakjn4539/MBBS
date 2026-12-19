---
status: pending
tags: []
subject: Pediatrics
topic: Micronutrients In Health And Disease
up: 88
---

# Metaphyseal Dysplasia

### Overview of Metaphyseal Dysplasia

Metaphyseal dysplasia refers to a group of intrinsic skeletal dysplasias characterized by abnormal development and irregular ossification of the metaphyses of the long bones. In the context of [[Vitamins|micronutrients]] and pediatric bone health, it is highly significant because it serves as a primary differential diagnosis for [[Rickets|rickets]]. While it mimics rickets phenotypically and radiologically, it requires an entirely different management approach due to its distinct underlying genetic pathophysiology.

### Clinical Features

The clinical presentation of metaphyseal dysplasia closely mirrors that of [[Vitamin D#Nutritional Rickets|nutritional rickets]] or [[refractory rickets]], making clinical distinction challenging without further investigation. Key clinical manifestations include:
*   **[[Short stature]]**: A prominent feature due to compromised linear bone growth at the abnormal growth plates.
*   **Bony deformities**: Progressive and marked bowing of the legs, typically manifesting as genu varum (bow-legs).
*   **Waddling gait**: Arises secondary to the altered biomechanics of the lower limbs and hip joints.

### Biochemical Findings

The hallmark of distinguishing metaphyseal dysplasia from rickets lies in the laboratory evaluation. 
*   **Rickets**: Typical biochemical markers include low or normal serum calcium, low serum phosphate, and characteristically high [[alkaline phosphatase]].
*   **Metaphyseal Dysplasia**: The classic biochemical findings of rickets are **absent**. The child will have normal levels of serum calcium, serum phosphate, and alkaline phosphatase, proving that the structural bone defects are not due to a mineral or micronutrient deficiency.

### Specific Variants: Jansen Metaphyseal Chondrodysplasia

While most forms of metaphyseal dysplasia have normal calcium and phosphate profiles, **Jansen metaphyseal chondrodysplasia** is a notable exception. 
*   **Biochemical Exception**: It is one of the rare non-malignant causes of **[[hypercalcemia]]** in childhood.
*   **Pathogenesis**: It is caused by an activating mutation in the PTH/PTHrP receptor, leading to ligand-independent cyclic AMP accumulation, essentially mimicking hyperparathyroidism despite low or undetectable [[parathyroid hormone]] levels.

> [!warning] Diagram Alert
> Flowchart comparing the diagnostic approach and differentiation between Rickets (abnormal biochemistry) and Metaphyseal Dysplasia (normal biochemistry with mimicking clinical/X-ray findings)

### Key Differences: Rickets vs. Metaphyseal Dysplasia

| Clinical / Laboratory Feature | Rickets | Metaphyseal Dysplasia |
| :--- | :--- | :--- |
| **Pathophysiology** | Undermineralization due to micronutrient deficiency (Vitamin D, Calcium) or phosphate wasting | Intrinsic genetic defect of cartilage and [[bone formation]] at the growth plate |
| **Clinical Presentation** | Short stature, genu varum, waddling gait, craniotabes, rachitic rosary | Short stature, genu varum, waddling gait |
| **Serum Calcium** | Low or Normal | Normal (Elevated in Jansen metaphyseal chondrodysplasia) |
| **Serum Phosphate** | Low | Normal |
| **Alkaline Phosphatase** | Elevated | Normal |

*Mnemonic for differentiating Metaphyseal Dysplasia from Rickets:*
**MNEMONIC**: **M**etaphyseal **D**ysplasia = **M**imics disease (Rickets clinically) but **D**eclines abnormalities (Normal biochemical labs).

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
