---
status: pending
tags: []
subject: Pathology
topic: Neoplasia
up: 218
---

# E-cadherin and cancer cells

### E-cadherin and its Role in Neoplasia

**Basic Physiology and Function**
*   E-cadherin is an important transmembrane glycoprotein responsible for cell adhesion.
*   It normally functions to keep epithelial cells tightly bound to one another, preventing abnormal cell motility. 
*   It is encoded by the CDH1 gene.

**Role as a Tumor Suppressor Gene**
*   In the context of neoplasia, the CDH1 gene acts as an inhibitor of invasion and [[metastasis]].
*   Normal expression of E-cadherin restricts cells from breaking away from the primary tumour mass.
*   Loss-of-function mutations or down-regulation of E-cadherin leads to decreased cellular adhesion, thus enabling tumour cells to detach, resulting in local invasion and distant metastasis.

> [!warning] Diagram Alert
> mechanism of e-cadherin loss leading to tumor cell detachment, basement membrane invasion, and metastasis

**Specific Malignancies Associated with E-cadherin Loss**
The loss of E-cadherin due to a CDH1 mutation is a hallmark pathogenetic mechanism in specific, highly characteristic malignancies. 

| Malignancy | Characteristic Pathological Features |
| :--- | :--- |
| **Diffuse gastric adenocarcinoma** | Due to the loss of E-cadherin, the malignant cells become *dyscohesive*. They fail to form normal glands and instead infiltrate the gastric wall diffusely, presenting microscopically as signet ring cells (where intracellular mucin pushes the nucleus to the periphery). Grossly, this diffuse infiltration leads to a thickened, rigid stomach wall known as linitis plastica (leather bottle stomach). |
| **Invasive lobular carcinoma of the breast** | The neoplastic cells lose their cohesiveness and typically invade the stroma in a characteristic Indian file pattern or single file pattern (monomorphic cells arranged sequentially in a single line). |
| **Familial gastric cancer** | Inherited germline mutations in the CDH1 gene heavily predispose individuals to early-onset gastric carcinoma and lobular carcinoma of the breast. |

**Key Histological Correlates of E-cadherin Deficiency**
1.  **Loss of Cellular Cohesion:** Tumour cells do not stick together, resulting in individual infiltrating cells rather than solid epithelial nests or well-formed glands.
2.  **Signet ring cells:** Morphological change commonly seen in the stomach when dyscohesive cells accumulate intracellular mucin.
3.  **Single file pattern:** Individual cells marching in a straight line through the connective tissue stroma, classic for lobular breast cancer.

**Mnemonic**
To easily remember the consequences and tumours associated with E-cadherin loss, remember the **"L"**s:
*   **L**oss of adhesion
*   **L**obular carcinoma of the breast
*   **L**initis plastica (diffuse gastric adenocarcinoma)
*   **L**ine formation (Indian file pattern)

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
