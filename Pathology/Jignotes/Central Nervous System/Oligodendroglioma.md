---
status: pending
tags: []
subject: Pathology
topic: Central Nervous System
up: 1069
---

# Oligodendroglioma

### General Overview
Oligodendroglioma is a type of primary central nervous system tumour derived from oligodendrocytes or their precursor cells. It is an uncommon glioma, accounting for approximately 5-10% of all glial tumours. It can develop in isolation or occasionally be mixed with other glial cells. 

### Epidemiology and Clinical Presentation
*   **Age of Onset:** Commonly presents in adults during the 3rd to 5th decades of life. It is less frequent in children.
*   **Growth Rate:** Typically a slow-growing neoplasm that may be present for years before causing symptoms. 
*   **Clinical Features:** Patients most frequently present with [[seizures]] due to cortical irritation. Other symptoms depend on the specific location and mass effect of the tumour.

### Anatomic Location and Imaging
*   **Most Common Site:** The cerebral white matter of the cerebral hemispheres, predominantly involving the frontal lobes.
*   **Paediatric Site:** In children, the [[thalamus]] is a frequent location.
*   **Radiological Findings:** X-ray and CT scans characteristically reveal a well-defined intracranial mass containing numerous small foci of calcification.

### Gross Pathology
*   **Appearance:** Well-circumscribed, pink-to-red or grey-white mass.
*   **Consistency:** Soft and gelatinous mass.
*   **Secondary Changes:** Frequently exhibits cystic areas, foci of [[haemorrhage]], and prominent calcification (grossly visible in some cases). 

### Microscopic Pathology
The diagnosis of oligodendroglioma heavily relies on its distinct morphological hallmarks on histopathology:
*   **Fried-egg appearance:** The tumour cells are uniform and round with dark, centrally placed nuclei surrounded by a clear, vacuolated halo of [[cytoplasm]]. They possess well-defined cytoplasmic membranes. 
*   **Architecture:** The cells are densely packed and grouped together in a classic **honeycomb-like pattern**.
*   **Chicken-wire blood vessels:** The stroma contains a prominent, delicate, and anastomosing network of capillaries that resembles chicken wire.
*   **Satellitosis:** The neoplastic oligodendrocytes have a tendency to cluster and arrange themselves around native neurons.
*   **Calcification:** Present in up to 90% of cases, ranging from microscopic basophilic concretions to large calcified masses.
*   **Endothelial Proliferation:** Unusual in low-grade forms; if present, it strongly suggests malignant transformation. 

> [!warning] Diagram Alert
> microscopic illustration of oligodendroglioma displaying uniform round cells with clear cytoplasmic halos arranged in a honeycomb pattern interspersed with an anastomosing chicken wire capillary network

### Molecular Genetics
*   Characterized by mutations in the **IDH1 gene** and **IDH2 gene** (Isocitrate Dehydrogenase 1 and 2).
*   *Note:* The "fried egg" cellular artifact is also a classically observed microscopic feature in bone marrow biopsies of hairy cell leukaemia. 

### Grading and Prognosis
The World Health Organization (WHO) grading system classifies these tumours based on their malignant potential:

| Tumour Grade | WHO Grade | Histological Features | Prognosis & Behavior |
| :--- | :--- | :--- | :--- |
| **Well-differentiated Oligodendroglioma** | Grade II/IV | Uniform cells, fried-egg appearance, calcification, slow growth. | Better prognosis compared to astrocytomas; average survival is 5-10 years. |
| **Anaplastic Oligodendroglioma** | Grade III/IV | Increased cell density, high mitotic rate, nuclear pleomorphism, endothelial proliferation, necrosis. | Aggressive; may grow into and destroy the cerebral cortex and penetrate the leptomeninges. |

### Fun Mnemonic to Remember Key Features
To easily recall the major high-yield points of Oligodendroglioma for exams, remember the story of the **Fried Eggs in the Front Yard**:
*   *"Imagine eating **Fried Eggs** cooked over a **Chicken Wire** grill on top of **Chalk (Calcification)** in your **Front yard (Frontal lobe)** while saying **I-D-H (I Do Hate)** seizures."*
    *   **Fried Eggs:** Fried-egg appearance of cells
    *   **Chicken Wire:** Chicken-wire blood vessels
    *   **Chalk:** High rate of calcification
    *   **Front yard:** Frontal lobe location
    *   **I-D-H:** IDH1 gene / IDH2 gene mutations
    *   **Seizures:** Primary clinical presentation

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
