---
status: pending
tags: []
subject: Pathology
topic: Genetic Disorders
up: 113
---

# Pompe Disease

### Pompe Disease (Type II Glycogenosis)

**Definition & Genetics**
*   Pompe disease is a rare autosomal recessive Genetic disorder classified as a Glycogen storage disease (specifically Type II glycogenosis).
*   It is uniquely classified as *both* a Glycogen storage disease and a Lysosomal storage disease.

**Aetiology & Pathogenesis**
*   **Enzyme Deficiency:** There is a hereditary deficiency of the enzyme Lysosomal acid alpha-glucosidase (also known as acid maltase).
*   **Mechanism:** Normally, a portion of cellular [[glycogen]] is continuously degraded within [[lysosomes]] by Lysosomal acid alpha-glucosidase. 
*   In the absence of this enzyme, the glycogen contained within the lysosomes is not accessible to cytoplasmic degradation enzymes (like phosphorylases).
*   This leads to the massive accumulation of glycogen within the lysosomes of virtually all organs, eventually causing cellular destruction and organ dysfunction.

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of pompe disease from enzyme deficiency to lysosomal glycogen accumulation and cellular damage

**Clinical Features & Organ Involvement**
*   Although the enzyme deficiency is systemic and all organs are affected, the clinical picture is dominated by the involvement of the myocardium and skeletal muscles.
*   **Heart:** Massive cardiomegaly is the hallmark of the disease.
*   Patients typically present with severe muscle hypotonia and inevitably succumb to cardiac decompensation or respiratory failure at an early age.

**Morphology**
*   **Gross Appearance:** The [[heart]] is markedly enlarged due to the massive accumulation of glycogen within the cardiac muscle cells.
*   **Microscopic Appearance:** On histologic examination, the myocardial fibers are engorged and distended. The stored glycogen is dissolved during routine tissue processing, leaving behind prominent **clear spaces** or vacuoles within the abundant eosinophilic cytoplasm of the myocytes.

> [!warning] Diagram Alert
> microscopic comparison of normal myocardium versus myocardium in pompe disease showing fibers full of glycogen seen as clear spaces

**Summary Table: Key Features of Pompe Disease**

| Feature | Description |
| :--- | :--- |
| **Disease Type** | Glycogen storage disease Type II / Lysosomal storage disease |
| **Deficient Enzyme** | Lysosomal acid alpha-glucosidase |
| **Accumulating Metabolite** | Glycogen |
| **Primary Organ Affected** | Heart (predominant) and skeletal muscles |
| **Key Histopathology** | Myocardial fibers full of glycogen seen as clear spaces |

> **Mnemonic to remember Pompe Disease:**
> **POMPE** destroys the **PUMP** (Heart) -> leading to severe cardiomegaly and heart failure.
> **Type 2** = **2 P's** in **P**om**P**e.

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
