---
status: pending
tags: []
subject: Dermatology
topic: Hair Disorders
up: 208
---

# Cicatricial Alopecia

### Cicatricial Alopecia (Scarring Alopecia)

Cicatricial alopecia represents a group of highly destructive hair disorders characterized by the permanent destruction of the hair follicle and its replacement with fibrous tissue. This results in irreversible hair loss with a complete loss of follicular ostia on the scalp surface. Because the disease course is progressive, aggressive and early intervention is mandatory to prevent permanent disfigurement. 

#### Classification of Cicatricial Alopecia
A helpful way to categorize these conditions is based on the predominant inflammatory infiltrate damaging the hair follicle:

*   **Lymphocyte-mediated disorders:** [[Cicatricial Alopecia#Lichen Planopilaris|Lichen planopilaris]], Pseudopelade of Brocq, and Discoid lupus erythematosus.
*   **Neutrophil-mediated (suppurative) disorders:** Folliculitis decalvans, Dissecting cellulitis of the scalp, and Folliculitis keloidalis nuchae.

> **Mnemonic for Classification:**
> *   **L L P** for **L**ymphocytic: **L**upus (Discoid), **L**ichen planopilaris, **P**seudopelade of Brocq.
> *   **F D A** for Neutrophilic/Suppurative: **F**olliculitis decalvans, **D**issecting cellulitis, **A**cne keloidalis nuchae.

#### Diagnostic Approach to Scarring Alopecia
Accurate diagnosis hinges on a synthesis of clinical evaluation, dermoscopy, and strategic histopathological sampling.

*   **Clinical Evaluation:** Look for the absence of follicular markings, erythema, scaling, and the specific distribution of hair loss. Dermoscopy helps identify active inflammation to guide the biopsy site.
*   **Biopsy Technique:** 
    *   Perform a 4-mm punch biopsy parallel to the direction of hair growth, extending deep into the subcutaneous fat.
    *   The biopsy must be taken from a well-established, active lesion, rather than the advancing edge.
*   **Histopathology Sectioning:** Using both vertical and transverse (horizontal) sectioning maximizes the diagnostic yield. The **Tyler technique** involves bisecting a single specimen vertically, then taking one half and bisecting it transversely 1 mm above the fat, allowing comprehensive evaluation of both follicular architecture and depth of inflammation.

> [!warning] Diagram Alert
> Algorithm or flowchart detailing the diagnostic workup of cicatricial alopecia, including dermoscopy-guided biopsy selection and the steps of the Tyler technique for sectioning.

---

### Specific Lymphocytic Disorders

#### Lichen Planopilaris
Lichen planopilaris is a follicular variant of [[lichen planus]] that exclusively targets the pilosebaceous units.
*   **Clinical Features:** Patients present with acuminate, hyperkeratotic follicular papules primarily affecting the scalp, which display a characteristic perifollicular blue-grey hue. Progressive scarring leads to patchy areas of baldness with marked [[atrophy]].
*   **Variant:** **Graham-Little-Piccardi-Lassueur syndrome** is a unique presentation characterized by the triad of:
    1.  Cicatricial alopecia of the scalp.
    2.  Follicular keratotic lesions on the glabrous skin.
    3.  Noncicatricial alopecia affecting the axillae and groins.
*   **Management:** Treatment utilizes potent Corticosteroids (e.g., clobetasol propionate 0.05% under occlusion) or intralesional injections of triamcinolone acetonide.

#### Pseudopelade of Brocq
This condition often represents the non-inflammatory end-stage of other cicatricial alopecias (such as lichen planopilaris or discoid lupus erythematosus) but can occur idiopathically.
*   **Clinical Features:** Presents as asymptomatic, flesh-colored, bald macules or plaques, most often involving the parietal scalp in adults. As the lesions coalesce, they create highly irregular, atrophic patches classically described as a **"footprints in the snow" appearance**.
*   **Pathology:** The irreversible alopecia is driven by the targeted destruction of hair follicular stem cells located near the insertion of the arrector pili muscle (bulge region). Histologically, a widened, sclerotic fibrous tract is identified. 

> [!warning] Diagram Alert
> Illustration comparing the clinical presentation of "footprints in the snow" seen in Pseudopelade of Brocq with the localized scarring plaques of Discoid Lupus Erythematosus.

---

### Specific Neutrophilic / Suppurative Disorders

#### Folliculitis Decalvans
A highly destructive, neutrophil-mediated inflammatory condition.
*   **Clinical Features:** Characterized by recurrent crops of follicular pustules and crusting that expand centrifugally. Over time, the persistent inflammation leaves behind smooth, scarred areas that closely mimic the end-stage appearance of pseudopelade of Brocq.
*   **Management:** Early and aggressive antibiotic therapy is necessary to halt the progression of the suppurative destruction.

#### Dissecting Cellulitis of the Scalp (Perifolliculitis Capitis Abscedens et Suffodiens)
This severe suppurative disease primarily affects the vertex and occipital scalp. It is widely recognized as the scalp manifestation of the **follicular occlusion tetrad**, which includes [[acne conglobata]], [[hidradenitis suppurativa]], and pilonidal cysts.
*   **Clinical Features:** Characterized by boggy, fluctuant, purulent nodules and interconnected sinus tracts that discharge purulent material. This robust inflammatory response inevitably results in profound scarring alopecia. 
*   **Management:**
    *   **Medical:** Systemic antibiotics in combination with [[Topical and Systemic Corticosteroids|corticosteroids]] can alleviate acute flares. Other documented systemic options include isotretinoin, oral quinolones, or biologic therapies such as [[adalimumab]].
    *   **Surgical:** Interventions include marsupialization, excision of the sinus tracts, Nd:YAG laser hair removal, or, in recalcitrant cases, complete scalpectomy.

### Comparison of Key Features in Cicatricial Alopecia

| Feature | Lichen Planopilaris | Pseudopelade of Brocq | Dissecting Cellulitis of the Scalp | Folliculitis Decalvans |
| :--- | :--- | :--- | :--- | :--- |
| **Primary Infiltrate** | Lymphocytic | Lymphocytic (or none in late stages) | Neutrophilic/Mixed | Neutrophilic |
| **Key Clinical Signs** | Hyperkeratotic papules, perifollicular blue-grey hue | "Footprints in the snow" pattern, flesh-colored patches | Boggy, fluctuant nodules, interconnecting sinus tracts | Expanding follicular pustules and crusting |
| **Associated Syndromes** | Graham-Little-Piccardi-Lassueur syndrome | End-stage of other fibrosing alopecias | Follicular occlusion tetrad | None typically |
| **Primary Therapy** | Topical corticosteroids, intralesional triamcinolone | Treatment of underlying active disease (if any) | Systemic antibiotics, isotretinoin, scalpectomy | Early antibiotic therapy |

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
