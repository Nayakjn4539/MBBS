---
status: pending
tags: []
subject: Dermatology
topic: Papulosquamous Disorders
up: 31
---

# Erythroderma

### Erythroderma (Exfoliative Dermatitis)

Erythroderma, also referred to as exfoliative dermatitis, is an extreme state of skin irritation and inflammation affecting the whole or almost the entire skin surface, typically defined as involving greater than 90% of the [[Normal maintenance fluid and electrolyte requirements|body surface area]]. It is conceived as a secondary reactive process that can be triggered by a wide variety of underlying dermatological or systemic conditions. 

Because of the severe destruction of the cutaneous barrier, the condition leads to massive loss of fluids, [[Normal maintenance fluid and electrolyte requirements\|electrolytes]], and [[Protein|proteins]], potentially culminating in life-threatening metabolic derangements similar to those seen in severe burns.

---

### Etiology and Pathogenesis

The underlying causes of erythroderma are diverse. While the clinical presentation is uniform, identifying the exact trigger is critical for targeted therapy.

**Mnemonic to remember the causes of Erythroderma: M A P L E S**
*   **M**edications (Drug-induced)
*   **A**topic dermatitis
*   **P**soriasis & **P**ityriasis rubra pilaris (PRP)
*   **L**ymphoma & **L**eukemia
*   **E**czematous dermatoses (e.g., Contact dermatitis, Seborrheic dermatitis)
*   **S**taphylococcal scalded skin syndrome (SSSS) & **S**cabies (Norwegian)

#### Common Etiological Categories

| Etiological Category | Specific Examples & Notes |
| :--- | :--- |
| **Pre-existing Dermatoses** | • [[Psoriasis]]: Can be triggered by the vigorous use of tar ointment or withdrawal of systemic steroids.<br>• [[Atopic dermatitis]].<br>• [[Seborrheic dermatitis]].<br>• [[Acute Eczematous Dermatitis\|Contact dermatitis]] (especially airborne).<br>• [[Pityriasis rubra pilaris]]. |
| **Drug-Induced** | • Antituberculous drugs: [[Isoniazid]], thiacetazone, [[streptomycin]].<br>• Antirheumatic-antipyretics: Phenylbutazone.<br>• [[Sulfonamides]]: e.g., [[sulfadiazine]].<br>• Antibiotics: e.g., [[tetracyclines]]. |
| **Malignancy** | • [[Leukemia\|Leukemias]].<br>• [[Lymphoma\|Lymphomas]]: Specifically Cutaneous T-cell lymphoma ([[Sézary syndrome]]). |
| **Infections / Infestations** | • [[Staphylococcal scalded skin syndrome]].<br>• Norwegian scabies. |

---

### Clinical Features

The evolution of erythroderma is generally insidious, with the notable exception of drug-induced erythroderma and Staphylococcal scalded skin syndrome, which typically have an abrupt and florid onset. 

#### Cutaneous Manifestations
*   **Generalized Erythema:** Diffuse redness, accompanied by intense burning and pruritus. Itching is particularly severe in airborne contact dermatitis, phytophotodermatitis, and atopic dermatitis.
*   **Scaling and Exfoliation:** Profuse shedding of scales that may be powdery, flaky, or thin and papery. 
*   **Palmoplantar Sparing:** The palms and soles are usually spared, **except** in cases of Norwegian scabies, Pityriasis rubra pilaris, and specific drug reactions.

#### Morphological Clues to the Underlying Disease
*   **Psoriasis:** Scales are typically shiny, silvery-white, brittle, micaceous scales, and exorbitant (patients often note a bed full of scales upon waking).
*   **Pityriasis rubra pilaris (PRP):** Presents with an orangish-red hue and classically features islands of sparing (distinct patches of normal, unaffected skin).
*   **Sézary syndrome:** Represents the leukemic/erythrodermic phase of Cutaneous T-cell lymphoma. Presents with the classic triad of erythroderma, generalized lymphadenopathy, and circulating [[Mycosis Fungoides|Sézary cells]] (malignant T-cells with cerebriform nuclei).

---

### Investigations and Diagnosis

Because erythroderma is a secondary reactive process, an endeavor must be made to clearly define the underlying cause. 

> [!warning] Diagram Alert
> Flowchart detailing the algorithmic diagnostic approach to a patient presenting with erythroderma, distinguishing between drug-induced, dermatosis-induced, and malignancy-associated causes based on history and histopathology

1.  **Thorough History:** Detailed drug history (including over-the-counter medications) and timeline of the eruption.
2.  **Skin Biopsy:** Crucial to delineate the underlying disease (e.g., finding spongiosis in eczema, or atypical lymphocytes in mycosis fungoides). 
3.  **Lymph Node Biopsy:** Indicated if generalized lymphadenopathy is present, to rule out [[lymphoma]].
4.  **Systemic Malignancy Workup:** In elderly patients or when internal malignancy is suspected, investigations such as [[bronchoscopy]], colposcopy, [[proctoscopy]], barium meal studies, and liver scan should be undertaken.

---

### Treatment and Management

Management of exfoliative dermatitis requires immediate hospitalization due to the high risk of hemodynamic instability and secondary infections. Therapy is divided into supportive measures and systemic pharmacological treatment.

#### 1. Supportive Measures (Crucial for Survival)
*   **Temperature Regulation:** Maintain environmental temperature to prevent [[hypothermia]] or [[hyperthermia]] resulting from impaired thermoregulation.
*   **Barrier Repair:** Application of bland [[emollients]] such as vaseline, paraffin, or coconut oil to soothe the skin and trap moisture.
*   **Nutritional Support:** A high-protein diet is essential to compensate for massive protein loss through continuous desquamation.
*   **Fluid & Electrolytes:** Strict monitoring of [[blood pressure]], weight, [[Blood glucose homeostasis|blood sugar]], and serum electrolytes. Administer Potassium chloride (1-2 teaspoons thrice daily) if indicated to correct imbalances.
*   **Gastrointestinal Prophylaxis:** Routine use of antacids (e.g., Digene, Mucaine gel) to prevent stress ulcers associated with severe systemic illness and corticosteroid use.
*   **Infection Control:** Appropriate systemic antibiotics must be administered in adequate dosages if secondary bacterial infection is present. 

#### 2. Systemic Pharmacotherapy

| Medication Category | Dosage & Administration | Indications & Notes |
| :--- | :--- | :--- |
| **Systemic Corticosteroids** | [[Prednisolone]] 60–80 mg daily in divided doses **OR**<br>[[Dexamethasone]] 8 mg daily (or 4 mg/mL IM twice daily) | First-line therapy to rapidly suppress severe inflammation. Doses are gradually tapered weekly corresponding to clinical improvement. |
| **Immunosuppressive Adjuvants** | [[Methotrexate]] (Initial test dose of 5 mg orally, followed by 22.5 mg in three divided doses at 12-hour intervals per week) | Required for cases unresponsive to corticosteroids alone, or in erythroderma secondary to Psoriasis and Pityriasis rubra pilaris. |

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
