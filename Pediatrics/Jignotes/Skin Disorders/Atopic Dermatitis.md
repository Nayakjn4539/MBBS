---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 511
---

# Atopic Dermatitis

### Etiology and Pathogenesis
Atopic dermatitis (also known as atopic eczema) is a chronic, highly pruritic, relapsing inflammatory skin disorder. It is the most common cutaneous manifestation of atopy, frequently coexisting with other atopic conditions such as [[allergic rhinitis]] and [[bronchial asthma]].

The exact pathogenesis is multifactorial, involving:
*   **Epidermal barrier dysfunction:** Defects in proteins (like filaggrin) lead to increased transepidermal water loss and enhanced penetration of environmental allergens.
*   **Immune dysregulation:** An exaggerated type I IgE-mediated hypersensitivity reaction to environmental antigens.
*   **Environmental triggers:** House dust mite, harsh chemicals, extreme temperatures, animal dander, and rarely, specific food allergens (e.g., egg protein, cow's milk).

### Clinical Features and Distribution
The hallmark symptom is intense pruritus ("the itch that rashes"). Scratching leads to [[Secondary Skin Lesions#Excoriation|excoriation]], crusting, and eventual lichenification (thickening of the skin with exaggerated markings).

> [!warning] Diagram Alert
> body map illustration demonstrating the age-specific anatomical distribution and sites of predilection of atopic dermatitis lesions

The morphological pattern and distribution of skin lesions vary characteristically with age:
*   **Infantile Phase (Birth to 2 years):** Presents with erythematous, weeping, and crusted papules/vesicles. Primarily involves the **face** (cheeks, forehead), **scalp**, and **extensor surfaces** of the extremities. The diaper area is typically spared.
*   **Childhood Phase (2 to 12 years):** Lesions become less exudative and more papular/lichenified. Predominantly affects the **flexures** (antecubital fossa, popliteal fossa), neck, wrists, and ankles.
*   **Adolescent/Adult Phase:** Characterized by dry, scaly, heavily lichenified plaques. Involves flexural areas, face, neck, and dorsum of hands and feet.

### Diagnosis
Diagnosis is primarily clinical. The most widely accepted diagnostic tool is the **Hanifin and Rajka criteria**. 

**Mnemonic to remember Major Criteria:** **"P-A-C-H"**
*   **P**ruritus (Intense itching)
*   **A**topic history (Personal or family history of [[asthma]], allergic rhinitis, or [[Acute Eczematous Dermatitis|eczema]])
*   **C**hronic and relapsing course
*   **H**ypical morphology and distribution (Age-specific patterns)

| Category | Diagnostic Requirement | Examples of Associated Features |
| :--- | :--- | :--- |
| **Major Criteria** | Must have at least **3** | Pruritus, typical morphology/distribution, chronic/relapsing dermatitis, personal/family history of atopy. |
| **Minor Criteria** | Must have at least **3** | Early age of onset, xerosis (dry skin), elevated serum IgE levels, positive skin prick tests, increased susceptibility to cutaneous infections, nipple eczema, [[cheilitis]], Dennie-Morgan infraorbital fold. |

### Complications
Due to the disrupted skin barrier and altered localized immunity, patients are highly susceptible to secondary infections:
*   **Bacterial Infections:** [[Staphylococcus aureus]] is the most common pathogen. It frequently colonizes the skin of affected patients, leading to sudden, severe flares characterized by oozing, crusting, and pustules. 
*   **Viral Infections:** Widespread dissemination of viral pathogens can occur.
    *   **[[Herpes simplex virus]] (HSV):** Can lead to eczema herpeticum (Kaposi varicelliform eruption), a potentially life-threatening emergency presenting with punched-out, monomorphic erosions.
    *   **[[Molluscum contagiosum]]:** Rapid local or widespread dissemination of umbilicated papules.
*   **Fungal Infections:** Increased susceptibility to dermatophyte infections (e.g., Trichophyton rubrum, [[Malassezia Furfur|Malassezia]]).

### Management Principles
Management is complex and requires a multi-tiered approach targeting skin hydration, inflammation reduction, and trigger avoidance.

> [!warning] Diagram Alert
> therapeutic pyramid or step-up flowchart showing the stepwise management of atopic dermatitis from basic skin care to systemic immunosuppressants

#### 1. General Measures and Trigger Avoidance
*   **Patient Education:** Counsel caretakers regarding the chronic, relapsing nature of the disease.
*   **Irritant Avoidance:** Eliminate contact with woolens, harsh soaps, and chemical irritants. Opt for cotton clothing.
*   **Allergen Reduction:** Minimize exposure to the house dust mite (use barrier encasements on mattresses and pillows, perform regular vacuuming).
*   **Dietary Modifications:** Routine dietary restriction is **not** warranted unless there is clear clinical evidence of a specific food allergy. If implemented, it must be supervised by a paediatric dietician to prevent malnutrition.
*   **Breastfeeding:** Encouraged in infants as it may decrease the risk or severity of developing the disease.

#### 2. Skin Hydration and Maintenance
*   Frequent application of thick [[emollients]] (ointments or heavy creams) immediately after bathing to trap moisture.
*   Use of soap substitutes (which may contain antiseptics) to prevent drying and reduce superficial bacterial load.

#### 3. Pharmacotherapy
*   **Corticosteroids (TCS):** The mainstay of anti-inflammatory therapy during acute flares. Different potencies are selected based on the severity and anatomical site (e.g., mild hydrocortisone for face/flexures, moderate to potent for thick plaques on the trunk).
*   **Topical calcineurin inhibitors (TCIs):** Such as [[tacrolimus]] or pimecrolimus. Useful as steroid-sparing agents, particularly on sensitive areas (face, eyelids, intertriginous zones).
*   **Antihistamines:** Oral sedating antihistamines (e.g., chlorpheniramine) may be utilized primarily for their sedative properties to reduce nighttime scratching and improve sleep.
*   **Antibiotics:** Oral or topical antibiotics (active against *S. aureus*) are required if there is clinical evidence of secondary bacterial infection driving a sudden severe flare.

#### 4. Advanced Therapies (For Severe/Refractory Cases)
*   **Wet wrap bandaging:** Applying topical treatments under wet occlusion for limited periods to enhance penetration and soothe the skin in severe flares.
*   **Systemic Immunosuppression:** Reserved for severe, unresponsive cases causing significant psychosocial morbidity. Agents include [[azathioprine]], [[cyclosporine]], or [[methotrexate]].
*   **Biologics:** Newer targeted therapies (e.g., dupilumab) for moderate-to-severe disease.

#### Special Consideration: Vaccination
There are generally no contraindications to routine vaccination in children with atopic dermatitis. However, children with severe, confirmed allergic reactions to egg protein must avoid the [[influenza vaccine]] and [[yellow fever vaccine]].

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
