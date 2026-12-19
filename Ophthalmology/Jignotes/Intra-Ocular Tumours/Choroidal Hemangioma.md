---
status: pending
tags: []
subject: Ophthalmology
topic: Intra-Ocular Tumours
up: 187
---

# Choroidal Hemangioma

## Overview
**Choroidal Hemangioma** is a benign vascular tumor (hamartoma) of the Choroid. It is of congenital origin but often presents later in life due to its slow growth. It is considered an angiomatous hamartoma rather than a true neoplasm.

## Classification
It occurs in two distinct clinical forms:

| Feature | **Circumscribed (Solitary)** | **Diffuse** |
| :--- | :--- | :--- |
| **Laterality** | Usually Unilateral | Usually Unilateral (ipsilateral to facial nevus) |
| **Association** | Non-syndromic (Isolated) | Associated with Sturge-Weber Syndrome (Encephalofacial Angiomatosis) |
| **Growth** | Exceedingly slow growth | Diffuse thickening of the choroid |
| **Appearance** | Localized, dome-shaped nodule | Diffuse, deep red discoloration ("Tomato Ketchup" fundus) |

## Clinical Features

### 1. Localized/Circumscribed Choroidal Hemangioma
*   **Appearance:**
    *   Raised, dome-shaped swelling.
    *   **Colour:** Orange-red or "Salmon pink" hue.
    *   **Location:** Usually situated at the Posterior Pole of the eye, often near the [[Optic disc]].
    *   **Margins:** Indefinite or blending margins (unlike the sharp margins of a nevus).
*   **Associated Retinal Changes:**
    *   **Exudative Retinal Detachment:** Fluid accumulates in the subretinal space due to leakage from the tumor.
    *   **[[Cystoid Macular Edema]]** (Cystoid degeneration).
    *   **RPE Changes:** Pigment epithelial mottling or fibrous metaplasia over the tumor surface.

### 2. Diffuse Choroidal Hemangioma
*   **Appearance:** Causes a diffuse, deep red discoloration of the fundus. This is often described as a **"Tomato Ketchup"** fundus comparison to the non-affected eye.
*   **Systemic Association:** Strong association with **Sturge-Weber Syndrome** (defined by Port-Wine Stain/Naevus Flammeus on the face, leptomeningeal angioma, and congenital [[Glaucoma]]).

### Clinical Implications
> **Diagnostic Challenge:** A circumscribed hemangioma can be mistaken for an amelanotic Choroidal Melanoma or Choroidal Metastasis. The orange-red color distinctive of hemangioma contrasts with the cream/yellow color of metastasis.

> [!warning] Diagram Alert
> Fundus drawing showing a reddish-orange, dome-shaped mass near the optic disc with subretinal fluid extending towards the macula

## Investigations

### 1. [[Fundus Fluorescein Angiography]] (FFA)
*   Usually diagnostic.
*   **Early Phase:** The vascular channels within the hemangioma fluoresce *before* the surrounding Choriocapillaris.
*   **Late Phase:** Shows diffuse hyperfluorescence (staining) and leakage if subretinal fluid is present.

### 2. [[Indocyanine Green Angiography]] (ICG)
*   Better visualization of the vascular architecture due to the vascular nature of the tumor.
*   Specific "washout phenomenon" (rapid filling and rapid emptying) may be observed.

### 3. [[Ultrasonography]] (USG)
*   **A-Scan:** High internal reflectivity (due to multiple vascular channels/blood-vessel interfaces). This helps differentiate it from [[Malignant Melanoma]] (which typically has low internal reflectivity).
*   **B-Scan:** Shows a dome-shaped, acoustically solid mass.

### 4. [[Optical Coherence Tomography]] (OCT)
*   Useful to detect subretinal fluid (Exudative [[Retinal Detachment]]) and retinoschisis associated with the tumor.

## Differential Diagnosis
*   Amelanotic Malignant Melanoma.
*   Choroidal Metastasis (Secondary Carcinoma).
*   Posterior Scleritis (Can present as a mass lesion).
*   Choroidal Osteoma.
*   Central Serous Chorioretinopathy (CSCR).

## Management
Treatment is indicated primarily when the tumor causes visual symptoms, usually due to exudation or retinal detachment.

| Tumor Characteristic/Location | Preferred Treatment Modality |
| :--- | :--- |
| **Juxta-papillary tumors** | **Photodynamic Therapy (PDT)** |
| **Posterior tumors** (away from disc/fovea) | **Laser Photocoagulation** |
| **Peripheral tumors** (anterior to equator) | **Cryotherapy** |
| **Large tumors** | **[[Brachytherapy]]** (Plaque Radiotherapy) |

*   **Observation:** Recommended for asymptomatic patients with no subretinal fluid.
*   **Vitreoretinal Surgery:** Required for anterior complications like non-absorbing [[Vitreous Hemorrhage]], tractional bands, or tractional retinal detachment.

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
