---
status: pending
tags: []
subject: Pharmacology
topic: Drugs Acting On Skin And Mucous Membrane
up: 1341
---

# Calamine

**Pharmacological Classification:** Topical Agents, Antipruritics.

#### Overview
*   Calamine lotion is principally categorized in pharmacology as an **antipruritic agent**.
*   It is administered topically directly to the skin to relieve itching and soothe localized dermatological discomfort.
*   Other pharmacological agents sharing this functional classification for the relief of pruritus include topical antihistamines and [[glucocorticoids]].

*(Note: The following detailed pharmacological information regarding composition, specific properties, and adverse effects expands on the basic classification provided in the sources. This specific information is not from the provided sources, and you may want to independently verify it.)*

#### Composition
*   **Active Ingredients:** Primarily composed of **zinc oxide** mixed with a small proportion (usually around 0.5%) of **ferric oxide** (iron(III) oxide).
*   **Coloration:** The trace amount of ferric oxide is uniquely responsible for the characteristic pink color of calamine lotion.

#### Pharmacological Properties
| Property | Mechanism / Description |
| :--- | :--- |
| **Antipruritic** | Relieves local pruritus (itching) primarily by producing a cooling sensation as the liquid base evaporates from the skin surface. |
| **Astringent** | The zinc oxide component helps precipitate surface [[Protein\|proteins]], reducing exudation and acting as a drying agent for weeping or oozing skin lesions. |
| **Protectant** | Leaves a powdery residue upon drying that forms a physical barrier over the [[epidermis]], protecting it from further friction and environmental irritation. |

#### Therapeutic Indications
Calamine is widely utilized for symptomatic relief in a variety of mild, superficial dermatological conditions:
*   **Pruritus**: General symptomatic relief of itching associated with various minor skin conditions.
*   **Insect bites and stings**: Soothes the localized inflammatory and histamine-driven itchy reaction.
*   **[[Acute Eczematous Dermatitis|Contact dermatitis]]**: Highly effective as a drying agent for the weeping, oozing lesions characteristic of poison ivy, poison oak, or poison sumac exposure.
*   **Sunburn**: Provides a cooling, protective effect on mild, unbroken, first-degree sunburns.
*   **Viral exanthems**: Traditionally applied to soothe the intensely itchy vesicular rash of [[chickenpox]] ([[HSV Infection|varicella]]).

#### Application & Considerations
*   **Administration:** Applied topically to the affected area using a cotton pad or soft cloth. Usually requires shaking well before use because it is a suspension.
*   **Safety Profile:** Exceptionally safe for topical use across all age groups, including infants and pregnant patients.
*   **Adverse Effects:** Minimal systemic absorption occurs. The most common localized side effect is excessive drying of the skin with prolonged use. Very rarely, patients may develop [[allergic contact dermatitis]] to inactive excipients (such as [[Preservation of Viscera and Sampling for Toxicology#Preservatives|preservatives]] or fragrances) within the specific lotion formulation.
*   **Contraindications:** Should **not** be applied to open wounds, severe exudative [[burns]], or mucosal surfaces (e.g., inside the mouth, eyes, or genital mucosa). 

> [!warning] Diagram Alert
> Flowchart showing the physical and physiological effects of topical Calamine application on irritated skin (Evaporation -> Cooling -> Pruritus relief, and Zinc Oxide -> Protein precipitation -> Astringent/Drying effect)

#### ðŸ§  Mnemonic for Calamine Uses
Remember **P-I-N-K** (since Calamine is famously a pink lotion):
*   **P** - **Pruritus** (Itching) relief
*   **I** - **Insect bites** & **Ivy** (Poison Ivy / Contact Dermatitis)
*   **N** - **Noxious sunburns** (Soothes mild superficial burns)
*   **K** - **Kids' chickenpox** (Dries and soothes vesicular rashes)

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
