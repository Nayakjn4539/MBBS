---
status: pending
tags: []
subject: Radiology
topic: Head And Neck
up: 162
---

# Thyroglossal Cysts

## Overview and Pathophysiology
The thyroglossal duct cyst is the **most common congenital cyst** found in the neck. It develops from the embryological remnants of the thyroglossal duct, which is the path the thyroid gland takes as it descends from the root of the tongue to its final anatomical position in the lower neck. 

*   **Palpation:** Presents clinically as a **firm** neck mass.
*   **Position:** Characteristically located in the **midline** or slightly paramedian.
*   **Anatomical Relations:** Intimately related to the strap muscles of the anterior neck.

## Anatomical Locations
Because the cyst can occur anywhere along the embryological descent path of the thyroid gland, the locations are broadly categorized into three areas based on their relationship to the hyoid bone:
1.  **Infrahyoid:** Located below the hyoid bone. This is the **most common** location for these cysts.
2.  **Level with the Hyoid:** Situated directly adjacent to the hyoid bone.
3.  **Suprahyoid / Root of Tongue (ROT):** Situated at the base of the tongue, presenting as a unilocular midline mass.

## Radiological Imaging Features

### Ultrasound (US)
Ultrasound is typically the first-line imaging modality for evaluating neck masses, providing excellent morphological detail without radiation.
*   **Uncomplicated Cyst:** Appears **anechoic** (completely fluid-filled with no internal echoes) and **thin-walled**.
*   **Vascularity:** Demonstrates **no internal vascularity** on color Doppler.
*   **Complicated/Adult Cyst:** If the cyst becomes infected, the walls may thicken. In adult patients, it is common for the cyst to contain internal **debris**, altering its purely anechoic appearance.

### Computed Tomography (CT)
CT provides excellent spatial resolution to evaluate the extent of the cyst and its relationship to surrounding structures.
*   **Classic Appearance:** Thin-walled, smooth, and well-defined mass.
*   **Attenuation:** Demonstrates typical low fluid attenuation.
*   **Contrast Enhancement:** Uncomplicated cysts do not show enhancement. However, if the cyst is infected or inflamed, a **thin rim of enhancement** will be visible.

### Magnetic Resonance Imaging (MRI)
MRI is excellent for characterizing the fluid contents of the cyst and evaluating its exact anatomical extent, especially for cysts located deep at the root of the tongue.
*   **T2-Weighted Sequence:** Consistently **hyperintense (bright)** due to the high fluid content.
*   **T1-Weighted Sequence:** Typically **hypointense (dark)**.
*   **T1 Variability:** The signal can become **hyperintense (bright)** if the cyst contains proteinaceous contents, active hemorrhage, or infection.
*   **Enhancement:** Similar to CT, there is no enhancement in simple cysts, but a thin rim of enhancement appears if the cyst is complicated by infection.

## Differential Diagnosis of Midline Neck Masses

| Condition | Key Differentiating Radiological Features |
|---|---|
| **Thyroglossal Duct Cyst** | <br><ul><li>Midline or paramedian location.</li><li>Fluid attenuation on CT.</li><li>T2 hyperintense on MRI.</li><li>Most common congenital neck cyst.</li></ul> |
| **Dermoid / Epidermoid Cyst** | <br><ul><li>Midline position.</li><li>Dermoids may contain macroscopic fat (T1 bright) or calcifications.</li><li>Epidermoids contain fluid but characteristically show *restricted diffusion* on MRI.</li></ul> |
| **Ectopic Thyroid Tissue** | <br><ul><li>Well-defined mass at the root of the tongue.</li><li>Signal and density characteristics are identical to the normal thyroid gland.</li><li>Shows homogeneous enhancement.</li></ul> |
| **Foregut Duplication Cyst** | <br><ul><li>Congenital cyst in the root of the tongue.</li><li>Ultrasound reveals visible bowel wall layers.</li></ul> |
| **Branchial Cleft Cyst** | <br><ul><li>Typically a **lateral** neck mass rather than midline.</li><li>Usually lies posterior to the submandibular gland and anterior to the sternocleidomastoid muscle.</li></ul> |

## Memory Aid: The "MIDLINE" Mnemonic
To easily recall the core features of a Thyroglossal Duct Cyst for exams, think of the word **MIDLINE**:

*   **M**ost common congenital neck cyst.
*   **I**nfrahyoid is the most common anatomical location.
*   **D**ebris may be present on ultrasound, especially in adults.
*   **L**ined by thin walls (smooth and well-defined).
*   **I**nfection leads to thin rim enhancement on CT/MRI.
*   **N**o internal vascularity on Doppler ultrasound.
*   **E**levated (Hyperintense) T1 signal indicates protein, infection, or hemorrhage.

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
