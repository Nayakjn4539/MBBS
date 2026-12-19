---
status: pending
tags: []
subject: Pathology
topic: Cell Injury
up: 26
---

# Atrophy

### Definition of Atrophy
Atrophy is a form of cellular adaptation defined as the shrinkage in the size of a cell by the loss of cell substance. When a sufficient number of cells are involved, the entire tissue or organ diminishes in size or volume, becoming atrophic. It is important to note that although atrophic cells may have diminished function, they are not dead. However, prolonged or severe atrophy can eventually progress to cell death via [[apoptosis]].

### Pathogenesis and Mechanisms of Atrophy
The fundamental mechanism of atrophy involves an altered balance between protein synthesis and protein degradation within the cell. 

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of cellular atrophy including decreased protein synthesis, ubiquitin-proteasome pathway, and autophagy

The cellular shrinkage is brought about by three primary mechanisms:
1. **Decreased Protein Synthesis**: Reduced metabolic activity and decreased functional demand lead to a downregulation of cellular metabolism and a subsequent drop in protein synthesis.
2. **Increased Protein Degradation**: This is primarily mediated by the **[[ubiquitin-proteasome pathway]]**. Nutrient deficiency and disuse activate ubiquitin ligases, which attach the small peptide [[ubiquitin]] to targeted cellular proteins. These tagged proteins are then recognized and degraded by [[Waste Disposal)#Proteasomes|proteasomes]].
3. **Increased Autophagy**: In conditions of starvation, cells activate **[[autophagy]]** ("self-eating"). Intracellular organelles and cytosolic components are sequestered within autophagic vacuoles, which subsequently fuse with [[lysosomes]] for enzymatic digestion. 
   * *Note:* Some cell debris within these vacuoles resists digestion and persists as membrane-bound residual bodies. A classic example of this is the accumulation of lipofuscin (the "wear-and-tear" pigment).

### Etiological Classification
Atrophy can be broadly classified into physiological and pathological causes.

| Feature | Physiologic Atrophy | Pathologic Atrophy |
| :--- | :--- | :--- |
| **Definition** | Normal, expected reduction in tissue size during various stages of development or aging. | Abnormal reduction in cell/tissue size secondary to an underlying disease process or abnormal stimulus. |
| **Examples in Early Life** | Involution of the notochord and thyroglossal duct during fetal development. Involution of the [[thymus]] in early adulthood. | Premature atrophy due to congenital malformations or early life denervation. |
| **Examples in Adult Life** | Atrophy of the [[uterus]] and mammary glands following [[menopause]] due to loss of estrogen. | Muscle wasting due to immobilization (e.g., cast), or denervation atrophy. |
| **Aging (Senescence)** | Generalized senile atrophy of the brain and [[heart]] as a part of the normal aging process. | Accelerated senile atrophy due to progressive [[atherosclerosis]] reducing blood supply. |

### Causes of Pathologic Atrophy
*Mnemonic to easily remember the causes of Pathologic Atrophy:* **SPINDLE**

* **S - [[Starvation]] / Inadequate Nutrition:** Profound protein-calorie malnutrition, such as [[marasmus]], leads to the utilization of skeletal muscle proteins as a source of energy after adipose stores are depleted. This results in severe muscle wasting known as **cachexia**. Cachexia is also prominent in chronic inflammation and cancer due to overproduction of Tumor Necrosis Factor (TNF).
* **P - Pressure:** Tissue compression for variable lengths of time can cause ischemia and cellular shrinkage. An expanding benign tumor or [[aneurysm]] can cause progressive atrophy of surrounding healthy tissues.
* **I - Ischemia (Diminished Blood Supply):** A gradual decrease in blood supply (chronic ischemia) deprives tissues of oxygen and nutrients. A classic example is the senile atrophy of the brain associated with advanced atherosclerosis of the carotid arteries.
* **N - Neuropathy / Loss of Innervation:** Normal metabolism and function of skeletal muscle are strictly dependent on its nerve supply. Damage to the motor neurons (e.g., in [[poliomyelitis]] or spinal cord injuries) leads to rapid and severe **denervation atrophy** of the innervated muscle fibers.
* **D - Disuse (Decreased Workload):** When a limb is immobilized (e.g., a fractured bone enclosed in a plaster cast) or when a patient is subjected to prolonged bed rest, skeletal muscle rapidly decreases in size. This initial decrease is completely reversible once activity resumes.
* **L - Loss of Endocrine Stimulation:** Many tissues (e.g., breasts, reproductive organs) depend on endocrine stimulation for normal growth. The loss of [[estrogen]] after menopause causes marked physiologic/pathologic atrophy of the endometrium, vaginal epithelium, and breast tissue.
* **E - Elderly / Aging:** Often overlaps with physiologic changes and ischemia, leading to generalized volume loss in highly specialized tissues like the cerebral cortex and myocardium.

### Morphological Changes in Atrophy
When a tissue undergoes atrophy, it exhibits characteristic gross and microscopic alterations.

#### Gross Morphology
* **Size and Weight:** The affected organ or tissue is shrunken, smaller in size, and reduced in weight.
* **Consistency:** The tissue often becomes firmer. This is due to a relative increase in connective tissue as parenchymal cells are lost.
* **Color:** The organ may assume a distinct brownish discoloration. This is particularly notable in the heart and liver of elderly patients, a condition referred to as **brown atrophy**.

#### Microscopic Features
* **Cell Size:** The individual parenchymal cells are visibly smaller.
* **Cytoplasmic Organelles:** There is a reduction in the number of organelles (e.g., fewer [[mitochondria]], reduced [[endoplasmic reticulum]], and fewer myofilaments).
* **Pigment Accumulation:** Increased presence of golden-brown lipofuscin granules within the cytoplasm, primarily clustered around the nucleus.
* **Interstitial Tissue:** Often, there is a relative or absolute increase in fibrous tissue and adipose tissue replacing the lost parenchymal mass (replacement [[fibrosis]]).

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
