---
status: pending
tags: []
subject: Surgery
topic: Endocrine
up: 157
---
# Adrenal Glands - von Hippel-Lindau disease

# von Hippel-Lindau disease (VHL)

### Overview
von Hippel-Lindau disease is a rare, [[autosomal dominant]] genetic disorder characterized by the formation of tumors and cysts in various parts of the body. It is a hereditary cancer syndrome resulting from a mutation in the VHL tumor suppressor gene located on the short arm of chromosome 3 (3p25-26).

### Genetics and Pathophysiology
*   **Inheritance:** Autosomal dominant pattern with high penetrance but variable expression.
*   **Gene:** VHL gene.
*   **Mechanism:** The VHL protein normally degrades hypoxia-inducible factor (HIF). A mutation prevents this degradation, leading to the accumulation of HIF, which upregulates angiogenic factors like vascular endothelial growth factor (VEGF). This results in the formation of highly vascular tumors (hemangioblastomas, pheochromocytomas, [[renal cell carcinoma]]).

### Adrenal Manifestations: [[General Medicine/Jignotes/Endocrine/Pheochromocytoma]]
In the context of the adrenal gland, VHL is a significant cause of familial pheochromocytoma.

*   **Incidence:** Occurs in 10–20% of VHL patients.
*   **Characteristics:**
    *   Often **bilateral** (unlike sporadic cases which are usually unilateral).
    *   Can be **multifocal** within the adrenal gland.
    *   Often presents at a younger age compared to sporadic cases.
    *   Rarely malignant compared to other hereditary syndromes (like SDHB mutation).
*   **Clinical Features:**
    *   **Paroxysmal hypertension** (episodic high blood pressure).
    *   Classic triad: Headache, Palpitations, Diaphoresis (sweating).
    *   Anxiety and tremors due to excess catecholamine secretion (predominantly [[norepinephrine]]).

> [!warning] Diagram Alert
> Illustration showing the adrenal gland with a tumor mass (pheochromocytoma) seated on top of the kidney

### Systemic Manifestations (The VHL Complex)
Besides the adrenal glands, VHL affects multiple organ systems.

| Organ System | Pathology | Key Features |
| :--- | :--- | :--- |
| **Central Nervous System** | Hemangioblastoma | Vascular tumors in the [[cerebellum]], brainstem, and spinal cord. Can cause ataxia or compression symptoms. |
| **Eye (Retina)** | Retinal angioma | Also known as retinal hemangioblastoma. Can lead to [[retinal detachment]] and vision loss. |
| **Kidney** | Renal cell carcinoma (RCC) | Specifically **Clear cell type**. Often bilateral and multifocal. |
| **Kidney** | [[Renal cysts]] | Multiple, often complex. |
| **Pancreas** | Pancreatic cysts | Very common; often asymptomatic. |
| **Pancreas** | Pancreatic neuroendocrine tumors | Less common than cysts; can be functional or non-functional. |
| **Reproductive (Men)** | Epididymal cystadenoma | Benign cysts in the epididymis. |
| **Reproductive (Women)** | Broad ligament cystadenoma | Benign cysts in the broad ligament. |
| **Inner Ear** | Endolymphatic sac tumor | Can cause [[hearing loss]], [[tinnitus]], and [[vertigo]]. |

> [!warning] Diagram Alert
> Flowchart of VHL manifestations branching from the central VHL gene mutation to the specific organs: Brain (Hemangioblastoma), Eye (Retinal Angioma), Adrenal (Pheochromocytoma), Kidney (RCC/Cysts), Pancreas (Cysts/NETs)

### Diagnosis
Diagnosis is established based on clinical criteria and genetic testing.

*   **Genetic Testing:** Detection of a germline mutation in the VHL gene. Recommended for all patients with a family history or clinical suspicion.
*   **Clinical Diagnosis:**
    *   **With Family History:** Presence of a single VHL-associated tumor (e.g., hemangioblastoma, pheochromocytoma, or renal cell carcinoma).
    *   **Without Family History:** Presence of two or more hemangioblastomas OR one hemangioblastoma plus a visceral tumor (e.g., pheochromocytoma).

### Screening and Surveillance Protocol
Because tumors develop over time, lifelong surveillance is mandatory for gene carriers.

*   **Annual:**
    *   Ophthalmoscopy (retinal angiomas).
    *   Measurement of [[blood pressure]].
    *   24-hour urine for fractionated metanephrines (for pheochromocytoma).
*   **Every 2–3 Years:**
    *   **MRI of the Brain and Spine** (for CNS lesions).
    *   **MRI or CT of the Abdomen** (for renal masses, pheochromocytoma, pancreatic lesions).

### Management
Treatment is multidisciplinary and focuses on organ preservation where possible.

*   **Adrenal (Pheochromocytoma):**
    *   **Pre-operative:** Alpha-blockade (e.g., [[phenoxybenzamine]]) followed by beta-blockade to prevent hypertensive crisis.
    *   **Surgery:** Laparoscopic adrenalectomy. In bilateral cases, **cortical-sparing adrenalectomy** (partial adrenalectomy) is preferred to prevent permanent [[adrenal insufficiency]] (Addisonian crisis) and the need for lifelong steroid replacement.
*   **Renal (Renal Cell Carcinoma):**
    *   Nephron-sparing surgery (partial nephrectomy) is preferred to preserve renal function, as tumors are often bilateral.
    *   Active surveillance for small tumors (<3 cm).
*   **CNS/Retinal:**
    *   Neurosurgical resection or stereotactic radiotherapy for CNS lesions.
    *   Laser photocoagulation or cryotherapy for retinal lesions.

### Mnemonic for VHL Manifestations
**HIPPEL**
*   **H**emangioblastomas (CNS/Retina)
*   **I**ncreased renal risk (RCC)
*   **P**heochromocytoma
*   **P**ancreatic cysts/tumors
*   **E**ye (Retinal angiomas)
*   **L**iver cysts (and kidney cysts)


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
