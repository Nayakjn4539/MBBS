---
status: pending
tags: []
subject: Anatomy
topic: Thorax
up: 470
---

# Thymus

### Gross Anatomy of the Thymus

The thymus is an encapsulated, primary lymphoid organ situated predominantly in the [[anterior mediastinum]] and [[superior mediastinum]].

*   **Morphology:** It is typically a bilobed structure consisting of two pyramidal lobes of unequal size connected by areolar tissue. Variations exist; it can also present as single, tri-lobed, or X-shaped.
*   **Arterial Supply:** Primarily supplied by mediastinal branches of the [[internal thoracic artery]]. 

**Relations of the Thymus**
| Aspect | Related Structures |
| :--- | :--- |
| **Superior** | May extend upward into the neck to reach the inferior poles of the [[thyroid gland]], connected by the thyrothymic ligament. |
| **Inferior** | Extends down to the 4th costal cartilage; lies between the [[ascending aorta]] and the right lung. |
| **Anterior** | Sternohyoid muscle, sternothyroid muscle, superficial layer of deep cervical fascia, manubrium, internal thoracic vessels, and upper three costal cartilages. |
| **Posterior** | Vessels of the superior mediastinum (e.g., left brachiocephalic vein, inferior thyroid veins), superior thoracic [[trachea]], and [[fibrous pericardium]] covering the right atrium and ventricle. |
| **Lateral** | Mediastinal parietal pleurae and phrenic nerves. |

### Microscopic Anatomy (Histology)

The thymus possesses a distinctive histological architecture lacking lymphatic nodules (in a healthy state) and afferent lymphatic vessels. 

*   **Capsule and Trabeculae:** The gland is enclosed by a thin connective tissue capsule that sends trabeculae (septa) into the parenchyma, dividing the gland into numerous incomplete thymic lobules (0.5–2.0 mm in diameter). Blood vessels and efferent lymphatics pass via these septa.
*   **Cortex:** A dark-staining, highly basophilic outer zone. It is densely packed with developing [[T lymphocytes]] (thymocytes) and contains [[macrophages]] responsible for phagocytosing degenerating lymphocytes. 
*   **Medulla:** A lighter-staining inner zone. Because the septa do not completely partition the gland, there is medullary continuity between neighboring lobules. It contains fewer lymphocytes and is rich in epithelioreticular cells.

> [!warning] Diagram Alert
> Histological section of a thymic lobule showing the dark outer cortex, the pale continuous inner medulla, and concentric Hassall's corpuscles

#### Hassall’s Corpuscles (Thymic Corpuscles)
*   **Structure:** Unique, oval structures found exclusively in the thymic medulla.
*   **Composition:** Formed by concentric whorls or aggregations of flattened epithelial reticular cells (Type VI) that undergo degeneration and contain pink hyalinized material.

### Epithelioreticular Cells (Nurse Cells)

Derived from the third pharyngeal pouch, these cells form a supportive meshwork (syncytium) rather than a true connective tissue stroma. They act as "nurse cells" by providing the necessary microenvironment for the maturation and education of [[T cells]]. There are six distinct types:

1.  **Type I (Cortex):** Lines the capsule, trabeculae, and blood vessels to form the blood-thymic barrier using occluding junctions.
2.  **Type II (Cortex):** Creates isolated compartments for developing T cells and participates in their education.
3.  **Type III (Cortex):** Located at the boundary of the cortex and medulla, creating a functional barrier.
4.  **Type IV (Medulla):** Located adjacent to Type III cells, contributing to the corticomedullary junction.
5.  **Type V (Medulla):** Forms the general cellular framework of the thymic medulla.
6.  **Type VI (Medulla):** Forms the concentric layers of Hassall's corpuscles. They secrete IL-4 and IL-6 (critical for thymocyte maturation) and produce hormones like [[thymosin]] and thymopoietin.

### The Blood-Thymic Barrier

This physiological barrier restricts circulating antigens from entering the thymic cortex, isolating developing T cells to prevent premature activation or autoimmune conditioning. 
**Components:**
1.  Capillary endothelium equipped with tight junctions, a continuous basal lamina, and pericytes.
2.  Perivascular connective tissue housing resident macrophages to intercept escaped antigens.
3.  Type I epithelioreticular cells joined by occluding junctions.

### Embryology and Age-Related Changes

*   **Development:** The thymus arises bilaterally from the endoderm of the third pharyngeal pouch, alongside the inferior parathyroid glands. These primordia lose their pharyngeal connections, migrate caudally down the neck, and fuse in the superior mediastinum. 
*   *Mnemonic for 3rd Pouch Derivatives:* **T**hird Pouch = **T**hymus & **T**he Inferior Parathyroids.
*   **Thymic Involution:** The thymus is fully developed at birth and continues to grow until puberty. Thereafter, it undergoes progressive physiological atrophy, shrinking in size, with its functional parenchyma largely replaced by [[adipose tissue]] (fibrofatty infiltration) in adults.

### Clinical Anatomy & Pathology

*   **[[Myasthenia Gravis]]:** An autoimmune neuromuscular disorder caused by autoantibodies attacking [[acetylcholine receptors]]. It is heavily associated with thymic abnormalities—specifically [[thymoma]] (epithelial tumors) and thymic follicular hyperplasia (the abnormal appearance of B cell germinal centers within the thymus). The primary surgical treatment is thymectomy.
*   **[[DiGeorge Syndrome]] (22q11.2 Deletion Syndrome):** Results from the failure of the 3rd and 4th pharyngeal pouches to differentiate. It is characterized by the congenital absence of the thymus and [[parathyroid glands]]. Patients present with tetany (hypocalcemia) and a profound lack of cell-mediated immunity due to the absence of mature T lymphocytes, often leading to fatal infections early in life.
*   **Mediastinal Syndrome:** Because of the rigid confines of the superior mediastinum, a thymoma or hypertrophied thymus can compress adjacent structures.
    *   *Trachea compression:* Cough and dyspnea.
    *   *Esophagus compression:* Dysphagia.
    *   *Great veins compression (e.g., brachiocephalic vein, [[superior vena cava]]):* Venous engorgement of the head and neck, resulting in cyanosis.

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
