---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 223
---

# STK11 gene and cancer

### STK11 gene (Liver Kinase B1 / LKB1)

**Overview of the Gene**
The STK11 gene (Serine/Threonine Kinase 11), also commonly referred to as LKB1, is a critical tumor suppressor gene involved in the regulation of cellular metabolism, energy homeostasis, and cell growth. Loss of its function removes key metabolic "brakes" within the cell, facilitating unregulated proliferation and malignant transformation.

**Normal Physiologic Function**
*   **Metabolic Checkpoint:** Under normal physiologic conditions, STK11 acts as a master upstream activator of the AMPK family of kinases (AMP-activated protein kinase). 
*   **Energy Sensing:** It functions as a potent inhibitor of pro-growth programs of metabolism and [[angiogenesis]].
*   **Growth Suppression:** When cellular nutrient and energy levels are depleted, STK11 activates AMPK, which subsequently forces the cell to halt growth and proliferation in order to conserve energy and survive the metabolic stress. 

> [!warning] Diagram Alert
> flowchart illustrating the stk11/lkb1 signaling pathway activating ampk and inhibiting cellular growth during low nutrient and energy states

### Germline Mutations: [[Peutz-Jeghers Syndrome]]
Inherited (germline) loss-of-function mutations in the STK11 gene are the primary cause of Peutz-Jeghers syndrome. This autosomal dominant disorder strongly predisposes individuals to both benign lesions and multiple malignancies.

*   **Clinical Presentation:**
    *   **Gastrointestinal polyps:** Patients characteristically develop multiple benign [[Hamartomatous Polyps - Juvenile#Hamartomatous Polyps|hamartomatous polyps]], most commonly located in the jejunum of the small intestine.
    *   **Mucocutaneous hyperpigmentation:** The most common and classic clinical sign is the presence of dark macules or freckles around the lips and oral mucosa (perioral melanosis).
*   **Cancer Predisposition:** Individuals with Peutz-Jeghers syndrome have a significantly elevated lifetime risk of developing several types of cancer, including:
    *   Gastrointestinal cancers (specifically colon carcinoma, stomach cancer, and [[pancreatic carcinoma]]).
    *   [[Breast carcinoma]].
    *   Thyroid cancer.

> **Mnemonic for Peutz-Jeghers Syndrome:**
> **STK11** helps you remember the classic triad:
> **S**pots (hyperpigmentation / perioral melanosis)
> **T**ract (hamartomatous polyps mainly in the jejunal tract)
> **K**inases (Defect in AMPK activator)
> **1**ncreased risk of carcinomas (Breast, GI, Thyroid)
> **1**nherited (Germline mutation)

### Somatic Mutations in Sporadic Cancers
Acquired (somatic) biallelic loss-of-function mutations in the STK11 gene are frequently implicated in the pathogenesis of various sporadic (non-inherited) malignancies. Loss of this metabolic checkpoint allows cancer cells to bypass standard energy-sensing controls, supporting rapid tumor growth even in harsh microenvironments. 

*   **Common Sporadic Cancers Associated with STK11 Mutations:**
    *   [[Lung carcinoma]]
    *   Breast carcinoma
    *   Pancreatic carcinoma
    *   Stomach carcinoma (esophageal/gastric cancers)
    *   Certain [[Leukemia|leukemias]]

### Summary Table: STK11 Gene Profile

| Feature | Description |
| :--- | :--- |
| **Gene Name** | STK11 gene (also known as LKB1) |
| **Gene Category** | Tumor suppressor gene |
| **Protein Target** | Activates the AMPK family of kinases |
| **Primary Action** | Suppresses cell growth and proliferation when nutrients/energy are low |
| **Associated Familial Syndrome** | Peutz-Jeghers syndrome |
| **Key Malignancies (Germline & Somatic)** | Carcinomas of the lung, breast, pancreas, stomach, colon; certain leukemias |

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
