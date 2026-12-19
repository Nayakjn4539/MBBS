---
status: pending
tags: []
subject: Dermatology
topic: Eczema And Dermatitis
up: 18
---

# Allergic Contact Dermatitis

### Definition and Pathogenesis
Allergic contact dermatitis (ACD) is a form of exogenous [[Acute Eczematous Dermatitis|eczema]] resulting from an acquired sensitivity to various environmental substances. It produces inflammatory reactions only in individuals who have been previously sensitized to a specific allergen. 
*   **Mechanism:** It is a delayed [[Type IV hypersensitivity]] reaction. 
*   **Sensitization Phase:** Initial exposure to the allergen creates memory T cells without causing an immediate rash.
*   **Elicitation Phase:** Re-exposure triggers an immune response by activated [[T lymphocytes]], resulting in localized or disseminated dermatitis.
*   Unlike [[irritant contact dermatitis]], which is restricted to the exact site of contact, allergic contact dermatitis has a tendency to disseminate beyond the original site of exposure.

### Clinical Features
The clinical presentation depends on the chronicity of the exposure and the nature of the allergen.
*   **Acute Phase:** Presents with intensely pruritic, erythematous macules, [[edema]], vesicles, and occasionally bullae. The lesions may rupture, leading to oozing and crusting.
*   **Subacute/Chronic Phase:** Prolonged or repeated exposure leads to lichenification (thickening of the skin with exaggerated skin markings), dry scaling, and fissures.
*   **Distribution:** The location of the rash provides a strong clinical clue to the causative allergen (e.g., earlobes or the periumbilical region for metal snaps/jewelry, the face and scalp for hair dye, the dorsal feet for shoe dermatitis).

> [!warning] Diagram Alert
> A body map illustrating the typical distribution of common contact allergens, such as earlobes and umbilicus for nickel, eyelids for cosmetics, and feet for shoe rubber/adhesives

### Common Contact Allergens
Numerous allergens can cause ACD. Identification of the specific trigger is paramount for long-term management.

| Allergen Category | Specific Allergen | Common Sources |
| :--- | :--- | :--- |
| **Metals** | Nickel sulphate (5%) | Costume jewelry, belt buckles, blue-jean buttons, mobile phones. |
| | Cobalt chloride (1%) | Cement, dyes, metal alloys (often cross-reacts with nickel). |
| | Potassium dichromate (0.5%) | Leather shoes, cement. |
| | Gold | Dental restorations, fine jewelry. |
| **Topical Medications** | [[Neomycin]] (20%) | Over-the-counter antibiotic creams, eye/ear drops. |
| | [[Bacitracin]] | First-aid ointments (frequently co-sensitizes with neomycin). |
| | Benzocaine (5%) | Topical anesthetics, hemorrhoid creams. |
| **Cosmetics & Fragrances** | Balsam of Peru (25%) | Cosmetics, perfumes, flavorings. |
| | Fragrance mix | Deodorants, perfumes, scented lotions. |
| | Parabens (15%) | Preservatives in cosmetics and topical drugs. |
| **Hair & Nail Products** | Paraphenylenediamine (PPD) (1%) | Permanent hair dyes, black henna tattoos. |
| | Acrylic monomers | Artificial nails, nail glues. |
| **Plants** | Urushiol | Poison ivy, poison oak, poison sumac. |
| | Sesquiterpene lactones | Parthenium (airborne contact dermatitis). |

***Mnemonic for Top Allergens***: 
**"Please Never Forget Basic Contact Allergens"**
*   **P** - Poison ivy / Paraphenylenediamine (PPD)
*   **N** - [[Nickel]] / Neomycin
*   **F** - Fragrance mix
*   **B** - Bacitracin / Balsam of Peru
*   **C** - [[Cobalt]]
*   **A** - Acrylics

### Diagnosis
1.  **Detailed History:** A thorough evaluation of domestic, occupational, and recreational exposures. Note recent use of over-the-counter medications, cosmetics, and botanical exposures.
2.  **Physical Examination:** Observe the morphology and pattern of the [[Atopic Dermatitis|dermatitis]].
3.  **Patch testing:** The gold standard confirmatory and diagnostic test for detecting Type IV hypersensitivity.
    *   *Procedure:* Standard batteries of suspected allergens are applied in low concentrations under occlusion to the upper back.
    *   *Reading:* Patches are removed and read after 48 hours. A second reading is performed at day 4 or 5 (and sometimes up to day 7 for late-reacting allergens like neomycin or gold).
    *   *Positive Reaction:* Indicated by the appearance of erythematous papules and vesicles with edema at the test site.

### Management and Treatment
*   **Allergen Avoidance:** The cornerstone of therapy. Provide patients with safe alternative products. Programs like the Contact Allergen Management Program (CAMP) can generate lists of safe products devoid of the patient's specific allergens.
*   **Topical Therapy:**
    *   Corticosteroids: Mainstay of treatment to suppress local inflammation. Ointment vehicles are preferred for chronic, lichenified lesions.
    *   Topical calcineurin inhibitors (e.g., tacrolimus ointment, pimecrolimus cream): Useful for thin-skinned areas like the eyelids or face to avoid steroid-induced atrophy.
*   **Systemic Therapy:**
    *   Systemic corticosteroids (e.g., oral prednisone): Indicated for severe, widespread, or incapacitating acute reactions (e.g., severe poison ivy dermatitis). Requires a slow taper over 2-3 weeks to prevent rebound flares.
    *   Oral antihistamines: Sedating antihistamines (e.g., hydroxyzine, [[diphenhydramine]]) are used primarily to manage severe nocturnal pruritus and aid sleep.
*   **Supportive Measures:** Cold wet compresses (e.g., potassium permanganate or aluminum subacetate) for acute, exudative lesions to soothe and dry the skin. Emollients for chronic, dry, and scaling lesions.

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
