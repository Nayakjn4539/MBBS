---
status: pending
tags: []
subject: Dermatology
topic: Eczema And Dermatitis
up: 25
---

# Lichen Simplex Chronicus

### Lichen Simplex Chronicus (LSC)

**Definition and Synonyms**
* Also known as circumscribed neurodermatitis or simply neurodermatitis.
* A chronic eczematous condition resulting from long-term, chronic rubbing and scratching, often performed more vigorously than a normal pain threshold would permit.

**Etiology and Pathophysiology**
* **Primary trigger**: Induced by a persistent itch-scratch cycle caused by excessive scratching in predisposed individuals.
* **Underlying conditions**: The lichenification may originate on seemingly normal skin, but it is frequently superimposed on a pre-existing skin disease such as an atopic diathesis, [[allergic contact dermatitis]], or ringworm.
* **Psychological factors**: The condition can be exacerbated by tension and anxiety, leading to compulsive rubbing and scratching.

**Clinical Features**
* **Symptoms**: Characterized primarily by paroxysmal pruritus (intense, intermittent itching) that provokes extreme scratching.
* **Morphology**:
  * Displays classic lichenification: The skin becomes visibly thickened and leathery.
  * Presents as a single, or occasionally multiple, lichenified plaque.
  * Exaggerated normal markings of the skin form a crisscross pattern, creating a mosaic composed of flat-topped, shiny, smooth quadrilateral facets.
  * May have profuse and psoriasiform scaling, or develop a secondary bacterial infection with noticeable crusting.
* **Distribution and Sites of Predilection**:
  * **Women**: Classically affects the nape of the neck.
  * **Men**: Commonly involves the lower legs and ankles.
  * **Both sexes**: Frequently affects the anogenital region (including the [[vulva]], scrotum, and perianal region), which leads to severe pruritus ani and [[Pruritus Vulva#Pruritus Vulvae|pruritus vulvae]].
  * **Other typical sites**: Extensor surfaces of the forearms, upper thighs, retroauricular folds, and the sides of the neck.

*Mnemonic for common sites of LSC: **NAPE***
* **N**eck (nape, especially in women)
* **A**nogenital region (scrotum, vulva, perianal)
* **P**opliteal and other extensor extremities (lower legs, forearms)
* **E**ars (retroauricular folds)

> [!warning] Diagram Alert
> a close-up clinical photograph showing a well-demarcated, thickened, hyperpigmented plaque with exaggerated skin markings on the nape of the neck

**Histopathology**
* Marked hyperkeratosis is characteristically present.
* Marked acanthosis occurs alongside hyperplasia of all components of the [[epidermis]].
* Irregular lengthening and downward projection of the rete ridges.
* A chronic inflammatory infiltrate is concentrated in the dermis.
* Prominent proliferation of [[Leprosy|Schwann cells]] can be demonstrated using silver impregnation techniques.

**Differential Diagnosis**

| Feature | Lichen Simplex Chronicus | [[Lichen Planus]] | [[Psoriasis]] |
| :--- | :--- | :--- | :--- |
| **Primary Lesion** | Thickened, leathery lichenified plaque resulting directly from scratching. | Discrete, polygonal, flat-topped, violaceous (purple) papules. | Erythematosquamous plaques with lamellated, silvery-white scales. |
| **Surface Marks** | Exaggerated normal skin markings forming a crisscross pattern. | Traversed by fine white lines known as Wickham's striae. | [[Psoriasis\|Auspitz's sign]] is positive (pinpoint bleeding points upon removal of scales). |
| **Common Sites** | Nape of neck, lower legs, anogenital region, extensor forearms. | Flexor aspects of wrists, lumbar region, ankles, genitalia. | Extensor surfaces (elbows, knees), scalp, sacrum. |

**Treatment and Management**
* **Patient Education**: It is paramount to educate the patient to stop scratching entirely; abstaining from the physical trauma of scratching is necessary for the lesion to resolve. Even moderate rubbing can be sufficient to perpetuate the changes.
* **Topical Therapy**:
  * **First-line options**: High-potency Corticosteroids (e.g., clobetasol propionate 0.05%, fluocinolone acetonide 0.025%) applied locally, often combined with keratolytics under occlusion to break the cycle and maximize absorption.
* **Intralesional Therapy**:
  * Intralesional injections of a triamcinolone acetonide suspension (2.5–5 mg/mL) injected weekly.
  * *Caution*: Injecting the suspension too superficially invites twin risks of epidermal atrophy, dermal atrophy, and depigmentation that may last for months. Also, never inject into infected lesions to prevent subsequent abscess formation.
* **Systemic Medications**:
  * Oral antihistamines (e.g., promethazine hydrochloride, hydroxyzine, pheniramine maleate) are given to significantly relieve pruritus and help patients abstain from scratching.
  * Tranquilizers (e.g., [[Anticonvulsants#Diazepam|diazepam]]) may be given at bedtime to relieve tension and prevent compulsive nocturnal rubbing and scratching.
* **Refractory and Severe Cases**:
  * Botulinum toxin A injections may be curative in resistant cases.
  * Complete occlusion utilizing an Unna boot may be applied to physically prevent scratching and definitively break the cycle.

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
