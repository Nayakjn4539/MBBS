---
status: pending
tags: []
subject: Dermatology
topic: Therapeutics
up: 330
---

# Topical Formulations

### Topical Formulations in Dermatologic Therapeutics

Medical therapy in dermatology is broadly categorized into [[Rosacea#Topical Therapy|topical therapy]] and [[Rosacea#Systemic Therapy|systemic therapy]]. For localized, limited-extent, and less severe eruptions, topical agents provide a safe, cost-effective, and targeted approach without the extensive side-effect profiles of systemic medications. 

#### Modalities of Drug Delivery and Penetration Enhancers
The efficacy of a topical formulation depends heavily on its ability to cross the stratum corneum and deliver the active ingredient to the target layers of the [[epidermis]] or dermis. 
*   **Occlusion**: The use of semipermeable dressings or medication-impregnated tape (e.g., Cordran tape) provides prolonged occlusion. This traps moisture, breaks the itch-scratch cycle, and deeply enhances the absorption of medications like Corticosteroids.
*   **Iontophoresis**: This technique utilizes an electrical current to improve the local tissue delivery of topical therapies, and has been proven useful for reaching deeply into the mucosa.
*   **Advanced Formulation Vehicles**: Novel penetration enhancers, including elastic liposomes and specialized biomaterials, have been developed to improve transdermal drug delivery and dermal drug delivery systems.

> [!warning] Diagram Alert
> flowchart demonstrating the selection of topical vehicles based on lesion morphology (e.g., oozing vs. dry) and anatomic location

#### Common Topical Vehicles and Dosage Forms
The choice of vehicle is tailored directly to the morphology of the lesion, anatomic location, and the condition being treated.

*   **Cream**: Formulated as emulsions of oil and water. Creams are highly recommended and particularly useful for treating oozing or wet lesions. Examples include corticosteroid creams for [[Acute Eczematous Dermatitis|contact dermatitis]], permethrin cream for [[scabies]], and imiquimod 5% cream for anogenital warts.
*   **Ointment**: Oil-based formulations that provide intense hydration and barrier repair. Examples include calcipotriene ointment and tacrolimus ointment, frequently applied twice daily for conditions like prurigo nodularis. 
*   **Lotion**: Liquid suspensions or solutions that spread easily. They are preferred for limited eruptions. Specialized shake lotions (like calamine lotion) are applied for symptomatic relief in viral eruptions like [[HSV Infection|herpes zoster]].
*   **Gel**: Alcohol- or water-based vehicles that dry quickly and are cosmetically acceptable. Examples include benzoyl peroxide gel for [[acne vulgaris]], and topical 0.05% podofilox gel.
*   **Aerosol spray**: Easy-to-apply topical formulations preferred for limited and superficial eruptions, minimizing the need to physically rub inflamed skin.
*   **Shampoo**: Used for scalp-specific dermatoses, such as 2.5% selenium sulfide shampoo utilized 3 to 4 times a week for [[tinea capitis]].
*   **Nail lacquer**: Specialized topical nail paints utilized for dermatophytic onychomycosis. Examples include 5% amorolfine and 8% ciclopiroxolamine.
*   **Powder and Paste**: Active agents mixed in an adhesive base. For instance, tacrolimus powder mixed in Orabase 0.1% can be applied directly to mucosal surfaces for oral lichen planus.
*   **Keratolytic paint**: Highly concentrated topical solutions (e.g., 5-20% salicylic acid combined with 5-20% [[Lactic Acid Formation|lactic acid]]) used to break down keratin in plantar warts and common warts.
*   **Bioadhesive moisturizer**: Mixing active agents into vaginal bioadhesives (such as Replens) allows for targeted mucosal treatment, particularly for conditions like vulvovaginal gingival syndrome.

#### Table: Clinical Applications of Topical Formulations

| Formulation Type | Example Active Agent | Target Dermatosis |
| :--- | :--- | :--- |
| **Cream** | 1% pimecrolimus cream | Erosive oral lichen planus |
| **Ointment** | Calcipotriol ointment | Chronic plaque psoriasis |
| **Gel** | 0.05% podofilox gel | Anogenital warts |
| **Lotion** | Fluocinolone acetonide 0.025% lotion | [[Cicatricial Alopecia#Lichen Planopilaris\|Lichen planopilaris]] |
| **Nail lacquer** | [[Ciclopirox olamine]] | [[Onychomycosis]] |
| **Aerosol spray** | Topical corticosteroids | [[Allergic contact dermatitis]] |

#### Mnemonic for Topical Vehicle Selection
To remember the typical clinical logic of vehicle selection by lesion type, use the acronym **"C.O.L.D."**:
*   **C**reams for Oozing.
*   **O**intments for thick, dry lesions. *(Note: While the use of ointments for dry skin is a standard dermatological principle, this specific pairing is not explicitly detailed in the provided sources and should be independently verified)*.
*   **L**otions for extensive or hairy areas.
*   **D**ry/Aerosol sprays for touch-sensitive, localized eruptions.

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
