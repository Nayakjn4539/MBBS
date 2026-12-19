---
status: pending
tags: []
subject: Physiology
topic: Physiology Of Bone
up: 953
---

# Rickets

### Definition
Rickets is a disease of childhood characterized by abnormal and impaired bone mineralization and growth of long bones. It occurs primarily due to a low serum [[calcium]] $\times$ [[phosphate]] product, which compromises the calcification of newly formed [[osteoid]]. The adult equivalent of this condition is known as [[osteomalacia]].

### Pathophysiology
The core mechanism behind the development of rickets involves a disruption in the body's normal [[calcium homeostasis]] and phosphate metabolism:
1. **Initial Deficit:** A deficiency in [[Vitamin D]] decreases the gastrointestinal absorption of calcium ($Ca^{2+}$) and phosphate ($P_i$).
2. **Hormonal Compensation:** The resulting drop in serum $[Ca^{2+}]$ triggers an increase in [[parathyroid hormone]] (PTH) gene expression and secretion (secondary [[hyperparathyroidism]]).
3. **Bone and Kidney Response:** Elevated PTH levels mobilize $Ca^{2+}$ from the bones and kidneys to maintain blood calcium levels. However, PTH concurrently promotes the renal excretion of phosphate, leading to [[hypophosphatemia]].
4. **Mineralization Failure:** The combination of low or borderline calcium and low phosphate produces a low serum $Ca^{2+} \times P_i$ product. Because this mineral product is inadequate, the proper mineralization of the growing bone matrix is severely impaired.

### Etiology (Causes)
* **Nutritional Deficiencies:** Inadequate dietary intake and absorption of calcium, phosphate, and Vitamin D.
* **Genetic and Hormone-Resistant Disorders:**
  * **Autosomal dominant hypophosphatemic rickets (ADHR):** Caused by a mutation in the FGF23 peptide that prevents its cleavage and inactivation, leading to an overproduction of FGF23 and subsequent profound renal phosphate wasting.
  * **X-linked hypophosphatemic rickets (XLHR):** Caused by a mutation in the PHEX gene, which also leads to the ectopic overproduction of FGF23.
  * **Type I vitamin D-resistant rickets** and **Type II vitamin D-resistant rickets** (defects in Vitamin D synthesis or receptor responsiveness).

### Clinical Features
Because the bones of children are actively growing, the impaired mineralization manifests with highly characteristic skeletal deformities:
* **Skeletal Deformities:**
  * Bowing of the legs (knock-knees) due to weight-bearing on soft bones.
  * Frontal bossing (prominent, protruding forehead).
  * Rachitic rosary: Prominence and beading of the costochondral junctions along the rib cage.
  * Harrison sulcus: A horizontal groove along the lower border of the thorax corresponding to the diaphragmatic attachment.
  * Widening and deformities of the wrists and ankles.
* **Systemic and Biochemical Signs:**
  * [[Hypocalcemia]] and hypophosphatemia.
  * Elevated [[alkaline phosphatase]] levels.
  * Hypotonia and proximal [[Muscular Dystrophy|myopathy]] (muscle weakness).

> **Mnemonic for Rickets Clinical Features:**
> **RICKETS**
> **R**achitic rosary 
> **I**mpaired bone mineralization
> **C**alcium and Vitamin D deficiency
> **K**nock-knees (bowing of legs)
> **E**nlarged wrists and ankles
> **T**one decreased (Hypotonia/myopathy)
> **S**ulcus (Harrison's sulcus)

### Treatment and Prevention
* **Dietary Supplementation:** Administration of therapeutic doses of Vitamin D alongside dietary supplementation of calcium and phosphate.
* **Public Health Measures:** Routine supplementation of commercial milk with Vitamin D has successfully and drastically reduced the incidence of nutritional rickets in developed countries.
* **Surgical Intervention:** In children with severe, irreversible bone deformities (like extreme leg bowing), corrective orthopedic surgery may be necessary once the active disease is medically managed.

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
