---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 528
---

# Vitiligo

**Vitiligo** is an acquired pigmentation disorder of the skin and mucous membranes characterized by circumscribed depigmented macules and patches. It occurs due to the progressive destruction or loss of function of epidermal melanocytes. 

It affects both sexes equally, with a peak incidence between 10 and 30 years of age. Approximately 25% of individuals with vitiligo develop the condition before the age of 10. A positive family history is present in 20–30% of patients.

---

### Etiopathogenesis
The exact etiology is multifactorial, but it is primarily driven by an interplay of genetic predisposition and environmental triggers.
*   **Nonsegmental vitiligo**: Primarily believed to have an autoimmune pathogenesis with a polygenic predisposition. It is driven by the destruction of melanocytes by the body's immune system.
*   **[[Vitiligo|Segmental vitiligo]]**: Believed to have a neurogenic pathogenesis, where chemical mediators released from nerve endings cause toxicity and destruction of the localized melanocytes.

---

### Classification

Table 1: Clinical Classification of Vitiligo

| Classification | Subtypes | Characteristics |
| :--- | :--- | :--- |
| **Segmental vitiligo** | Unilateral/Dermatomal | Presents unilaterally, often following a dermatomal distribution (e.g., along the mandibular division of the [[facial nerve]]). It progresses for about 6 months and then stabilizes. |
| **Nonsegmental vitiligo** | **Localized** | **Focal:** A single macule at a single site.<br>**Mucosal:** Involves only the mucosal membranes. |
| | **Generalized** | **Vulgaris:** Scattered patches widely distributed.<br>**Acrofacial:** Involves periorificial areas (around mouth, eyes) and acral parts (fingers, toes).<br>**Universalis:** Extensive, nearly complete depigmentation due to the confluence of patches. |

---

### Clinical Features
*   **Lesion Morphology**: Presents as completely depigmented (chalky white or pale white) macules or patches.
*   **Margins**: The lesions have sharp, well-defined scalloped margins. They frequently coalesce to form geographical patterns.
*   **Leukotrichia**: The hair within the affected lesions may also become depigmented. 
*   **[[Psoriasis|Koebner phenomenon]]**: Areas prone to repeated physical trauma or friction (e.g., knees, elbows, bony prominences) are highly susceptible to developing new lesions.
*   **Skin Types**: While it affects all skin types, it constitutes a major cosmetic problem in dark-skinned individuals due to the stark contrast between normal and affected skin.

> [!warning] Diagram Alert
> clinical photographs showing morphological subtypes of vitiligo including focal, acrofacial, and segmental patterns

---

### Associated Conditions
Children with vitiligo should be screened for associated [[autoimmune diseases]], though routine extensive screening is not strictly required in asymptomatic children as they rarely show signs of other autoimmune diseases early on. Known associations include:
*   **Cutaneous disorders**: [[Alopecia areata]], [[halo nevus]], [[atopic dermatitis]].
*   **Endocrine disorders**: [[Diabetes mellitus]], Addison disease, [[hypoparathyroidism]], autoimmune thyroid disease.
*   **Hematological**: [[Pernicious anemia]].

*Mnemonic to remember Vitiligo autoimmune associations:*
**V-A-T P-A-D**
**V**itiligo is associated with:
**A**lopecia areata
**T**hyroid disorders
**P**ernicious anemia
**A**ddison disease
**D**iabetes mellitus

---

### Course and Prognosis
*   **Segmental vitiligo** typically progresses initially for about 6 months and then stabilizes.
*   **Nonsegmental vitiligo** is usually slowly progressive, though periods of rapid progression can occur. Spontaneous repigmentation is seen in approximately 10% of patients.
*   **Predictors of Poor Prognosis**:
    1. Long-standing disease duration
    2. Presence of leukotrichia (loss of melanocytes in the hair follicle reservoir)
    3. Lesions on resistant areas (e.g., bony prominences, nonhairy/nonfleshy areas, and mucosae)

---

### Management and Treatment
Management includes counseling, reassurance, and setting realistic expectations. The primary goals are to halt progression, stimulate repigmentation, and provide cosmetic camouflage.

#### General Measures
*   **Photoprotection**: Depigmented patches lack melanin and burn easily in the sun. Regular use of high-factor sunblock is essential.
*   **Cosmetic Camouflage**: Use of fake tan, dyes, or cosmetic cover-ups to blend the patches with normal skin. 
*   **Avoidance of Trauma**: To prevent the Koebner phenomenon.

#### Medical Therapy
Treatment selection is based on disease extent and activity.

Table 2: Medical Management based on Disease Extent

| Disease Extent | Disease Activity | First-line / Preferred Therapies |
| :--- | :--- | :--- |
| **Localized Disease** | New lesions | [[Corticosteroids\|Topical corticosteroids]], topical calcineurin inhibitors |
| | Old lesions | Topical [[Psoriasis\|PUVA]] (Psoralen + UVA) or PUVA sol (Psoralen + sunlight)* |
| **Extensive Disease** | New lesions / Rapid increase | Oral corticosteroids + PUVA/PUVA sol* OR Narrowband UVB (NB-UVB) |
| | Old lesions | Oral PUVA/PUVA sol* OR Narrowband UVB (NB-UVB) |
| **Intolerance to PUVA** | Any | Oral corticosteroids |

*\*Note: PUVA and PUVA sol therapy should strictly be avoided in children less than 10 years of age due to potential toxicities.*

#### Surgical Therapy
Surgical techniques are reserved for patients with stable, refractory, non-progressing disease or those with segmental vitiligo that has ceased to expand.
*   **Blister grafting**: Transfer of epidermal blisters from normal skin to the affected area.
*   **Melanocyte transfer**: Autologous cultured or non-cultured melanocyte suspensions transferred to dermabraded depigmented areas.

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
