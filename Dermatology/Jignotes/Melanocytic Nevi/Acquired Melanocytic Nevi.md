---
status: pending
tags: []
subject: Dermatology
topic: Melanocytic Nevi
up: 276
---

# Acquired Melanocytic Nevi

### Definition and Etiology

- **Definition:** Common, benign clustered proliferations of `melanocytes known as `nevus cells. These cells are immature `melanocytes` occurring in abnormal numbers and sites within the skin, lacking dendritic processes but otherwise structurally similar to normal pigment-producing cells.
- **Epidemiology:** Extremely common; the average white-skinned Caucasian has roughly 16 nevi scattered over the skin surface.
- **Etiology:**
  - _Genetics:_ There is a strong familial tendency suggesting a genetic factor.
  - _Hormonal Influence:_ There is a sharp increase in the number of nevi during adolescence, pregnancy, or secondary to estrogen therapy.
  - _Onset:_ Typical acquired lesions usually appear between the ages of 3 and 18 years.

> [!warning] Diagram Alert
> illustration showing the normal distribution of melanocytes in the basal layer versus clustered nevus cells forming nests in the epidermis and dermis

### Clinical Evolution and Classification

Acquired `melanocytic nevi` undergo a predictable course of clinical and histological maturation.

| Nevus Type            | Clinical Features                                                                                                                                                                                           | Histological Location                                                                        |
| :-------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------- |
| **Junctional nevus**  | Most common in children. Sharply circumscribed, 1–6 mm, flat brown `macules. May show marked color variation within a single lesion as pigment follows skin markings. Common on palms, soles, and genitals. | Nests of `nevus cells` localized strictly at the `dermoepidermal junction.                   |
| **Compound nevus**    | An intermediate stage in evolution. Presents as dome-shaped, pigmented `nodules. Most have a smooth surface, but larger lesions can be warty.                                                               | Nests of `nevus cells` present at both the `dermoepidermal junction` and within the `dermis. |
| **Intradermal nevus** | Represents the end-stage of evolution. Often skin-colored or light brown, dome-shaped, and sometimes pedunculated.                                                                                          | Nests of `nevus cells` are exclusively located within the `dermis`.                          |

### Clinical Features of Benign Nevi

- **Size:** Generally $\le$ 6 mm in diameter.
- **Color:** Perfectly uniform pigmentation.
- **Texture:** Flaccid epidermis.
- **Border:** Smooth and uniform.
- **Course:** Unchanging in size and color over long periods, maintaining a predictable maturation pattern.
- **Special Presentations:**
  - Eruptive nevi may occur suddenly in association with bullous diseases, severe sunburn, immunosuppression, or sulfur mustard gas exposure.
  - The **Cheetah phenotype** refers to patients who present with >100 uniform, dark-brown to black pigmented `macules` that are $\le$ 4 mm in size.

### Histopathology of Benign Nevi

- **Architecture:** Well-circumscribed with orderly nests of benign `nevus cells`. Nests at the `dermoepidermal junction` tend to be round-to-oval, equidistant from one another, and situated at the tips and sides of the `rete ridges.
- **Maturation:** `Nevus cells` show characteristic maturation; they become progressively smaller and more "neuroid" (nerve-like) as they descend deeper into the `dermis`.
- **Pigmentation Gradient:** Melanin pigment is most prominent at the junction and progressively decreases deeper in the lesion.
- **Base Dispersion:** Individual `melanocytes` disperse as single cells at the deep base of the lesion.
- **Acral Nevi:** On palms and soles, the rete pattern follows the dermatoglyphs (fingerprint folds), with nests running along the `rete ridges`.

> [!warning] Diagram Alert
> cross-sectional histological flowchart demonstrating the orderly maturation of nevus cells from the dermoepidermal junction down into the deep dermis

### Differential Diagnosis

Acquired `melanocytic nevi` must be differentiated from other similarly pigmented lesions:

- **[[Seborrheic keratosis]]** / **Basal cell papilloma**: Brown, warty, "stuck-on" appearance with keratin plugs.
- **[[Dermatofibroma]]** / **Histiocytoma**: Firm, light brown nodule that dimples on lateral pressure.
- **Pigmented basal cell carcinoma**: Smooth, pigmented nodule, often with rolled pearly edges and surface telangiectasia.
- **[[Malignant melanoma]]**: Enlarging, irregular, with variegate pigmentation.

### Warning Signs of Malignant Transformation

Recognizing the transition of a benign nevus to `malignant melanoma` is critical. Changes warranting immediate biopsy include:

**Mnemonic: ABCDE criteria for Melanoma**

- **A - Asymmetry**: One half of the pigmented nodule does not match the other.
- **B - Border irregularity**: Edges are ragged, notched, scalloped, or blurred.
- **C - Color variegation**: Presence of different shades (especially red, white, or blue) within the same lesion.
- **D - Diameter**: Size > 6 mm (though melanomas can sometimes be smaller).
- **E - Elevation/Evolution**: Irregular elevation, or a mole that is palpably thickening, or showing surface changes (scaling, erosion, oozing, crusting, ulceration, or bleeding).

- **Ugly duckling sign**: In a patient with multiple nevi, most moles share a similar "signature pattern." Any nevus that stands out and looks distinctly different from the rest should be highly suspected of malignancy and considered for biopsy.
- **Hutchinson's sign**: Pigmentation spreading from the `nail matrix onto the proximal nail fold is an important indicator of potential subungual melanoma.
- **Symptoms:** Development of new pain, itch, or tenderness in a previously stable lesion.

### Management and Biopsy Principles

- **Observation:** Most benign acquired nevi can be left alone without surgical intervention.
- **Indications for Removal:**
  - Clinical suspicion of [[Human Papillomavirus - Epidermodysplasia Verruciformis#Malignant Transformation|malignant transformation]] (e.g., changes meeting the ABCDE criteria).
  - Chronic irritation (e.g., located on the neckline, beltline, or shaving areas) where it is repeatedly traumatized.
  - Lesions located in areas that are impractical to observe routinely.
  - Cosmetically disfiguring lesions causing patient distress (e.g., facial lesions).
  - Any solitary, darkly pigmented lesion appearing on the oral or genital `mucous membrane, as benign nevi are extremely uncommon in these locations.
- **Surgical Techniques:**
  - _Excisional biopsy_: The procedure of choice for any lesion suspicious for `malignant melanoma`. The entire lesion should be completely removed with a 1–3 mm margin of normal skin for proper histological evaluation.
  - _Shave excision_: Only suitable for unquestionably benign, raised, dome-shaped `intradermal nevi. The lesion is shaved flush with the skin surface, and the raw base is lightly cauterized.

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
