---
status: pending
tags: []
subject: Dermatology
topic: Cysts
up: 269
---

# Epidermal Inclusion Cyst

**Synonyms:** Epidermoid cyst, infundibular cyst. (Historically and erroneously referred to as a sebaceous cyst because the degenerated, foul-smelling keratinous contents were mistaken for sebum).

#### Etiology and Pathogenesis
*   **Origin:** Derived from the infundibulum of the hair follicle. 
*   **Mechanism of Formation:**
    *   Most frequently results from the plugging of the follicular orifice, commonly in association with [[acne vulgaris]].
    *   Can also occur via epidermal implantation (traumatic displacement of the [[epidermis]] into the dermis or subcutaneous tissue). Deep penetrating injuries, such as those from a sewing machine needle, stapler, or even nail biting, can occasionally result in epidermoid cysts growing within the underlying bone.

#### Clinical Features
*   **Morphology:** Presents as a compressible, but non-fluctuant, dome-shaped cystic mass ranging from 0.5 cm to several centimeters in diameter. 
*   **Skin Mobility:** The mass is freely movable over the underlying tissues but is characteristically tethered to the overlying normal skin.
*   **Hallmark Sign:** Attached to the surface by a central comedo-like opening known as a punctum.
*   **Contents:** Expressing the cyst yields pasty, macerated [[Keratinocytes|keratin]] that has a cheesy consistency and a highly pungent, foul odor.
*   **Sites of Predilection:** Primarily found on the face, neck, upper back, and retro-auricular region. 
*   **Age of Onset:** Very rarely appear before puberty. Earlier onset should prompt investigation for genetic syndromes (e.g., Gardner syndrome, basal cell nevus syndrome).

> [!warning] Diagram Alert
> cross-sectional drawing of an epidermal inclusion cyst in the dermis, showing the connection to the surface via a central punctum, a cyst wall made of stratified squamous epithelium, and a lumen packed with laminated keratin

#### Complications
*   **Rupture:** The cyst wall is fragile. Leakage of keratin into the surrounding dermis induces a massive foreign body inflammatory response. This presents with sudden onset of erythema, pain, swelling, and local heat, closely mimicking an abscess. 
*   **Secondary Infection:** May become secondarily infected, though most "inflamed" cysts are sterile ruptures.
*   **Calcification:** Older cysts may undergo dystrophic calcification.
*   **Malignant Transformation:** Extremely rare, but rapid enlargement should raise suspicion. [[Squamous cell carcinoma]], [[basal cell carcinoma]], or [[melanoma]] can infrequently arise within the cyst lining.

#### Histopathology
*   The cyst wall is lined by a true stratified squamous epithelium that contains a visible [[granular layer]] (identical to the normal epidermis).
*   The cyst cavity is filled with laminated, eosinophilic stratum corneum (keratin).
*   If ruptured, the surrounding dermis will show a dense granulomatous infiltrate with multinucleated giant cells reacting to the loose keratin.

#### Differential Diagnosis

| Feature | Epidermal Inclusion Cyst | [[Trichilemmal Cyst]] (Pilar Cyst) | [[Steatocystoma Multiplex]] |
| :--- | :--- | :--- | :--- |
| **Number** | Usually single or few | Frequently multiple | Always multiple |
| **Common Sites** | Face, upper back, neck | Scalp, scrotum | Presternal region, neck, proximal limbs |
| **Punctum** | Present | Absent | Absent |
| **Consistency/Contents**| Cheesy, foul-smelling keratin | Firmer, homogeneous keratin | Oily, yellowish fluid |
| **Origin** | Follicular infundibulum | Outer root sheath | Sebaceous duct |

#### Treatment and Management
*   **Asymptomatic Cysts:** No treatment is required unless cosmetically objectionable.
*   **Surgical Excision:** The definitive treatment. The entire cyst wall and any daughter cysts must be removed to prevent recurrence.
    *   *Techniques:* Standard elliptical excision, or minimally invasive enucleation through a small incision/4-mm punch biopsy hole or carbon dioxide laser opening.
    *   *Chemical ablation:* The residual cyst lining can be eradicated by cauterizing it with 20% trichloroacetic acid.
*   **Inflamed / Ruptured Cysts:** 
    *   Surgical excision is difficult during the acute inflammatory phase due to adherence to surrounding structures.
    *   **Incision and drainage** will evacuate the cheesy material and relieve pressure.
    *   Injection of intralesional triamcinolone acetonide into the surrounding tissue hastens the resolution of symptoms.
    *   Systemic antibiotics may be prescribed, though routine cultures are typically negative.

> **Mnemonic for Epidermal Inclusion Cysts:** **PUNCTUM**
> **P** - **P**ungent odor (cheesy keratin)
> **U** - **U**pper back, neck, and face locations
> **N** - **N**odule that is compressible but not fluctuant
> **C** - **C**omplication includes rupture (mimics abscess)
> **T** - **T**ethered to the overlying skin
> **U** - **U**nlikely to appear before puberty
> **M** - **M**alignancy is rare (but possible)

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
