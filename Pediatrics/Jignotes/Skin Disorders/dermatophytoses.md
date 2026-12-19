---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 539
---
# dermatophytoses

### Etiology and Pathogenesis

Dermatophytoses are superficial fungal infections of the skin, hair, or nails caused by three main genera of dermatophytes:
*   ***[[Trichophyton]]*** (e.g., *Trichophyton tonsurans*, *Trichophyton rubrum*, *Trichophyton soudanese*, *Trichophyton violaceum*, *Trichophyton schoenleinii*)
*   ***[[Microsporum]]*** (e.g., *Microsporum canis*)
*   ***[[Epidermophyton]]***

The sources of infection can be from humans (anthropophilic organisms), animals such as cattle or pets (zoophilic organisms), or soil.

---

### Nomenclature and Clinical Features

The infections are named clinically according to the anatomical site affected. 

#### 1. [[Tinea Corporis]] (Body Ringworm)
*   **Distribution:** Extends across the trunk, often originating in the groin or axillae.
*   **Presentation:** Characterized by itchy, erythematous annular plaques or polycyclic plaques.
*   **Morphology:** Exhibits a clear center with an active edge demonstrating papulovesiculation and scaling. 
*   **Complication:** If mistakenly diagnosed as [[Acute Eczematous Dermatitis|eczema]] and treated with Corticosteroids, it loses its classic appearance, a condition referred to as **Tinea incognito**.

#### 2. [[Tinea Capitis]] (Scalp Ringworm)
Presents primarily in three distinct clinical patterns:
*   **Non-inflammatory (Epidemic type):** Caused by anthropophilic organisms. Presents as well-circumscribed, itchy alopecic patches where the hair breaks off easily, leaving scaling. Can spread rapidly causing epidemics.
*   **Inflammatory (Kerion):** Caused by zoophilic organisms. Presents as a highly inflamed, boggy swelling of the scalp. Features include painful, tender nodules, pustules, oozing, and crusting. The hair is easily pluckable without pain. It is frequently associated with occipital lymphadenopathy and is commonly misdiagnosed as a bacterial abscess. If untreated, it causes scarring alopecia and permanent hair loss.
*   **Favus:** Caused by *Trichophyton schoenleinii*. Presents with thick, yellowish, foul-smelling cup-shaped crusts along with severe matting of hair.

#### 3. [[Tinea Pedis]] (Athlete's Foot)
*   **Distribution:** Toe webs are most commonly affected, but it may extend over the sole of the foot.
*   **Presentation:** Shows intensely itchy, moist, white, "blotting-paper" like macerated skin. 

#### 4. Tinea Unguium (Nail Infection)
*   **Presentation:** The nails become thickened, yellowish, and crumbly.

#### 5. Other Sites
*   **[[Tinea Cruris]]:** Affects the groin.
*   **[[Tinea Manuum]]:** Affects the hands.

> [!warning] Diagram Alert
> Flowchart detailing the clinical classification of Tinea infections based on the anatomical site of involvement and progression of morphology

---

### Diagnosis and Investigations

The diagnosis is primarily clinical but should be confirmed via laboratory investigations to identify the exact species, trace the source, and guide systemic therapy. 

*   **Samples:** Skin scrapings, nail clippings, or plucked hairs from the active edge of the lesion.
*   **Microscopy (KOH test):** Examination using potassium hydroxide (KOH) reveals characteristic fungal hyphae and spores.
*   **Fungal Culture:** Essential for speciation, which is especially important in Tinea capitis to distinguish between *Trichophyton* and *Microsporum* species.
*   **[[Wood's lamp examination]]:** Examination under ultraviolet light may show a characteristic green fluorescence depending on the infecting organism. Extremely useful for rapid screening during epidemics.

---

### Treatment and Management

Management depends on the site, extent, and severity of the infection.

#### General Measures
*   Identify and eliminate the source of infection (human, animal, or soil).
*   If from a family pet, veterinary examination and treatment are mandatory.
*   For Tinea capitis, avoid sharing combs, hairbands, hats, or cuddly toys. Washing with ketoconazole shampoo reduces transmission. 

#### Pharmacological Therapy

| Type of Infection | Primary Treatment Modality | Specific Agents and Duration |
| :--- | :--- | :--- |
| **Localized Skin Infections** (Tinea corporis, Tinea pedis, Tinea cruris) | Topical Therapy | Topical imidazoles (e.g., [[clotrimazole]], [[miconazole]], [[ketoconazole]]) as creams or lotions. |
| **Widespread/Recurrent Skin Infections** | Systemic Antifungal Therapy | Oral [[terbinafine]] (for 2–6 weeks) or oral griseofulvin (for 4–8 weeks). [[Itraconazole]] is frequently used due to emerging terbinafine resistance. |
| **Tinea Capitis** (always requires systemic therapy) | Systemic Antifungal Therapy | **Griseofulvin**: 15 mg/kg/day (ultramicronized form) for 6 weeks (extended to 8 weeks for Kerion).<br>**Terbinafine**: 5 mg/kg/day for 4–8 weeks (effective for *Trichophyton* species, but lacks efficacy for *Microsporum*; has an unpleasant aftertaste and is unlicensed in children in some regions but widely used).<br>**Itraconazole**: Used for shorter alternative regimens. |
| **Tinea Unguium** | Systemic Antifungal Therapy | Long-term systemic treatment is necessary, typically lasting 3–6 months or longer. |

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
