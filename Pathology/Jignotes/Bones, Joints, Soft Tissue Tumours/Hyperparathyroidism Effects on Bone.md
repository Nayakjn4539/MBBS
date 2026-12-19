---
status: pending
tags: []
subject: Pathology
topic: Bones, Joints, Soft Tissue Tumours
up: 950
---

# Hyperparathyroidism Effects on Bone

### Pathogenesis of Bone Lesions
[[Hyperparathyroidism]] is an endocrine disorder characterized by the excessive secretion of [[Parathyroid Hormone]] (PTH). The primary role of Parathyroid Hormone is to maintain calcium homeostasis. When present in excess, it profoundly alters the normal bone remodeling process.

1. **Overstimulation of Osteoclasts:** Excess Parathyroid Hormone stimulates [[osteoclasts]], leading to massive [[bone resorption]] and the release of calcium and phosphate into the bloodstream. 
2. **Compensatory Osteoblastic Activity:** In response to the rapid bone breakdown, there is a compensatory increase in osteoblastic activity attempting to form new bony trabeculae.
3. **Fibrosis and Cyst Formation:** The rapid turnover exhausts the normal marrow space, leading to the replacement of normal bone marrow by vascular fibrous tissue and the formation of cystic spaces.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of bone changes in hyperparathyroidism starting from excess PTH secretion to the development of osteitis fibrosa cystica and Brown tumours

### Major Skeletal Manifestations
The severe skeletal manifestations of Hyperparathyroidism are classically grouped under specific morphological terms. The progressive bone destruction presents in three distinct but overlapping forms:

#### 1. Osteitis Fibrosa Cystica (von Recklinghausen Disease of Bone)
*   **Definition:** The hallmark skeletal lesion of severe Hyperparathyroidism.
*   **Mechanism:** Generalized osteoclastic resorption of bone matrix and its replacement by loose connective tissue.
*   **Characteristics:** The bone cortex is grossly thinned out, and the marrow contains extensive fibrous tissue with focal areas of [[haemorrhage]] and cyst formation. 

#### 2. Brown Tumour of Hyperparathyroidism
*   **Definition:** A localized, non-neoplastic, tumour-like lesion of bone (a reparative giant cell granuloma).
*   **Composition:** Formed by aggregates of hyperactive osteoclasts, reactive multinucleate giant cells, and haemorrhagic debris.
*   **Colour:** The distinctive brown colour is due to the accumulation of haemosiderin from microhaemorrhages.
*   **Clinical Behavior:** May mimic a true bone neoplasm clinically and radiologically, but often regresses after the underlying hyperparathyroid state is treated (e.g., removal of a parathyroid adenoma).

#### 3. Subperiosteal Resorption
*   **Definition:** Active removal of bone at the subperiosteal and endosteal surfaces of the bone cortex.
*   **Locations:** Most frequently affects the radial surface of the phalanges (index and middle fingers) and causes the loss of the lamina dura around the roots of the teeth.

### Morphologic Features
The diagnosis of bone involvement in Hyperparathyroidism relies on distinctive gross and microscopic findings.

| Feature | Description |
| :--- | :--- |
| **Gross Appearance** | Thinning of the bone cortex, generalized bone rarefaction, localized lytic lesions (Brown Tumour), and visible cystic spaces. |
| **Microscopic Findings** | Moth-eaten appearance of bony trabeculae with scalloped edges known as Howship's lacunae. |
| **Cellular Infiltrate** | Abundant, bizarre osteoclasts actively resorbing bone, accompanied by prominent [[osteoblasts]] forming thin, poorly mineralized osteoid. |
| **Stroma** | Replacement of normal haematopoietic marrow by loose, vascular fibrocollagenous tissue containing haemosiderin-laden macrophages. |

### Clinical and Radiological Findings
*   **Symptoms:** Patients frequently present with deep bone pain, skeletal deformities, and a high susceptibility to pathologic fractures. This is classically remembered as the "Bones" in the clinical triad of "Bones, Stones, and Abdominal Groans."
*   **Radiography (X-Ray):** 
    *   Cortical bone is affected more severely than cancellous bone.
    *   Focal areas of erosion (subperiosteal resorption) along the phalanges.
    *   Widening of the Haversian systems, sometimes making the cortex mimic cancellous bone.
    *   Loss of the lamina dura (the dense bone surrounding the tooth socket).
    *   Radiolucent lytic lesions corresponding to Brown Tumour formations.
*   **Biochemistry:** Elevated serum Parathyroid Hormone, hypercalcaemia, hypophosphataemia, and elevated serum [[alkaline phosphatase]] (reflecting increased osteoblastic activity).

### Mnemonic for Bone Effects of Hyperparathyroidism
To easily remember the skeletal effects of excess PTH, use the mnemonic **"PTH"**:
*   **P** - **P**unched out/ **P**haraoh-like cysts (Osteitis fibrosa cystica) & **P**halangeal subperiosteal resorption
*   **T** - **T**hinning of cortex & **T**eeth issues (Loss of lamina dura)
*   **H** - **H**aemorrhagic Brown Tumour (loaded with haemosiderin)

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
