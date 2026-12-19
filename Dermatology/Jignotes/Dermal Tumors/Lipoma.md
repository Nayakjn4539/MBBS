---
status: pending
tags: []
subject: Dermatology
topic: Dermal Tumors
up: 265
---
# Lipoma

### Overview of Lipoma

A lipoma is a common benign subcutaneous tumor composed of mature adipocytes (fat tissue). It typically presents as a solitary, sporadic lesion, though multiple lesions can occur with or without a familial component. 

### Etiology and Pathogenesis

*   **Genetics:** Chromosomal alterations are frequently detected in benign lipomas, particularly involving **chromosome 12q13-15** and **chromosome 13q12-22**.
*   **Drug-Induced:** The use of [[protease inhibitors]] in the treatment of HIV disease may induce single or multiple lipomas, angiolipomas, benign symmetric lipomatosis, and broader lipodystrophy.

### Clinical Features

*   **Morphology:** Presents as an asymptomatic, soft, slippery, and lobulated subcutaneous nodule. 
*   **Palpation:** Due to its subcutaneous depth and soft nature, a lipoma is classically described as being *"better felt than seen"*. 
*   **Symptoms:** Generally painless. If a fatty tumor is painful, consider an angiolipoma instead.
*   **Malignant potential:** Liposarcomas (the most common soft tissue sarcoma) do *not* arise from preexisting lipomas. However, any fatty tumor enlarging beyond 10 cm in diameter warrants serious consideration for a [[liposarcoma]].

### Danger Zones: Midline Lesions

A lipoma located in the midline of the back—most notably the **sacral region** or **sacrococcygeal region**—is a major clinical red flag. 
*   It serves as a cutaneous marker for underlying occult spinal dysraphism or other embryologic malformations (e.g., lipomeningocele).
*   **Clinical Pearl:** **DO NOT BIOPSY** a sacrococcygeal lipoma. Doing so can inadvertently introduce infection into the [[central nervous system]] via communicating sinuses to the dura. 
*   **Management:** Immediately request a neurosurgery consultation. The most sensitive imaging modality for evaluation is [[magnetic resonance imaging]] (MRI).

### Histopathology

> [!warning] Diagram Alert
> Histological slide showing encapsulated lobules of clear, mature adipocytes with small, peripherally pushed nuclei, separated by thin fibrous septa.

*   **Classic Findings:** Well-encapsulated, lobulated tumor containing normal [[Adipocyte Differentiation|fat cells]] (mature lipocytes) that are held together by strands of connective tissue.

### Variants of Lipomatous Tumors

| Variant | Key Clinical & Histological Features |
| :--- | :--- |
| **Adenolipoma** | A standard lipoma that contains entrapped [[Sweat#Eccrine Sweat Glands\|eccrine sweat glands]]. |
| **Angiolipoma** | Clinically resembles a lipoma but is notably **painful**. |
| **Neural fibrolipoma** | Overgrowth of fibrofatty tissue along a nerve trunk (most often the median nerve). Presents in young adults (≤30 years) as a tender mass causing nerve compression and paresthesias. May lead to macrodactyly (elongation and splaying of phalanges). Diagnosed via MRI; no effective treatment exists. |
| **Chondroid lipoma** | Deep-seated, firm, yellow tumors typically found on the legs of women. Histologically shows mature lipocytes and multivacuolated cells in a chondromyxoid matrix. Cells are positive for **[[Tumour Markers\|S-100]]** and **vimentin**. |
| **Hibernoma** | A benign tumor of [[brown fat]]. Brownish color, firm consistency. Usually solitary and favors the mediastinum, interscapular back, scalp, or legs. Shows embryonic-type finely vacuolated fat cells. Associated with abnormalities in **chromosome 10** and **chromosome 11**. |
| **Spindle cell lipoma / Pleomorphic lipoma** | Often affects women, widely distributed. Histologically unencapsulated with infiltrative margins. Contains spindle cells that are **CD34 positive**. Low-fat variants can mimic a solitary fibrous tumor. |

### Treatment and Management

Most lipomas do not require treatment unless they are cosmetically objectionable, physically bothersome, or show sudden changes.

1.  **Observation:** Reassurance and observation for asymptomatic, stable lesions.
2.  **Surgical Excision:** Simple surgical removal of the encapsulated mass. Deep lesions on the forehead may lie below the fascial plane and require advanced surgical techniques.
3.  **Narrow-hole extrusion technique:** A minimally invasive method ideal for good cosmetic outcomes.
    *   A small cutaneous portal is created using a 4-mm punch biopsy directly over the center of the lipoma.
    *   A hemostat is inserted to loosen the lipoma from surrounding tissue.
    *   The entire lipoma is then manually expressed/extruded through the narrow hole.
4.  **[[Liposuction]]:** Useful for larger areas of adipose accumulation or multiple lipomas.
5.  **Segmental extraction:** Removal of the lobules through a small stab incision.
6.  **Medical Injection:** Intralesional injection with [[phosphatidylcholine]] has been reported as a successful non-surgical alternative to dissolve the fat.

---
### Mnemonic
To remember the core concepts of Lipomas, think of the word **FATTY**:
*   **F**elt better than seen (soft, slippery, deep)
*   **A**symptomatic (pain = angiolipoma!)
*   **T**hirteen & Twelve (Chromosomal abnormalities 13q and 12q)
*   **T**reatment via narrow-hole extrusion or excision
*   **Y**ellowish, encapsulated mature fat cells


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
