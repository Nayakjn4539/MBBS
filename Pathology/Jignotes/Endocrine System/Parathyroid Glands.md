---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 876
---

# Parathyroid Glands

### Normal Structure and Histology

The parathyroid glands are yellow-brown, ovoid, encapsulated structures, with each normally weighing approximately 35–40 mg. Microscopically, they are composed of solid sheets and cords of parenchymal cells interspersed with a variable amount of stromal fat. The functional parenchyma contains three distinct cell types:

*   **[[Chief cells]]:** These are the most numerous cells and are responsible for synthesizing and secreting [[parathyroid hormone]] (PTH). Morphologically, they are polygonal with small, centrally placed nuclei. 
*   **[[Oxyphil cells]]:** These cells typically appear at the onset of puberty, are larger than chief cells, contain abundant eosinophilic cytoplasm, and have no currently known specific function.
*   **Water-clear cells:** Found interspersed in varying proportions, these cells contain sparse secretory granules but possess the potential to secrete parathyroid hormone.

### Physiology of Parathyroid Hormone (PTH)

The major physiological role of parathyroid hormone, working in conjunction with [[calcitonin]] and [[vitamin D]], is to strictly regulate serum calcium and [[phosphate]] levels. The secretory activity of the gland is controlled by the levels of free ionized [[calcium]] in the bloodstream via a direct negative feedback mechanism; low calcium stimulates PTH release. 

**Major Metabolic Functions of PTH:**
1.  Activates [[osteoclasts]], thereby mobilizing calcium and phosphate from bone into the blood.
2.  Increases direct renal tubular reabsorption of calcium to conserve free calcium.
3.  Increases the conversion of vitamin D to its active form within the kidneys.
4.  Increases urinary phosphate excretion, which subsequently lowers the serum phosphate levels.
5.  Enhances gastrointestinal calcium absorption.

> [!warning] Diagram Alert
> flowchart showing the negative feedback loop of serum calcium levels and parathyroid hormone secretion

---

### Hyperparathyroidism

[[Hyperparathyroidism]] is classified into distinct categories based on its underlying pathophysiology. 

#### 1. Primary Hyperparathyroidism
This is one of the most common endocrine disorders and is characterized by the autonomous, spontaneous overproduction of PTH leading to [[hypercalcemia]]. It is primarily a disease of adults, with a female-to-male ratio ranging from 3:1 to 5:1.

**Etiology:**
*   **Parathyroid adenoma:** Accounts for 75–85% of cases and can be sporadic or familial.
*   **Primary hyperplasia:** Accounts for 10–15% of cases.
*   **[[Parathyroid Gland - Surgical procedures of parathyroid gland and complications#Parathyroid Carcinoma|Parathyroid carcinoma]]:** Accounts for 5–10% of cases.

**Genetic Associations:**
While most cases are sporadic, less than 5% are associated with familial genetic syndromes. 
*   **[[Multiple Endocrine Neoplasia type 1]] (MEN-1 or Wermer syndrome):** Inactivation of a tumor suppressor gene located on chromosome 11q13.
*   **Multiple Endocrine Neoplasia type 2A (MEN-2A):** Caused by mutations in the tyrosine kinase receptor RET on chromosome 10q.
*   **Familial hypocalciuric hypercalcemia (FHH):** An autosomal dominant disorder featuring decreased sensitivity to extracellular calcium due to mutations in the calcium-sensing receptor gene (CASR) on chromosome 3q.
*   *Note on Sporadic Cases:* Sporadic adenomas are typically monoclonal and are often linked to genetic defects involving PRAD1 (Parathyroid adenomatosis gene 1) or sporadic MEN-1 mutations.

#### 2. Secondary Hyperparathyroidism
Secondary hyperparathyroidism arises as a compensatory overproduction of PTH caused by a prolonged state of [[hypocalcemia]], most classically seen in [[chronic renal failure]].

#### Pathological Features of Parathyroid Lesions

| Feature | Parathyroid Adenoma | Parathyroid Hyperplasia | Parathyroid Carcinoma |
| :--- | :--- | :--- | :--- |
| **Gross Morphology** | Solitary, well-circumscribed, soft tan-reddish brown, delicate capsule; often weighs 0.5–5.0 g. | Classically involves all four glands, though asymmetric sparing can occur. | Irregular in shape, highly adherent to and locally invading adjacent tissues. |
| **Microscopy** | Predominantly uniform chief cells with small central nuclei; rim of normal parathyroid parenchyma/fat seen externally. | Diffuse or multinodular pattern; most commonly features chief cell hyperplasia. | Well-differentiated cells, but marked by local tissue invasion and potential distant metastases. |

#### Clinical Manifestations
Most patients are asymptomatic but demonstrate deranged biochemical findings including elevated serum calcium, elevated PTH levels, and increased urinary excretion of both calcium and phosphate. In symptomatic patients, the clinical manifestations result from prolonged hypercalcemia.

> **Mnemonic for Hypercalcemia Symptoms:**
> * **Stones:** Nephrolithiasis (kidney stones), obstructive uropathy, and chronic renal insufficiency.
> * **Bones:** Bone pain, fractures, [[osteoporosis]], and osteitis fibrosa cystica.
> * **Abdominal Groans:** GIT disturbances such as nausea, constipation, [[peptic ulcers]], [[Acute Pancreatitis|pancreatitis]], and gallstones.
> * **Psychiatric Overtones:** CNS alterations including depression, lethargy, and seizures.

---

### Hypoparathyroidism & Pseudohypoparathyroidism

#### Hypoparathyroidism
Characterized by an absolute deficit of PTH leading to systemic hypocalcemia.

**Causes:**
*   Autoimmune damage to the parathyroid glands.
*   Surgical excision (iatrogenic, often occurring inadvertently during thyroidectomy).
*   [[DiGeorge syndrome]] (congenital absence).

**Clinical Features:**
Symptoms are secondary to low serum calcium and increased neuromuscular irritability:
*   Numbness and tingling, classically in a circumoral distribution.
*   Muscle spasms resulting in tetany.
*   **Trousseau sign:** Carpal spasm elicited by inflating a blood pressure cuff above systolic pressure.
*   **Chvostek sign:** Facial muscle twitching elicited by tapping on the facial nerve anterior to the ear.

#### Pseudohypoparathyroidism
This is a rare condition caused by end-organ resistance to PTH rather than an absolute deficiency. 
*   **Laboratory Profile:** Patients exhibit hypocalcemia despite having elevated PTH levels.
*   **Unique Features:** The autosomal dominant form of this disease is phenotypically associated with short stature and characteristically short 4th and 5th digits.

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
