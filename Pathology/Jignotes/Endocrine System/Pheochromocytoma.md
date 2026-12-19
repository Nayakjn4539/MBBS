---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 901
---

# Pheochromocytoma

### Definition and Origin
A pheochromocytoma (meaning "dusky brown tumour") is a relatively uncommon, usually benign neoplasm arising from the chromaffin cells (pheochromocytes) of the [[adrenal medulla]]. The tumour cells are neuroendocrine in origin and actively synthesize and secrete [[catecholamines]] (specifically epinephrine and norepinephrine). Tumours of this identical cell type that arise outside of the adrenal gland in extra-adrenal paraganglia are termed paragangliomas.

### The "Rule of 10s"
Pheochromocytomas are historically characterized by the **"Rule of 10s"**, which is a highly tested and easy-to-remember epidemiological concept:
*   **10% are bilateral** (involving both adrenal glands).
*   **10% are familial** (associated with specific genetic syndromes).
*   **10% are malignant** (with tendency for osseous metastases).
*   **10% are extra-adrenal** (found in locations like the bladder wall or the organ of Zuckerkandl at the inferior mesenteric artery root).
*   **10% occur in children**.

### Genetic Associations
While most cases are sporadic, pheochromocytomas have a strong association with several well-known familial syndromes linked to specific germline mutations. 

| Genetic Syndrome | Associated Gene Mutation | Other Associated Neoplasms / Clinical Features |
| :--- | :--- | :--- |
| **MEN IIA (Sipple syndrome)** | *RET* | Medullary thyroid carcinoma, Parathyroid adenomas/hyperplasia |
| **MEN IIB** | *RET* | Medullary thyroid carcinoma, Mucosal neuromas, Marfanoid habitus |
| **[[von Hippel-Lindau syndrome]]** | *VHL* | Clear cell renal cell carcinoma, Cerebellar haemangioblastoma |
| **[[Neurofibromatosis type 1]]** | *NF1* | Neurofibromas, Optic nerve gliomas, Café-au-lait spots |

*Note: Additional mutations can involve the succinate dehydrogenase complex subunits (SDHB, SDHC, SDHD) leading to familial paraganglioma syndromes*.

### Clinical Features
The clinical presentation is dominated by the sudden, excessive release of catecholamines into the bloodstream, which causes surgically correctable [[Systemic hypertension|hypertension]]. 

**Mnemonic to remember the classic presentation: The 5 P's of Pheochromocytoma**
*   **P**ressure (episodic or sustained hypertension)
*   **P**ain (sudden, severe headache)
*   **P**erspiration (profuse sweating)
*   **P**alpitations (tachycardia)
*   **P**allor 

*Complications:* A sudden massive surge of catecholamines can lead to disastrous cardiovascular and neurological events such as [[Heart failure|congestive heart failure]], [[Myocardial Infarction)\|myocardial infarction]], pulmonary oedema, cerebral haemorrhage, and sudden death. 

### Laboratory Diagnosis
Biochemical tests are aimed at detecting the overproduction of catecholamines and their metabolic breakdown products:
*   Elevated serum metanephrines and catecholamines.
*   Markedly increased 24-hour urinary excretion of free catecholamines and their major metabolites, particularly vanillylmandelic acid (VMA) and metanephrines.

### Morphological Features
#### Macroscopic (Gross) Pathology
*   The tumour forms a soft, spherical mass that is well-demarcated from the adjacent normal adrenal gland.
*   The cut surface is typically grey to dusky brown, frequently exhibiting areas of haemorrhage, necrosis, calcification, and cystic change.
*   *Diagnostic feature:* When the fresh tumour tissue is immersed in a dichromate fixative, it turns dark brown-black. This occurs due to the rapid oxidation of stored catecholamines, giving rise to the name "chromaffin tumour".

#### Microscopic (Histopathology)
*   **Zellballen pattern:** The most defining histological feature. Tumour cells are characteristically arranged in small, well-defined nests or alveoli called Zellballen, which are separated by an abundant, rich fibrovascular stroma.
*   The tumour cells are large, polyhedral, and pleomorphic with abundant granular amphophilic or basophilic cytoplasm.
*   Nuclei appear vesicular and display a distinct "salt and pepper chromatin" characteristic of neuroendocrine tumours.

> [!warning] Diagram Alert
> microscopic structure of pheochromocytoma demonstrating zellballen pattern of cell nests surrounded by a fibrovascular network

#### Electron Microscopy & Immunohistochemistry
*   **Electron Microscopy:** Reveals dense core neurosecretory granules inside the tumour cells.
*   **Tumour Markers (IHC):** As neuroendocrine tumours, they stain strongly positive for neuron-specific enolase (NSE), chromogranin, and synaptophysin.

### Treatment and Management
*   **Surgery:** Complete surgical excision of the tumour is the definitive treatment.
*   **Preoperative Management:** Manipulation of the tumour during surgery can trigger a massive release of catecholamines into the bloodstream. To prevent a lethal hypertensive crisis, patients must be pre-treated with [[phenoxybenzamine]] (an irreversible alpha-blocker) perioperatively.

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
