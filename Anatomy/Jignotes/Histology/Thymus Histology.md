---
status: pending
tags: []
subject: Anatomy
topic: Histology
up: 91
---

# Thymus Histology

### General Architecture and Embryology

The [[thymus]] is a primary lymphoid organ located in the anterior part of the superior mediastinum. It is unique among lymphoid organs because its structural framework is predominantly epithelial rather than reticular.

*   **Embryological Origin:** Develops primarily from the endoderm of the third pharyngeal pouch. The surrounding mesoderm contributes the connective tissue capsule and the migrating thymocytes.
*   **Thymic Involution:** The gland continues to grow from birth until puberty. After puberty, it undergoes gradual physiological atrophy, wherein the functional lymphoid tissue is progressively replaced by [[adipose tissue]] and fibrofatty tissue. 
*   **Capsule and Septa:** The organ is enclosed by a thin connective tissue capsule. Connective tissue trabeculae (septa) extend inward from the capsule, dividing the parenchyma into numerous incomplete thymic lobules (0.5–2.0 mm in diameter).
*   **Medullary Continuity:** Because the trabeculae do not completely traverse the gland, the central medulla remains continuous between adjacent thymic lobules.

> [!warning] Diagram Alert
> low magnification histology of thymus showing connective tissue capsule, trabeculae, incomplete thymic lobules with dark outer cortex and continuous light inner medulla

### Zonal Histology: Cortex vs. Medulla

The parenchyma of each thymic lobule is distinctly divided into a dark-staining outer zone and a light-staining inner zone. Unlike lymph nodes, the thymus does **not** contain lymphatic nodules or B cell follicles under normal physiological conditions.

| Feature | Thymic Cortex | Thymic Medulla |
| :--- | :--- | :--- |
| **Staining (H&E)** | Darkly stained (basophilic) | Lightly stained (eosinophilic) |
| **Cell Density** | Densely packed with immature [[T lymphocytes]] (thymocytes) | Less densely packed with mature T lymphocytes |
| **Epithelial Cells** | Contains Type I, II, and III epithelioreticular cells | Contains Type IV, V, and VI epithelioreticular cells |
| **Unique Structures**| Houses the blood-thymic barrier | Contains Hassall's corpuscles |
| **Function** | Site of T cell differentiation and positive selection | Site of T cell maturation, negative selection, and exit into systemic circulation |

> **Mnemonic:** **C**ortex is **C**rowded (darkly stained, densely packed), while **M**edulla has **M**ore room and **M**ysterious **M**asses (Hassall's corpuscles).

#### The Thymic Cortex
The thymic cortex is the highly cellular, basophilic peripheral zone. It is heavily populated by proliferating, immature thymocytes supported by a specialized cellular meshwork. [[Macrophages]] are also present in the cortex to phagocytose T lymphocytes that fail the maturation process and undergo apoptosis. 

#### The Thymic Medulla and Hassall's Corpuscles
The thymic medulla is the lighter, inner zone containing fewer [[lymphocytes]] and a higher proportion of epithelioreticular cells. The most distinct histological hallmark of the medulla is the presence of Hassall's corpuscles (or thymic corpuscles).

*   **Structure:** Hassall's corpuscles are rounded or oval structures consisting of an eosinophilic, hyaline central mass surrounded by concentrically arranged (whorled) flattened epithelioreticular cells (Type VI).
*   **Function:** They represent degenerating epithelioreticular cells and their number increases with age. They produce [[thymosin]] and thymopoietin and secrete interleukins (IL-4 and IL-6) which play a critical role in thymocyte maturation.

> [!warning] Diagram Alert
> high magnification of thymic medulla highlighting the concentric, whorled appearance of a Hassall's corpuscle surrounded by mature lymphocytes

### Epithelioreticular Cells (Nurse Cells)

Instead of the reticular connective tissue seen in other lymphoid organs, the thymus relies on epithelioreticular cells (derived from the third pharyngeal pouch) to form a supporting meshwork. These are often referred to as nurse cells because they provide the necessary microenvironment for the differentiation of [[T cells]]. 

There are six types of these cells distributed across the cortex and medulla:
1.  **Type I:** Line the capsule, trabeculae, and blood vessels. Joined by occluding junctions, they isolate developing lymphocytes and form the blood-thymic barrier.
2.  **Type II:** Stellate cells that create isolated compartments for developing T cells and participate in "educating" them.
3.  **Type III:** Form a functional barrier between the cortex and medulla.
4.  **Type IV:** Located adjacent to Type III cells, helping to form the corticomedullary junction.
5.  **Type V:** Form the general cellular framework within the thymic medulla.
6.  **Type VI:** Form the concentric layers of the Hassall's corpuscles and secrete cytokines for thymocyte maturation.

### The Blood-Thymic Barrier

The blood-thymic barrier is a highly selective physiological barrier located exclusively in the thymic cortex. Its primary function is to isolate developing, immature T cells from circulating blood antigens, preventing premature activation or immune tolerance disruption. 

**Components of the Barrier (from capillary lumen outward):**
1.  **Continuous Capillary Endothelium:** Features highly impermeable occluding (tight) junctions and a continuous basal lamina with occasional pericytes.
2.  **Perivascular Connective Tissue:** A small space containing tissue macrophages capable of phagocytosing any antigenic material that escapes the capillaries.
3.  **Type I Epithelioreticular Cells:** These cells, along with their continuous basal lamina, wrap completely around the perivascular space, forming the outermost seal.

### Clinical Pathology and Applied Histology

*   **[[Myasthenia Gravis]]:** A rare autoimmune disorder frequently associated with thymic follicular hyperplasia or a [[thymoma]] (a tumor of the epithelioreticular cells). In the hyperplastic state, abnormal B cell germinal centers appear within the thymus. Autoantibodies are produced that destroy cholinergic receptors at the neuromuscular junction, leading to progressive muscle weakness (e.g., ptosis, diplopia, dysarthria).
*   **[[DiGeorge Syndrome]]:** A congenital immunodeficiency caused by a 22q11.2 chromosomal deletion. It results in the failure of the third pharyngeal pouch and fourth pharyngeal pouch to develop, leading to the complete absence or severe hypoplasia of the thymus and [[parathyroid glands]]. Patients present with profound depletion of T lymphocytes, lacking cell-mediated immunity, and suffer from hypocalcemic tetany due to missing parathyroid tissue.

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
