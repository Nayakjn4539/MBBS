---
status: pending
tags: []
subject: Dermatology
topic: Eczema And Dermatitis
up: 21
---

# Seborrheic Dermatitis

### Definition and Pathogenesis
Seborrheic dermatitis is a common, chronic, and relapsing endogenous [[Acute Eczematous Dermatitis|eczema]] (dermatitis). 
*   **Etiology/Triggers:** It is generally considered a constitutional [[Atopic Dermatitis|dermatitis]]. There is a noted association with the overgrowth of Pityrosporum yeast (the yeast phase of Malassezia species), which resides as normal flora in the pilosebaceous follicles. 
*   **Histopathology:** As an eczematous dermatitis, it exhibits varying degrees of spongiosis (intercellular edema within the epidermis). It typically demonstrates hyperkeratosis (thickening of the stratum corneum) and parakeratosis (retention of nuclei in the stratum corneum), which clinically manifests as scaling.

### Clinical Features
The clinical presentation is highly characteristic based on morphology and distribution:
*   **Morphology:** Presents as well-demarcated, mildly indurated erythematous plaques. 
*   **Scales:** The plaques are characteristically surmounted by typical yellowish, greasy, and greyish-white scales.
*   **Symptoms:** Pruritus (itching) is usually present but is moderate, typically less severe than that seen in atopic dermatitis or [[allergic contact dermatitis]].

### Sites of Predilection
The distribution classically targets areas rich in sebaceous glands, often described as a "shower bath" or centrocorporeal distribution.
*   **Head and Face:** Scalp, eyebrows, forehead, nasolabial angle, and retroauricular areas. 
*   **Trunk:** Sternal region (presternal) and interscapular region.
*   **Flexures:** In obese individuals, the intertriginous folds of the trunk (such as the groin, axillae, and inframammary regions) are frequently involved.

> [!warning] Diagram Alert
> illustration showing the classical shower bath distribution of seborrheic dermatitis on the scalp, central face, presternal, and interscapular areas

### Special Clinical Variants
1.  **Infantile Seborrheic Dermatitis:** Occurs in infants and frequently involves the scalp (cradle cap) and the napkin (diaper) area. In the napkin area, it presents as scaling, red areas within the skin folds that often "overflow" onto the surrounding skin, and in severe cases, the scalp, face, and neck may also be affected. The yeast *[[Candida albicans]]* has been claimed to be involved in this erosive napkin variant, though this remains unconfirmed.
2.  **HIV/AIDS-Associated Seborrheic Dermatitis:** Always suspect and rule out underlying [[HIV  AIDS|HIV infection]] if a patient presents with seborrheic dermatitis that is sudden in onset, exceptionally severe, widespread, recurrent, and recalcitrant to standard treatment.

---

**Mnemonic to remember Seborrheic Dermatitis: SEBORRHEA**
*   **S**calp and Sternal region predilection
*   **E**rythematous, moderately itchy plaques
*   **B**ody folds (intertriginous) involvement in obese patients
*   **O**ily, yellow, greasy scales
*   **R**etroauricular and nasolabial folds
*   **R**ule out HIV in severe, recalcitrant cases
*   **H**istology shows spongiosis and parakeratosis
*   **E**ndogenous eczema
*   **A**ntifungals (topical) combined with low-potency steroids for treatment

---

### Differential Diagnosis
It is crucial to differentiate seborrheic dermatitis from other papulosquamous and eczematous disorders.

| Feature | Seborrheic Dermatitis | [[Psoriasis]] |
| :--- | :--- | :--- |
| **Plaque Induration** | Less indurated, slightly raised. | Highly indurated, thick, well-defined. |
| **Scale Morphology** | Greasy, yellowish or grayish-white. | Dry, silvery-white, lamellar/micaceous. |
| **Auspitz Sign** | Negative (no pinpoint bleeding on scale removal). | Positive (pinpoint bleeding spots on grattage). |
| **Distribution** | Face (nasolabial, eyebrows), scalp, sternal, flexures. | Pressure points (elbows, knees), scalp, lower back. |
| **Spillage/Margins** | Tends to have diffuse margins with spillage onto the neck and forehead. | Sharply defined, clear-cut margins. |

**Other differentials include:**
*   **[[Tinea Capitis]]:** Can mimic scalp involvement. Distinguished by noncicatricial [[Alopecia Areata|alopecia]], broken hairs, and demonstration of fungal elements via potassium hydroxide scraping.
*   **[[Langerhans Cell Histiocytosis]] (Letterer-Siwe disease):** Has a seborrheic distribution in infants, but presents with greasy, yellow-brown scaly papules that are frequently purpuric, along with systemic involvement.
*   **Candidal Intertrigo:** Presents in flexures but usually has frayed edges, deeper erythema, and hallmark satellite pustules. 

### Complications
*   Secondary bacterial infection, most notably on the scalp.
*   Superadded candidal infection when the flexures are heavily involved.
*   May rarely progress to generalized [[erythroderma]] (exfoliative dermatitis).

### Treatment and Management
Routine investigations are usually unnecessary as diagnosis is clinical, unless an underlying [[Acquired Immunodeficiency Syndrome|immunodeficiency]] is suspected.
*   **Scalp Lesions:** Regular washing with targeted shampoos. Selenium sulfide shampoo or ketoconazole shampoo left on the scalp for 5 minutes, 3 to 4 times a week, is highly effective.
*   **Skin and Flexural Lesions:** 
    *   The mainstay of topical treatment is a combination of a weak topical corticosteroid and a broad-spectrum antimicrobial/antifungal agent, such as an imidazole (e.g., [[miconazole]] or [[clotrimazole]]) applied twice daily.
    *   Potent Corticosteroids should generally be avoided, especially on the face. 
*   **Refractory Cases:** Systemic agents are rarely required unless the condition is exceptionally severe or associated with generalized erythroderma.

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
