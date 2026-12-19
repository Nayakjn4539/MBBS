---
status: pending
tags: []
subject: Dermatology
topic: Therapeutics
up: 331
---

# Dermatological Vehicles

*(Note: Detailed pharmacological definitions of specific vehicle compositions—such as exact oil-to-water ratios—are not explicitly derived from the provided sources and represent standard medical knowledge that you may want to independently verify.)*

**Definition:** A dermatological vehicle (or base) is the inactive substance that carries the active pharmacological agent to the target site on the skin or mucous membranes. The choice of vehicle is just as crucial as the active drug, as it affects drug penetration, local hydration, and overall patient compliance.

### Principles of Vehicle Selection
The foundational dermatological rule of thumb is: ***"If it is wet, dry it; if it is dry, wet it."***
*   **Acute, weeping lesions:** Require drying preparations like wet compresses or lotions.
*   **Chronic, dry, lichenified lesions:** Require hydrating and occlusive preparations like ointments.
*   **Hairy areas:** Require lotions, gels, or foams to prevent matting of the hair.

### Common Types of Dermatological Vehicles

#### 1. Wet Dressings and Compresses
*   Used for acute, oozing, and vesiculobullous conditions.
*   *Mechanism:* Provide cooling, drying, and anti-inflammatory effects through evaporation.
*   *Examples from sources:*
    *   **Burrow's solution** (1 in 20) used as cool compresses for acute blistering conditions like [[HSV Infection|herpes zoster]].
    *   **Potassium permanganate** (1 in 8000) wet compresses used for highly exudative, pustular conditions like acrodermatitis continua.
    *   Dilute **acetic acid soak** (2 to 4% for 20 mins) used for intertriginous [[tinea pedis]].

#### 2. Lotions
*   Liquid preparations containing finely divided solids or mixtures of oil and water.
*   **Shake lotions:** Contain powder added to a water base (e.g., calamine lotion). Evaporation of water provides a cooling and drying effect, making it ideal for acute inflammatory and pruritic dermatoses.
*   *Indications:* Large surface areas, hairy areas, and exudative lesions.

#### 3. Creams
*   Emulsions of oil and water.
*   Readily absorbed, cosmetically acceptable, and easily washed off.
*   *Indications:* Subacute inflammatory dermatoses, intertriginous areas (folds).

#### 4. Ointments
*   Semi-solid preparations that are highly occlusive and greasy.
*   *Mechanism:* Increase stratum corneum hydration and powerfully enhance the penetration of active drugs.
*   *Examples:* Bland emollients like Vaseline, paraffin, or coconut oil are used for local application in generalized barrier dysfunctions like exfoliative dermatitis.
*   *Indications:* Chronic, dry, hyperkeratotic, and lichenified conditions (e.g., [[lichen simplex chronicus]]).
*   *Contraindications:* Should not be used in oozing/infected lesions or in intertriginous areas (can cause maceration and folliculitis).

#### 5. Gels
*   Transparent, semi-solid emulsions that liquefy on contact with the skin.
*   Drying and non-greasy.
*   *Indications:* Acne (e.g., benzoyl peroxide gel), hairy areas, and the face.

#### 6. Specialized Vehicles
*   **Orabase:** A specialized adhesive paste used for mucous membranes (e.g., applying potent steroids for oral lichen planus).
*   **Paints:** Highly drying liquid solutions, e.g., Castellani's paint, historically used for fungal infections.

> [!warning] Diagram Alert
> algorithmic flowchart for selecting the appropriate dermatological vehicle based on lesion morphology (wet/weeping vs. dry/lichenified)

### Vehicle Comparison Summary

| Vehicle Type | Composition | Best Used For | Avoid In |
| :--- | :--- | :--- | :--- |
| **Ointment** | Water in oil (Highly occlusive) | Dry, thick, lichenified lesions | Weeping lesions, hairy areas, intertriginous zones |
| **Cream** | Oil in water (Easily absorbed) | Moist or subacute lesions | Highly exudative lesions |
| **Lotion** / **Solution** | Water/Alcohol-based | Hairy areas, large surface areas | Extremely dry, cracked skin |
| **Gel** | Cellulose/Alcohol-based | Face, hairy areas, acne | Fissured skin (alcohol can sting/burn) |

### Application and Dosing: The Finger Tip Unit (FTU)
Quantifying the amount of topical medication (especially Corticosteroids) is critical to prevent under-dosing or local side effects (such as skin atrophy).

*Definition:* One Finger Tip Unit (FTU) is the amount of ointment or cream squeezed from a standard tube with a 5-mm nozzle, extending from the distal interphalangeal joint to the tip of the index finger of an adult. 

**Standard FTU Requirements for Adults:**
*   **1 Hand:** 1 FTU
*   **Face:** 2 FTU
*   **1 Foot:** 2 FTU
*   **1 Arm:** 3 FTU
*   **1 Leg:** 6 FTU
*   **Trunk:** 14 FTU

**Mnemonic to remember FTU body mapping:**
**"Harry Found A Large Trunk"**
*   **H**and = 1 FTU
*   **F**ace / **F**oot = 2 FTU
*   **A**rm = 3 FTU
*   **L**eg = 6 FTU
*   **T**runk = 14 FTU

> [!warning] Diagram Alert
> illustration of the Finger Tip Unit (FTU) showing a line of cream from the distal interphalangeal joint to the fingertip and a visual body map of FTU requirements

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
