---
status: pending
tags: []
subject: Physiology
topic: Parathyroid Gland, Calcitonin And Vitamin D
up: 966
---
# Hyperparathyroidism

### Definition and Classification
Hyperparathyroidism refers to the excessive secretion of [[parathyroid hormone]] (PTH) by the [[parathyroid glands]]. It is broadly divided into two main clinical categories:
1. **Primary hyperparathyroidism**
2. **[[Secondary hyperparathyroidism]]**

### Primary Hyperparathyroidism
This condition arises from an intrinsic abnormality within the parathyroid glands, resulting in the unregulated overproduction of PTH.

#### Etiology
* Most frequently caused by a single **parathyroid adenoma** confined to one of the glands.
* Can occur as a manifestation of **multiple endocrine neoplasia (MEN) syndrome**, most commonly **MEN type 1**.

#### Pathophysiology & Laboratory Findings
Excessive PTH secretion drives multiple systemic effects, primarily targeting the bones, intestines, and kidneys:
* Increased [[bone resorption]] releasing [[calcium]] and [[phosphate]] into the blood.
* Increased gastrointestinal calcium absorption (mediated by 1,25-dihydroxyvitamin D).
* Increased renal calcium reabsorption and increased renal phosphate clearance.

**Key Laboratory Findings:**
* **[[Hypercalcemia]]** (elevated serum calcium)
* **[[Hypophosphatemia]]** (low serum phosphate)
* **Hypercalciuria** (high urinary calcium excretion, which occurs because the massive filtered load of calcium eventually exceeds the tubular reabsorptive capacity)
* **Phosphaturia** (increased urinary phosphate)

#### Clinical Features
Many patients remain asymptomatic and are diagnosed incidentally via routine blood chemistry screening. When symptomatic, the clinical presentation is linked to the effects of high PTH and calcium:
* **Bone Manifestations:**
  * Extensive demineralization of bone.
  * **Osteitis fibrosa cystica**: A severe bone disease where rapid osteoclastic absorption outstrips osteoblastic deposition. Radiographs reveal large punched-out cystic areas filled with osteoclasts, known as **giant cell osteoclast tumors**.
  * Increased susceptibility to pathologic fractures from minor trauma.
* **Renal Manifestations:**
  * Formation of kidney stones (**nephrolithiasis**), typically composed of calcium phosphate.
* **Neurological and Psychological Manifestations:**
  * Lethargy, fatigue, and mental confusion.
  * Psychiatric disorders, notably depression.
  * Severe hypercalcemia (>15 mg/dL) can rapidly progress to [[coma]].

> **Mnemonic:** The classic clinical presentation of primary hyperparathyroidism and hypercalcemia can be easily remembered as: **"Stones, Bones, Groans, and Psychiatric Overtones"**
> * **Stones:** Kidney stones (nephrolithiasis)
> * **Bones:** Bone demineralization, osteitis fibrosa cystica, and fractures
> * **Groans:** Lethargy, fatigue, and general malaise
> * **Psychiatric Overtones:** Depression, mental confusion, and coma

#### Treatment
* **Subtotal parathyroidectomy** (surgical removal of the hyperfunctioning parathyroid tissue) is the definitive treatment, generally reserved for patients who develop life-threatening complications or severe symptoms related to hypercalcemia.

---

### Secondary Hyperparathyroidism
This condition represents a physiological, compensatory response of the parathyroid glands to a chronic hypocalcemic state originating from outside the parathyroid tissue.

#### Etiology
* **[[Chronic kidney disease]]** (most common underlying cause).
* **[[Rickets]]** or severe [[Osteomalacia and Rickets|vitamin D deficiency]].

#### Pathophysiology
* In [[chronic renal failure]], the diseased kidneys lose the ability to synthesize active [[vitamin D]] (**[[1,25-dihydroxycholecalciferol]]** or **[[Vitamins (Fat Soluble - A, D, E, K)|calcitriol]]**).
* The kidneys also fail to excrete phosphate, leading to systemic phosphate retention and [[hyperphosphatemia]].
* The excess circulating phosphate complexes with serum calcium, effectively lowering the ionized calcium concentration.
* The resulting chronic [[hypocalcemia]] provides relentless stimulation to the parathyroid glands, inducing massive **parathyroid hypertrophy** and secondary hypersecretion of PTH.

#### Clinical Features
* **[[Renal osteodystrophy]]**: Chronically elevated PTH causes relentless bone resorption with subsequent replacement of bone by fibrous tissue, leaving bones highly susceptible to fractures.
* **Metastatic calcifications**: Elevated products of calcium and phosphate lead to their precipitation in arteries, soft tissues, and viscera.
* Deposition of calcium phosphate complexes in the heart can directly cause **myocardial failure**.

#### Treatment
* Dietary restriction of phosphate.
* Administration of a **phosphate binder** with meals to form insoluble phosphate salts in the gastrointestinal tract, rendering dietary phosphate unavailable for absorption.
* Supplementation with oral **calcium** and active vitamin D (**calcitriol**) to help restore plasma calcium levels and subsequently suppress PTH secretion.

---

### Genetic Mutations Affecting the Calcium-Sensing Receptor (CASR)
Mutations in the **calcium-sensing receptor (CASR)** gene alter the feedback inhibition of PTH secretion:
* **Familial benign hypocalciuric hypercalcemia**: Caused by heterozygous *inactivating* mutations of the CASR. The parathyroid glands exhibit reduced sensitivity to calcium, leading to a chronic, moderate elevation in plasma calcium without suppressing PTH (which remains normal or elevated).
* **Neonatal severe primary hyperparathyroidism**: Occurs in children who are *homozygous* for the inactivating CASR mutations.
* **Familial hypercalciuric hypocalcemia**: Caused by *gain-of-function* mutations in the CASR, resulting in increased receptor sensitivity and inappropriate suppression of PTH even at lower-than-normal serum calcium levels.

> [!warning] Diagram Alert
> Flowchart illustrating the pathophysiological mechanisms of primary versus secondary hyperparathyroidism, including the resulting serum calcium and phosphate alterations and feedback loops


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
