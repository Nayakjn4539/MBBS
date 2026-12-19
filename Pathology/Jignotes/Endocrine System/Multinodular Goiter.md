---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 868
---

# Multinodular Goiter

# Multinodular Goitre (Adenomatous Goitre)

Multinodular goitre is generally regarded as the end-stage of long-standing simple goitre and is characterized by the most extreme degree of tumour-like enlargement of the [[thyroid gland]] alongside a characteristic nodular pattern. 

### Pathogenesis and Evolution
*   **Cyclic Changes**: The condition evolves from repeated episodes of [[hyperplasia]] and involution within the thyroid gland.
*   **Clonal Expansion**: Normal thyroid cells exhibit heterogeneity in their replicative ability and their response to [[thyroid-stimulating hormone]] (TSH). Cells with a high-intrinsic growth potential replicate actively, leading to autonomous growth.
*   **Nodule Formation**: This autonomous replication leads to the formation of both polyclonal and monoclonal thyroid nodules.
*   **Physical Stress and Rupture**: Uneven follicular hyperplasia and irregular accumulation of colloid produce increased tension and stress within the gland. These stresses cause the rupture of follicles and [[blood vessels]], subsequently leading to haemorrhage, scarring, and calcification.

> [!warning] Diagram Alert
> Flowchart showing the evolution of a multinodular goitre from simple goitre via cycles of hyperplasia and involution

### Morphologic Features
#### Gross Morphology
The thyroid gland in multinodular goitre shows asymmetric and extreme enlargement, often weighing between 100 to 500 gm or more. The cut surface exhibits multinodularity with nodules separated by incomplete fibrous septa. 
If the enlarged gland grows downwards behind the sternum and clavicles, it is clinically termed an *intrathoracic goitre* or *plunging goitre*.

> **Mnemonic for the 5 Cardinal Macroscopic Features:** 
> **H**uge **N**odules **C**ause **C**ertain **S**cars
> *   **H**aemorrhages
> *   **N**odularity with poor encapsulation
> *   **C**ystic degeneration
> *   **C**alcification (focal)
> *   **S**carring (fibrous)

#### Microscopic Morphology
The histological appearance is highly heterogeneous, mirroring the gross morphological findings.
*   **Encapsulation**: The nodules exhibit partial or incomplete encapsulation (unlike the complete encapsulation seen in a follicular adenoma).
*   **Follicles**: The follicles vary greatly in size (from small to large), are lined by flat to high epithelium, and are abundantly filled with colloid. Some may show macropapillary formation.
*   **Stroma**: Extensive fibrous scarring is present along with foci of calcification.
*   **Haemorrhagic changes**: Areas of haemorrhage are frequent, often containing haemosiderin-laden macrophages and cholesterol crystals.
*   **Cystic Changes**: Distinct microcystic and macrocystic changes are visible.

### Clinical Features
*   **Euthyroid State**: The majority of patients are clinically euthyroid and present with an asymptomatic mass in the neck.
*   **Mass Effects**: Due to extreme enlargement, the gland exerts lateral pressure on midline structures resulting in:
    *   Airway obstruction and choking (compression of the [[trachea]]).
    *   [[Dysphagia]] (compression of the oesophagus).
    *   Venous congestion of the head (compression of the superior vena cava).
    *   Hoarseness (compression of the recurrent laryngeal nerve).
*   **Toxic Multinodular Goitre (Plummer's disease)**: Occurs in approximately 10% of cases when nodules develop thyroid autonomy and secrete excessive [[thyroid hormones]] independent of TSH stimulation, causing [[thyrotoxicosis]]. 
    *   Unlike [[Graves Disease|Graves' disease]], the[[Pathology/Jignotes/Endocrine System/Hyperthyroidism]]] in Plummer's disease lacks exophthalmos and dermatopathy. 
    *   On radioactive iodine uptake (RAIU) studies or CT scans, these hyperfunctioning areas appear as "hot nodules".

### Contrasting Features: Simple Goitre vs. Nodular Goitre

| Feature | Simple Goitre (Diffuse) | Nodular Goitre |
| :--- | :--- | :--- |
| **Nomenclature** | Simple goitre, hyperplastic goitre, nontoxic goitre | Multinodular goitre, adenomatous goitre |
| **Pathogenesis** | Hyperplasia-involution cycle | Repeated cycles of hyperplasia with growth and involution with fibrosis |
| **Composition** | Cellular-rich | Colloid-rich |
| **Gross Appearance** | Moderate, symmetric, diffuse enlargement; gelatinous and translucent brown | Nodular, asymmetric enlargement; haemorrhages, scarring, cystic change, calcification |
| **Microscopy** | *Hyperplastic phase*: papillary infoldings; *Involution stage*: large colloid-filled follicles with flat epithelium | Incomplete encapsulation, nodularity, variable-sized follicles, fibrous scarring, haemorrhages, calcification, cyst formation |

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
