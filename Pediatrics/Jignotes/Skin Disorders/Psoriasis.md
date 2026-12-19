---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 520
---

# Psoriasis

**Definition and Epidemiology**
Psoriasis is a common, chronic inflammatory skin disease mediated by an abnormality in [[T cells]]. Around 1-3% of children are affected by this condition, and approximately 25% of all affected individuals develop their first skin lesions during childhood. 

**Etiology and Pathogenesis**
The pathogenesis of psoriasis involves a complex interplay of genetic predisposition and environmental influences.
*   **Genetic Factors:** Multiple genes, specifically the PSORS1-8 genes, are implicated in the development of the disease. Type I chronic plaque psoriasis (which has its onset in childhood or adolescence) is strongly associated with the HLA-CW6 haplotype, features a positive family history, and tends to have a more severe and prolonged course.
*   **Environmental Triggers:** Outbreaks or exacerbations can be precipitated by physical trauma, psychological stress, certain medications, and infections (most notably streptococcal tonsillitis, which frequently triggers the guttate form).

**Clinical Features and Subtypes**
The clinical presentation and distribution of psoriasis in children can be highly variable depending on the age of the patient and the specific subtype.

**1. [[Psoriasis|Chronic Plaque Psoriasis]]**
*   **Morphology:** This classic form presents as well-demarcated, indurated, round, red, raised papules or plaques that are surmounted by a silvery-grey scale.
*   **Distribution:** Lesions are typically distributed in an approximately symmetrical pattern, frequently affecting the scalp, elbows, knees, lumbosacral area, and the extensor surfaces of the limbs. In younger children (under 10 years of age), the distribution may mimic seborrhoeic eczema, predominantly affecting the scalp, ears, and the napkin (diaper) area. In older children, the periumbilical area is also frequently involved.
*   **Key Clinical Signs:** 
    *   **Grattage test:** Gently scraping the lesion with a glass slide accentuates the visibility of the silvery scales.
    *   **Auspitz sign:** Further scraping removes the scale to reveal a glistening white membrane; if this membrane is peeled off, characteristic punctate bleeding points appear.
    *   **Koebner phenomenon (Isomorphic phenomenon):** New psoriatic lesions develop symmetrically at sites of physical trauma or skin injury.

> [!warning] Diagram Alert
> Illustration showing the classic extensor distribution of psoriasis plaques on elbows and knees, and a magnified step-by-step view of the Grattage test leading to the Auspitz sign

**2. Guttate Psoriasis**
*   This form is particularly common in children and adolescents and often erupts following a throat infection, such as streptococcal pharyngitis.
*   It is characterized by crops of multiple small, drop-like erythematous scaly papules that are predominantly scattered across the trunk.
*   The lesions may clear completely after an episode or gradually evolve into a chronic relapsing plaque psoriasis.

**3. Pustular Psoriasis**
*   Although rare in childhood, it can present as annular pustular psoriasis.
*   It features a subacute onset of fiery red erythema topped with clusters of very superficial, creamy white pustules that merge to form circinate or annular lesions.
*   Infantile and juvenile pustular psoriasis variants exist and generally run a benign course, though they are frequently misdiagnosed as [[seborrheic dermatitis]] or napkin dermatitis.

**Associated Features**
*   **Nail changes:** Involvement of the nails is common and presents as coarse irregular pits (nail pitting), thickening of the nail plate, subungual hyperkeratosis, separation of the nail from the bed ([[onycholysis]]), oil spots, and discoloration.
*   **Juvenile Psoriatic Arthritis:** Approximately 10% of psoriasis patients experience joint involvement. It is characterized by small and large joint arthritis, typically involving the distal interphalangeal joints. It often presents with [[Sickle Cell disease|dactylitis]] (a sausage-like swelling of an entire digit) and the risk of developing [[Anterior Uveitis|uveitis]] is minimal. The arthritis may precede, accompany, or follow the cutaneous manifestations. 

**Management and Treatment**
Psoriasis is a chronic, relapsing condition without a definitive cure; therefore, treatment is primarily aimed at symptom control. Parents and children must be counseled about the chronic nature of the disease.

**General Measures**
*   Consistent use of moisturizers and [[emollients]].
*   Beneficial exposure to the sun.

**Medical Therapies**
Treatment selection depends heavily on the extent and severity of the disease:

| Disease Type / Severity | First-Line Therapies | Second-Line / Alternative Therapies |
| :--- | :--- | :--- |
| **Localized Psoriasis (<10% BSA)** | Topical coal tar (1%) combined with 1% salicylic acid; Topical vitamin D analogues (e.g., [[calcipotriol]]); Emollients. | Short courses of [[Corticosteroids\|topical corticosteroids]] combined with salicylic acid. |
| **Extensive Psoriasis (>10% BSA)** | Narrowband UVB phototherapy (used in short courses, typically for severe cases over 14 years of age). | Disease-modifying drugs: [[Methotrexate]] is the first-line systemic agent; [[Cyclosporine\|Cyclosporine A]] (if MTX is not tolerated); Acitretin (a Vitamin A analogue, but avoided in girls due to high teratogenic potential). PUVA (contraindicated in children <10 years). |
| **Facial and Flexural Lesions** | Mild topical corticosteroids, Emollients, Topical [[tacrolimus]] or pimecrolimus. | Coal tar preparations. |
| **Guttate Psoriasis** | Antibiotics (to treat underlying streptococcal triggers) and emollients. | Narrowband UVB, Methotrexate, [[Cyclosporine]], PUVA. |

*Note on Systemic Therapy:* The use of second-line systemic agents precludes the concurrent use of UV phototherapy due to the significantly increased risk of developing skin cancer. 

**Third-Line Biologic Therapy**
For severe, refractory disease, biologic therapy utilizing monoclonal antibodies is reserved for third-line treatment. Approved agents for pediatric psoriasis include [[Etanercept]], [[adalimumab]], [[infliximab]], and ustekinumab.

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
