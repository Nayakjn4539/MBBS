---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 515
---

# Acne Vulgaris

#### Definition and Epidemiology
Acne vulgaris is the most common cutaneous manifestation seen during adolescence, affecting over 80% of teenagers. It occurs due to the inflammation and obstruction of the pilosebaceous units. 
*   **Age of onset:** Typically between 12 to 14 years, usually appearing earlier in females.
*   **Resolution:** In about 70% of individuals, the lesions subside by the third decade of life.
*   **Gender distribution:** Affects both sexes equally, though severe forms like nodulocystic acne are more frequently observed in males.

#### Etiology and Pathogenesis
The development of acne vulgaris is multifactorial, primarily involving the pilosebaceous units located in areas with a high density of sebaceous follicles (face, upper chest, and back).

*Mnemonic to remember pathogenesis:* **S O P I**
*   **S**ebum overproduction
*   **O**cclusion of follicle
*   **P**ropionibacterium acnes proliferation
*   **I**nflammatory response

1.  **Increased Sebum Secretion:** During puberty, [[sebaceous glands]] increase in size and secrete more sebum due to enhanced sensitivity to circulating [[androgens]].
2.  **Occlusion of Pilosebaceous Orifice:** The opening of the pilosebaceous follicle becomes obstructed by keratin plugs (microcomedones), leading to the retention of sebum.
3.  **Microbial Colonization:** The retained sebum acts as an excellent culture medium for [[Acne Vulgaris|Propionibacterium acnes]], a normal skin commensal, allowing it to rapidly proliferate.
4.  **Release of Inflammatory Mediators:** The distended follicle eventually ruptures, spilling sebum, bacteria, and inflammatory chemicals into the surrounding dermis, provoking an intense inflammatory response.

> [!warning] Diagram Alert
> Flowchart illustrating the pathogenesis of acne vulgaris from increased androgen sensitivity to follicular rupture and inflammation

#### Clinical Features
Patients classically present with a **polymorphic eruption** occurring on a background of greasy or oily skin. 
*   **Primary lesions:** A mixture of open comedones (blackheads) and closed comedones (whiteheads).
*   **Inflammatory lesions:** Papules, pustules, and nodules.
*   **Sites of predilection:** Predominantly involves the face, upper chest, and back.
*   **Sequelae:** Lesions often heal with residual erythema, hyperpigmentation, or pitted acne scars.

#### Variants of Acne
*   **Infantile acne:** Caused by maternal hormones and presents at birth or early infancy, lasting up to 3 years. It is more common in males and resembles adolescent acne.
*   **[[Acne conglobata]]:** A severe, highly inflammatory form characterized by deep [[abscesses]], large cysts, and intercommunicating sinuses.
*   **Drug-induced acne:** Triggered by medications such as [[Topical and Systemic Corticosteroids|corticosteroids]], androgens, antitubercular drugs, and [[anticonvulsants]] (e.g., [[Phenytoin]]). It characteristically presents as a monomorphic eruption of papules or pustules.

#### Management
**General Measures**
*   Advise the patient to use pH-balanced syndets (synthetic detergents) for facial cleansing.
*   Avoid oil-based skin care products and cosmetics.
*   Dietary restrictions are generally not warranted.

**Specific Pharmacological Therapy**
Treatment is tailored according to the clinical severity and predominant lesion type. 

| Severity | Predominant Lesion | Drug of Choice / Treatment Strategy |
| :--- | :--- | :--- |
| **Mild** | Comedonal | Topical retinoids (e.g., retinoic acid, adapalene). |
| **Mild** | Papulopustular | Topical retinoids or benzoyl peroxide. Oral antibiotics may be added if necessary. |
| **Moderate** | Papulopustular or Nodular | Oral antibiotics (e.g., [[minocycline]], [[erythromycin]]) + topical retinoids and/or benzoyl peroxide.<br><br>*In girls:* Oral antiandrogens + topical retinoids. |
| **Severe** | Nodular or Acne conglobata | Oral retinoids (e.g., Isotretinoin).<br>*Note:* In girls, pregnancy must be strictly ruled out before prescribing Isotretinoin or [[Antibacterials that Cause misreading of m-RNA\|Tetracycline]] due to teratogenicity, and it must be used under strict supervision.<br><br>*In girls:* Oral antiandrogens + topical retinoids. |

*Note on mechanism of actions:* 
*   **Topical retinoids** (e.g., [[tretinoin]]): Anti-inflammatory, comedolytic, and reduce follicular proliferation.
*   **Benzoyl peroxide**: Acts as a topical antiseptic/antibacterial agent.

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
