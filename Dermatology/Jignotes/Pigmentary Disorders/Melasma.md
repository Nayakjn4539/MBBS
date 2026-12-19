---
status: pending
tags: []
subject: Dermatology
topic: Pigmentary Disorders
up: 218
---

# Melasma

## Overview
* **Definition:** An acquired, chronic hyperpigmentation disorder characterized by the development of symmetrical, brownish macules and patches predominantly on sun-exposed areas of the skin.
* **Synonyms: Chloasma, "Mask of pregnancy".

## Etiology and Risk Factors
The pathogenesis involves increased activity of melanocytes, which leads to enhanced melanin production and subsequent deposition within the epidermis and/or dermis. The number of melanocytes typically remains normal.

*Mnemonic for Triggers:* **POST**
* **P**regnancy: Often referred to as the "mask of pregnancy" or Chloasma.
* **O**ral contraceptives: [[Family Planning Methods|OCPs]] and other medications like [[Phenytoin]] and [[5-Alpha Reductase Inhibitors|Finasteride]] are well-known triggers.
* **S**unlight: Exposure to ultraviolet radiation strongly stimulates melanocyte activity.
* **T**hyroid disorders: Endocrine dysfunction is a significant associated factor.

## Clinical Features
* **Morphology:** Symmetrically distributed, sharply demarcated, brown to grayish-brown macules and plaques with scalloped margins.
* **Distribution:** Primarily affects the photo-exposed convexities of the face. Classic locations include:
    * Malar area (cheeks)
    * Nose
    * Mandibular area
    * Forehead

> [!warning] Diagram Alert
> illustration showing the typical symmetrical malar, centrofacial, and mandibular distribution patterns of melasma on a patient's face

## Diagnosis and Evaluation
Diagnosis is primarily clinical, though assessment of pigment depth is highly useful for determining the prognosis and treatment approach.

* **[[Wood's lamp examination]]:** 
    * **Epidermal Melasma:** Pigment is strongly enhanced (appears more prominent) under the Wood's lamp.
    * **Dermal Melasma:** Pigment does *not* enhance under the Wood's lamp.
    * **Mixed Melasma:** The most common presentation; biopsies usually show a combination of both epidermal and dermal [[melanin]] deposition.

## Differential Diagnosis
| Feature | Melasma | [[Systemic Lupus Erythematosus]] (SLE) Malar Rash |
| :--- | :--- | :--- |
| **Color** | Brown to grayish-brown hyperpigmentation | Red, erythematous rash |
| **Symptoms** | Asymptomatic (purely a cosmetic concern) | Often associated with systemic symptoms (fever, arthralgia, myalgia) |
| **Distribution** | Malar area, forehead, and mandible | Malar area, classically sparing the nasolabial folds |

## Management and Treatment
Management requires a multimodal approach emphasizing photoprotection, topical lightening agents, and strictly supervised procedural interventions if initial therapies fail. Regardless of Wood's lamp findings, a therapeutic trial of hypopigmenting agents is recommended.

### General Measures
* Strict **photoprotection** using broad-spectrum sunscreen and physical barriers.
* Avoidance of known triggers (e.g., discontinuing offending drugs or hormonal therapies if feasible).

### Topical Therapy
* **Kligman's regimen (Gold Standard):** A highly effective triple combination therapy consisting of:
    1. **Hydroquinone:** A tyrosinase inhibitor that decreases melanin production.
    2. **Retinoic acid:** Itself reduces pigmentation and increases the epidermal penetration and efficacy of hydroquinone.
    3. **Corticosteroids:** Reduces pigmentation and mitigates the irritant contact dermatitis frequently caused by hydroquinone and retinoic acid.
* **Other Topical Agents:**
    * [[Azelaic acid]]
    * Kojic acid
    * Topical methimazole

### Systemic Therapy
* **[[Tranexamic acid]]:** Oral administration has emerged as a highly important adjuvant therapy, particularly for refractory melasma.

### Surgical and Procedural Interventions
Procedural therapies are generally reserved for recalcitrant cases due to the risk of paradoxical worsening.
* **Chemical Peeling:** Involves controlled exfoliation of the skin to remove excess epidermal pigment. Overzealous application must be avoided.
    * Glycolic acid (70%)
    * Trichloroacetic acid (TCA) (15–30%)
* **Lasers and Light Devices:** Used with extreme caution, especially in darker skin types, due to the high risk of post-inflammatory hyperpigmentation or punctate leukoderma.
    * Q-switched Nd:YAG laser (1064 nm) at low pulse energy
    * Intense pulsed light (IPL)
    * Fractional carbon dioxide laser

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
