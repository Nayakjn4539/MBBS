---
status: pending
tags: []
subject: Dermatology
topic: Sebaceous Gland Disorders
up: 202
---

# Sebaceous Hyperplasia

**Overview**
Sebaceous hyperplasia is a common, benign proliferation of the sebaceous gland, commonly presenting as multiple papules on the sun-exposed skin of adults. 

**Epidemiology and Etiology**
*   **Age of Onset:** Typical onset is after the age of 40, and the prevalence strictly increases with age.
*   **Medication-Induced:** Pronounced sebaceous hyperplasia occurs in approximately 15% of patients taking [[cyclosporine]]. In this subset of patients, lesions often appear many years after the initiation of the immunosuppressant and can involve ectopic sites.
*   **Genetics:** A rare familial variant known as familial presenile sebaceous gland hyperplasia has been documented.

**Clinical Presentation**
*   **Classic Morphology:** 
    *   Lesions are small (2–6 mm in diameter).
    *   Cream-colored or yellowish papules.
    *   A hallmark finding is **central umbilication** (a small central depression corresponding to the follicular ostium).
*   **Typical Locations:** Heavily favors the face, particularly the forehead, infraorbital regions, and temples.
*   **Atypical Locations:** Infrequently, it may occur as solitary lesions, clustered papules, or beaded lines on the areolae, nipples, penis, neck, and chest.
*   **Ectopic Presentation:** Can occur on the oral mucosa, especially in patients on long-term cyclosporine therapy.

**Dermoscopy**
Dermoscopy is highly valuable for confirming the diagnosis without a biopsy, particularly to rule out malignancies. 
*   **Key Findings:** 
    *   A prominent central crater.
    *   Peripheral yellow lobules (also called "cumulus cloud" structures).
    *   Associated telangiectasia that wraps around the yellow lobules (crown vessels) but usually does not cross the central crater.

*Mnemonic for Dermoscopic findings in Sebaceous Hyperplasia:* 
**"C-Y-T"**
*   **C**entral crater (umbilication)
*   **Y**ellow lobules
*   **T**elangiectasia (peripheral crown vessels)

> [!warning] Diagram Alert
> flowchart showing the clinical and dermoscopic differentiation between sebaceous hyperplasia and basal cell carcinoma

**Histopathology**
*   The lesion demonstrates hyperplastic growth of a single sebaceous gland, while the surrounding [[sebaceous glands]] remain normal in size.
*   The affected gland is highly **multilobulated**. Each lobe further divides into smaller lobules, creating an architectural cluster resembling a *"bunch of grapes"*.
*   These lobules drain into a central, widely dilated follicular duct (which corresponds to the visible central umbilication).
*   The basal layer of the lobules contains a single row of germinative cells, ensuring normal differentiation into lipid-filled sebocytes.

**Differential Diagnosis**
The most critical differential diagnosis is distinguishing sebaceous hyperplasia from an early [[basal cell carcinoma]] (BCC), as they can mimic each other clinically.

| Feature | Sebaceous Hyperplasia | Early Nodular Basal Cell Carcinoma |
| :--- | :--- | :--- |
| **Color** | Cream to yellowish | Translucent, pearly, or pinkish |
| **Surface Architecture** | Central umbilication / crater | Smooth, pearly rolled borders; frequently ulcerates |
| **Vascular Pattern (Dermoscopy)** | Crown vessels wrapping around the periphery; rarely cross the center | Arborizing (tree-like) vessels crossing the entire surface of the lesion |
| **Dermoscopic Structures** | Symmetrical yellow lobules | Blue-gray ovoid nests (if pigmented) or absence of yellow lobules |

**Treatment and Management**
*   **Reassurance:** As a benign process, no medical intervention is strictly required. 
*   **Cosmetic Removal:** If lesions are cosmetically bothersome or frequently irritated, they can be removed or minimized. 
*   **Intervention Modalities:**
    *   Light electrocautery or electrodesiccation
    *   [[Cryosurgery]] (liquid nitrogen)
    *   [[Laser ablation]] (e.g., CO2 laser or Erbium:YAG laser)
    *   Topical chemical treatments (such as trichloroacetic acid peels)
    *   Systemic isotretinoin (rarely used, but can shrink lesions temporarily, though they tend to recur after discontinuation).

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
