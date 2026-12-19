---
status: pending
tags: []
subject: Dermatology
topic: Vesiculobullous Disorders
up: 45
---

# Herpes Gestationis

### Herpes Gestationis (Pemphigoid Gestationis)

Herpes gestationis, commonly referred to as pemphigoid gestationis, is a rare autoimmune subepidermal blistering disorder that exclusively affects pregnant women. Despite the historical inclusion of the word "herpes," this condition is entirely unrelated to a viral infection and is instead classified under the broader pemphigoid group of immunobullous diseases. 

#### Etiology and Disease Course
*   **Target Population:** The disorder manifests strictly in pregnant women. 
*   **Timing of Onset:** Eruptions characteristically precipitate during pregnancy, predominantly developing in the 2nd trimester or 3rd trimester.
*   **Postpartum Behavior:** The disease is well known to experience sudden exacerbations or flare-ups during the postpartum period.

#### Clinical Features
*   **Morphology:** The presentation is a polymorphic eruption. Lesions generally begin as erythematous and edematous papulovesicles and plaques.
*   **Blister Formation:** As the disease progresses, it typically evolves into large, tense bullae. 
*   **Targetoid Lesions:** Some patients may exhibit erythema multiforme-like targetoid lesions.
*   **Mucosal Sparing:** Unlike other severe blistering disorders such as pemphigus vulgaris, the mucous membranes are characteristically spared in pemphigoid gestationis.

> [!warning] Diagram Alert
> Clinical photograph illustrating large tense bullae, targetoid lesions, and erythematous plaques on the abdomen of a pregnant female in her third trimester

#### Histopathology and Immunofluorescence
Accurate diagnosis relies on observing the microscopic level of the blister split and the specific pattern of autoantibody deposition.

*   **Location of Blister:** Histopathology reveals a subepidermal split localized specifically within the lamina lucida of the basement membrane zone (BMZ).
*   **Direct Immunofluorescence (DIF):**
    *   The hallmark finding is the linear deposition of C3 at the lamina lucida of the BMZ.
    *   In approximately 30% of cases, IgG deposits are additionally seen in the same linear pattern at the BMZ.
*   **Indirect Immunofluorescence (IIF):**
    *   Circulating serum IgG antibasement membrane zone antibodies can be detected, though this test is only positive in 10% to 20% of cases.

#### Treatment and Management
*   **Primary Therapy:** The mainstay of acute management involves the administration of [[Topical and Systemic Corticosteroids|corticosteroids]] in moderately high doses. 
*   **Maintenance Phase:** Once clinical remission is achieved, the corticosteroids should be gradually tapered.
*   **Adjunctive Therapy:** In refractory cases, or to maintain remission, immunosuppressive adjuvants may be added to the treatment regimen. 

#### Summary Profile of Herpes Gestationis

| Clinical Parameter | Characteristic Findings |
| :--- | :--- |
| **Patient Profile** | Pregnant women |
| **Typical Onset** | 2nd trimester and 3rd trimester; known to flare in the postpartum period |
| **Lesion Morphology** | Erythematous papulovesicles, plaques, and tense bullae; may feature erythema multiforme-like targetoid lesions |
| **Mucosae** | Spared |
| **Level of Split** | Subepidermal (within the lamina lucida of the BMZ) |
| **Direct IF** | Linear C3 (100%); Linear [[IgG]] (~30%) at the BMZ |
| **Indirect IF** | IgG antibasement membrane zone antibodies present in 10–20% of cases |
| **Treatment** | Moderately high-dose corticosteroids; taper at remission and add immunosuppressive adjuvants |

#### Mnemonic for Pemphigoid Gestationis: "TENSE BUMP"
To easily recall the cardinal features of this condition, remember that it causes a **TENSE BUMP** on the pregnant belly:
*   **T**hird and second trimesters (typical onset)
*   **E**rythema multiforme-like lesions may occur
*   **N**o mucosal involvement
*   **S**ubepidermal split at the lamina lucida
*   **E**xacerbates in the postpartum period
*   **B**ullae (characteristically tense bullae)
*   **U**sually treated with moderately high-dose Corticosteroids
*   **M**arked by linear C3 deposition at the BMZ
*   **P**regnant women exclusively affected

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
