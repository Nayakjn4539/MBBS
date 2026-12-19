---
status: pending
tags: []
subject: Pathology
topic: Eye
up: 1087
---

# Uveal Nevi

*Please note: The detailed pathological features of this topic are drawn from external medical knowledge beyond the provided text excerpts; you may want to independently verify this information.*

### Overview of Uveal Nevi

Uveal Nevi (singular: Nevus) are the most common benign primary intraocular tumors. They are localized, benign neoplasms originating from the Melanocytes residing within the [[Uveal Tract]] of the eye. 

> [!warning] Diagram Alert
> Cross-section of the eye highlighting the anatomy of the uveal tract (iris, ciliary body, and choroid) with a focal, flat pigmented lesion representing a choroidal nevus

### Anatomic Locations
The Uveal Tract is the vascular middle layer of the eye, and nevi can arise in any of its three components:
*   **Choroid**: The most common location. Choroidal Nevi are typically asymptomatic and discovered incidentally during routine funduscopy.
*   **[[Iris]]**: Present as visible, circumscribed pigmented spots or freckles on the colored portion of the eye. 
*   **[[Ciliary Body]]**: Least commonly detected early due to their hidden anatomical location behind the Iris.

### Pathological Features

**Gross / Ophthalmoscopic Appearance**
*   Typically flat or minimally elevated.
*   Well-circumscribed borders.
*   Color ranges from slate-grey to dark brown. Rare variants can be non-pigmented (Amelanotic Nevus).
*   Presence of surface **Drusen** (focal yellow-white deposits of extracellular material between the retinal pigment epithelium and Bruch's membrane). *Clinical pearl: The presence of Drusen usually suggests chronicity and supports a benign diagnosis.*

**Microscopic Features**
*   **Cellular Architecture**: Composed of densely packed, bland Spindle cells (spindle-shaped melanocytes) or plump polyhedral cells.
*   **Pigmentation**: Contain variable, often abundant, amounts of intracytoplasmic Melanin pigment.
*   **Cytology**: Benign uniform nuclei, lack of significant pleomorphism, and inconspicuous nucleoli.
*   **Mitoses**: Rare to absent Mitotic figures.
*   **Margins**: Lesions do not invade surrounding structures (e.g., no invasion into the [[Sclera]] or [[Retina]]).

### Clinical Significance & Complications
*   **Benign Nature**: The vast majority remain stable, asymptomatic, and benign throughout life.
*   **Malignant Transformation**: A small percentage may undergo malignant transformation into Uveal Melanoma (also known as Choroidal Melanoma).
*   **Visual Disturbances**: Rarely, if a nevus is located directly under the Fovea or causes a secondary Serous Retinal Detachment, it can lead to visual symptoms.

### Differential Diagnosis: Nevus vs. Melanoma

Distinguishing a benign Uveal Nevus from an early Uveal Melanoma is critical for patient management. 

**Mnemonic for high-risk clinical features indicating possible malignant transformation:**
**TFSOM** (**T**o **F**ind **S**mall **O**cular **M**elanomas)
*   **T**hickness > 2 mm
*   **F**luid (Presence of subretinal fluid)
*   **S**ymptoms (Decreased vision, visual field defects, flashing lights)
*   **O**range pigment (Accumulation of Lipofuscin on the tumor surface)
*   **M**argin (Tumor margin located within 3 mm of the optic disc)

| Feature | Uveal Nevus (Benign) | Uveal Melanoma (Malignant) |
| :--- | :--- | :--- |
| **Size/Thickness** | Usually < 2 mm thick | Often > 2 mm thick and growing |
| **Surface Changes** | Overlying Drusen (indicates chronicity) | Orange pigment (Lipofuscin) |
| **Subretinal Fluid** | Rare | Common |
| **Cell Morphology** | Bland, uniform Spindle cells | Atypical Spindle cells or large Epithelioid cells |
| **Mitotic Activity** | Absent or extremely rare | Frequent Mitotic figures |
| **Invasion** | Confined to the Uveal Tract | May invade Sclera, [[Optic Nerve]], or metastasize hematogenously |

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
