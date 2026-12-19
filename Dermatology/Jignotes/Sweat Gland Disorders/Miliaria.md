---
status: pending
tags: []
subject: Dermatology
topic: Sweat Gland Disorders
up: 199
---

# Miliaria

Miliaria denotes a group of dermatological disorders characterized by the closure or obstruction of the eccrine sweat duct. This structural blockage leads to the retention of sweat at various anatomical levels of the skin, resulting in distinct morphological presentations.

#### Etiology and Predisposing Factors
*   Exposure to a hot, humid climate.
*   Underlying febrile states (often seen in hospitalized or febrile patients).

> [!warning] Diagram Alert
> cross section of skin showing the eccrine sweat gland and the three levels of duct obstruction corresponding to crystallina, rubra, and profunda

#### Classification and Clinical Features
The classification of miliaria is strictly based on the anatomical level of the eccrine sweat duct obstruction. 

| Clinical Variant | Level of Obstruction | Morphological Features and Distribution | Symptoms |
| :--- | :--- | :--- | :--- |
| **Miliaria crystallina** | Stratum corneum | Tiny, superficial crystalline vesicles that rupture immediately. Typically develops in the flexural areas. | Largely asymptomatic. |
| **Miliaria rubra** (*Prickly heat*) | Stratum spinosum | Small papulovesicles presenting on an erythematous base. Usually localized over the trunk and neck. | Paroxysmal itching, burning, and stinging provoked by sweating stimuli. |
| **Miliaria profunda** | Dermoepidermal junction | Deep, 1-3 mm white papules localized predominantly over the trunk. The duct ruptures to form a sweat vesicle directly in the dermis. Erythema is conspicuously absent. | Asymptomatic locally, but associated with compensatory facial hyperhidrosis. |

*Mnemonic to remember the depth of obstruction:*
> **C**lear **C**orneum = **C**rystallina (Superficial/Clear)
> **R**ed **R**ubra = Spinosum (Red base/Prickly)
> **P**rofoundly Deep = **P**rofunda (Dermoepidermal junction)

#### Complications
If miliaria profunda becomes widespread, numerous eccrine glands may be rendered completely functionless, which severely impairs the thermoregulatory cooling action of sweat. This dangerous reduction in heat dissipation can lead to a systemic complication known as **tropical anhidrotic asthenia**. 

Clinical manifestations of tropical anhidrotic asthenia include:
1.  Weakness and fatigue.
2.  Dyspnea.
3.  Tachycardia.
4.  Hyperpyrexia (dangerously high body temperature).

#### Related Apocrine Disorder
While classical miliaria involves the [[Sweat#Eccrine Sweat Glands|eccrine sweat glands]], a related condition exists for the [[Sweat#Apocrine Sweat Glands|apocrine sweat glands]]. 
*   **[[Fox-Fordyce disease]]**: Also known as apocrine miliaria, this condition is caused by the obstruction of the apocrine sweat duct.
*   It presents clinically as severely pruritic, skin-colored papules.
*   Lesions are classically found in apocrine-rich areas such as the axilla and the areola of the nipple.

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
