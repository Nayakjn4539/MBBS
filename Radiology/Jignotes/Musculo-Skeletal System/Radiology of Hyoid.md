---
status: pending
tags: []
subject: Radiology
topic: Musculo-Skeletal System
up: 165
---
# Radiology of Hyoid

# Radiology of the Hyoid and Associated Neck Anatomy

## 1. The Hyoid Bone as a Critical Anatomical Landmark
The hyoid bone serves as a fundamental dividing landmark in the radiological evaluation of the neck. It plays a crucial role in compartmentalizing the complex fascial spaces and triangles of the cervical region, which helps radiologists localize and diagnose pathology.

### Neck Triangulation and Compartmentalization
*   **Anterior Triangle Division:** The neck is anatomically organized into a series of triangles, and the hyoid bone horizontally divides the major anterior triangle into two distinct regions:
    *   *Suprahyoid Neck:* Located above the hyoid bone. This space contains the oral cavity, which sits directly superior to the hyoid bone and anterior to the oropharynx. The suprahyoid part is further subdivided by the anterior belly of the digastric muscle into the submental and submandibular triangles. These spaces house important structures like the submandibular and sublingual salivary glands.
    *   *Infrahyoid Neck:* Located directly below the hyoid bone.

*Mnemonic for Neck Triangles:* To remember the structures above the hyoid, think **Digging Salivary Gold Above** — **Dig**astric muscle divides the space, containing **Salivary** glands (submandibular/sublingual), all located **Above** the hyoid.

## 2. Pathologies Intimately Related to the Hyoid Bone
The most radiologically significant pathology directly associated with the hyoid bone is the **Thyroglossal Duct Cyst**, which is the most common congenital cyst found in the neck. 

### Thyroglossal Duct Cyst
Because the thyroid gland descends from the base of the tongue down into the lower neck during embryological development, it leaves a tract that passes directly through or adjacent to the hyoid bone. Remnants of this tract can fill with fluid and form cysts.

#### Anatomical Location Relative to the Hyoid
The location of these cysts is defined strictly by their relationship to the hyoid bone:
1.  **Suprahyoid:** Located above the hyoid bone, often residing in the base of the tongue.
2.  **Level with the Hyoid:** Located directly anterior or intimately adjacent to the bone itself.
3.  **Infrahyoid:** Located below the hyoid bone. This is the **most common** location for a thyroglossal duct cyst.

*Note:* Regardless of vertical level, they are typically paramedian (slightly off midline) and are intimately related to the strap muscles of the neck.

*Funny Mnemonic for Locations:* **S**uper **L**azy **I**guanas — **S**uprahyoid, **L**evel with hyoid, **I**nfrahyoid (the most common place they sink to!).

### Radiological Modalities and Features of Thyroglossal Duct Cysts

| Imaging Modality | Characteristic Findings | Key Explanations |
| :--- | :--- | :--- |
| **Ultrasound (US)** | <ul><li>Anechoic (echo-free)</li><li>Thin-walled</li><li>Lack of internal vascularity</li></ul> | Classic simple cyst appearance.<br>If the cyst becomes infected, or in adult patients, the walls may thicken and internal debris (echoes) might be visible. |
| **Computed Tomography (CT)** | <ul><li>Fluid attenuation (low density)</li><li>Smooth, well-defined margins</li><li>Thin-walled</li></ul> | Uncomplicated cysts do not show central or thick contrast enhancement.<br>If complicated by infection or inflammation, a thin rim of enhancement may be observed. |
| **Magnetic Resonance Imaging (MRI)** | <ul><li>**T2-Weighted:** High signal (hyperintense/bright)</li><li>**T1-Weighted:** Variable signal</li></ul> | High T2 signal is strictly due to the fluid content.<br>T1 signal can be uniquely high (hyperintense) if the cyst contains proteinaceous material, hemorrhage, or is infected.<br>No central enhancement occurs, only thin rim enhancement if complicated. |

## 3. Imaging Transspatial Processes Around the Hyoid
When evaluating the hyoid region, it is important to remember that certain aggressive pathological processes do not respect these anatomical boundaries and cross the fascial planes established by the hyoid bone. 

*   **Infections:** Deep neck infections, often odontogenic in origin, can spread from superficial spaces into deep spaces, eventually bypassing the hyoid compartments to descend downward into the mediastinum.
*   **Malignancy:** Squamous cell carcinoma (SCC) and large nodal conglomerates can cause deep spread, breaking through the fascial planes dividing the suprahyoid and infrahyoid compartments. 
*   **Congenital Vascular Malformations:** Lesions such as venous malformations or lymphangiomas often develop before the fascial planes fully form, allowing them to effortlessly involve multiple neck spaces across the hyoid.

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
