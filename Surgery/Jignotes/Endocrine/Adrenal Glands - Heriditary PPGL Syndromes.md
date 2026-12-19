---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 156
---

# Adrenal Glands - Heriditary PPGL Syndromes

# Hereditary PPGL Syndromes (Pheochromocytoma and Paraganglioma)

**[[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]** and **Paraganglioma** are collectively referred to as **PPGL**. While historically taught under the "Rule of 10", modern genetic analysis reveals that a significantly higher percentage of these tumors are hereditary.

### The "Rule of 10" vs. Modern Genetics
Classically, pheochromocytoma was described by the **Rule of 10**:
*   10% Familial
*   10% Bilateral
*   10% Malignant
*   10% Extra-adrenal
*   10% in Children

**Current Understanding:**
*   Approximately **25-40%** of patients with PPGLs have a germline mutation (hereditary).
*   Mutations in at least six distinct genes predispose to these tumors: **RET**, **NF1**, **VHL**, **SDHB**, **SDHC**, and **SDHD**.

---

### Major Hereditary Syndromes Associated with PPGL

#### 1. Multiple Endocrine Neoplasia Type 2 (MEN 2)
*   **Gene:** **RET proto-oncogene** (autosomal dominant).
*   **Pathology:** The onset of pheochromocytoma is often preceded by **adrenomedullary hyperplasia**.
*   **Characteristics:**
    *   Tumors are frequently **bilateral** (approx. 50%).
    *   Rarely malignant (3-5%).
    *   Produce both **adrenaline** (epinephrine) and **[[Norepinephrine|noradrenaline]]**.
*   **Subtypes:**
    *   **MEN 2A**: Medullary thyroid carcinoma (MTC), Pheochromocytoma, Parathyroid hyperplasia (Hyperparathyroidism).
    *   **MEN 2B**: Medullary thyroid carcinoma (aggressive), Pheochromocytoma, Mucosal neuromas, **Marfanoid habitus**.

#### 2. Von Hippel-Lindau Syndrome (VHL)
*   **Gene:** **VHL tumor suppressor gene** (Chromosome 3p).
*   **Biochemistry:** Tumors usually produce **noradrenaline** only.
*   **Associated Features:**
    *   **Hemangioblastoma** of the CNS (cerebellum, spine) and retina.
    *   **[[Renal cell carcinoma]]** (clear cell type) and renal cysts.
    *   Pancreatic cysts and neuroendocrine tumors.
    *   Epididymal cystadenomas.

#### 3. Neurofibromatosis Type 1 (NF1)
*   **Gene:** **NF1 tumor suppressor gene** (Chromosome 17).
*   **Incidence:** Pheochromocytoma occurs in only 1-5% of NF1 patients.
*   **Associated Features:**
    *   **CafÃ©-au-lait spots**.
    *   **[[Neurofibromas]]** (cutaneous and plexiform).
    *   Axillary/inguinal freckling.
    *   **Lisch nodules** (iris hamartomas).

---

### Familial Paraganglioma Syndromes (SDH Mutations)

These syndromes are caused by mutations in the **[[Coenzymes and Cofactors of Citric Acid Cycle|Succinate Dehydrogenase]]** (SDH) enzyme complex (part of the mitochondrial electron transport chain/Krebs cycle).

> [!warning] Diagram Alert
> Krebs cycle illustrating the role of Succinate Dehydrogenase converting Succinate to Fumarate

| Mutation | Gene Location | Key Clinical Features | Malignancy Risk |
| :--- | :--- | :--- | :--- |
| **SDHB** | Chromosome 1 | **"B is for Bad"**<br>Strongly associated with **malignant pheochromocytoma** and extra-adrenal paraganglioma.<br>Also associated with Renal cell carcinoma. | **High** (~50% malignancy rate) |
| **SDHD** | Chromosome 11 | **"D is for Dad"**<br>Exhibits **maternal imprinting** (disease only manifests if inherited from the father).<br>Typically causes **head and neck paraganglioma** (e.g., carotid body tumor) which are often multiple. | Low (<5%) |
| **SDHC** | Chromosome 1 | Less common.<br>Associated with benign Head and Neck Paragangliomas. | Rare |

**Mnemonic for SDH Mutations:**
*   **SDH-B** = **B**ad (Malignant), **B**one metastases.
*   **SDH-D** = **D**ad (Paternal transmission), **D**ual locations (Head/Neck + Abdomen).

---

### Clinical Approach and Screening

**When to suspect a hereditary cause:**
*   Young patients (e.g., children or young adults).
*   **Bilateral pheochromocytoma**.
*   **Extra-adrenal paraganglioma**.
*   Family history of PPGL or associated tumors (e.g., MTC, RCC).
*   Presence of syndromic features (e.g., retinal angioma, mucosal neuromas).

**Genetic Testing Strategy:**
*   All patients with PPGL should ideally undergo genetic counseling and testing.
*   **Sequential testing:** Based on clinical phenotype (e.g., if thyroid mass present $\rightarrow$ test RET; if head/neck tumor present $\rightarrow$ test SDHD).
*   **Next-Generation Sequencing (NGS):** Allows simultaneous testing of all susceptibility genes (RET, VHL, NF1, SDHx, TMEM127, MAX).

**Management of Hereditary Tumors:**
*   **Bilateral Disease:** In syndromes like MEN 2 and VHL, bilateral adrenalectomy may be required.
*   **Cortical Sparing:** To prevent permanent Addisonian crisis (adrenal insufficiency), a **cortical-sparing adrenalectomy** (subtotal adrenalectomy) is preferred for bilateral small tumors to preserve cortisol production capability.
*   **Screening Relatives:** First-degree relatives of confirmed mutation carriers must be screened (genetic testing and/or biochemical/imaging surveillance).

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
