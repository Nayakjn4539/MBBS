---
status: pending
tags: []
subject: Pharmacology
topic: General Pharmacology Principles
up: 6
---

# Dosage Forms of Drugs - Semisolid

### Semisolid Dosage Forms

Semisolid dosage forms are pharmaceutical preparations possessing a consistency between solid and liquid. They are primarily designed for topical application on the skin or mucous membranes to achieve a local action, though some are formulated for insertion into body cavities for either local or systemic absorption. 

> [!warning] Diagram Alert
> flowchart showing the classification of semisolid dosage forms into topical preparations like creams ointments gels pastes and body cavity preparations like suppositories and pessaries

#### Classification of Semisolid Dosage Forms

##### 1. Topical Semisolid Preparations
These formulations are applied directly to the [[epidermis]] or mucous membranes (like the eyes, nose, or mouth) for localized therapeutic effects.

*   **Ointments**:
    *   Viscous, greasy preparations with an oleaginous base (e.g., soft paraffin, lanolin, or beeswax).
    *   Provide a thick occlusive layer over the skin, preventing moisture loss.
    *   Best suited for chronic, dry, or hyperkeratotic skin lesions.
    *   *Disadvantage:* Can be messy, sticky, and difficult to wash off.

*   **Creams**:
    *   Opaque emulsions consisting of two immiscible phases: water and oil. 
    *   **Aqueous creams** (oil-in-water emulsions): Easily washable, rapidly absorbed, cosmetically acceptable, and cooling. Best for acute, weeping skin lesions.
    *   **Oily creams** (water-in-oil emulsions): Thicker, more emollient, and provide better hydration for dry skin.

*   **Pastes**:
    *   Stiff, heavy preparations containing a high proportion of insoluble solid powders (often 20-50%, such as zinc oxide or [[starch]]) dispersed in an ointment base.
    *   Do not melt easily at normal body temperature.
    *   Act as a protective barrier and absorb localized secretions.
    *   Commonly used for diaper rash and severe skin excoriations.

*   **Gels**:
    *   Transparent or translucent preparations where the active medicament is incorporated into a viscous colloidal solution (e.g., gelatin, methylcellulose).
    *   Water-based, non-greasy, and easily washable.
    *   Highly suitable for application on hairy skin and mucous membranes (e.g., [[oral ulcers]], conjunctiva).

##### 2. Body Cavity Semisolid Preparations
These are designed to be inserted into bodily orifices where they melt, soften, or dissolve at body temperature to release the active pharmaceutical ingredient.

*   **Suppository**: 
    *   Conical or bullet-shaped preparations designed for insertion into the rectum.
    *   Can be used for local effects (e.g., [[haemorrhoids]], [[constipation]]) or systemic effects (e.g., administering [[paracetamol]] or [[Anticonvulsants#Diazepam|diazepam]] to a vomiting or unconscious patient).
    *   *Advantage:* Partially bypasses first-pass hepatic metabolism.

*   **Pessary**:
    *   Solid or semisolid preparations designed for insertion into the [[vagina]].
    *   Typically used for local infections (e.g., vaginal candidiasis) or [[hormone replacement therapy]].

*   **Bougie**:
    *   Pencil-shaped preparations intended for insertion into the [[urethra]] or [[nasal cavity]].

#### Comparative Features of Topical Semisolids

| Feature | Ointment | Cream | Paste | Gel |
| :--- | :--- | :--- | :--- | :--- |
| **Base** | Oleaginous/Greasy | Emulsion (Oil/Water) | Oleaginous + High Powder | Aqueous Colloidal |
| **Washability** | Poor (Water-resistant) | Good (Easily washed) | Poor | Excellent |
| **Spreadability** | Good | Excellent | Poor (Stiff) | Excellent |
| **Ideal Indication** | Dry, chronic, scaly lesions | Acute weeping lesions | Protective barrier (excoriations) | Hairy skin, Mucous membranes |
| **Occlusive Effect** | High | Low to Moderate | High | None |

#### Advantages of Semisolid Dosage Forms
*   Deliver high concentrations of the active drug directly to the target tissue site.
*   Minimize the risk of systemic adverse effects compared to oral or parenteral routes.
*   Formulations like suppositories allow administration to patients who cannot tolerate oral medications (e.g., severe emesis, pediatric patients, unconscious state).
*   Protect the skin from external irritants while promoting localized healing.

#### Disadvantages of Semisolid Dosage Forms
*   May cause localized [[Acute Eczematous Dermatitis|contact dermatitis]] or [[Hypersensitivity#Hypersensitivity Reactions|hypersensitivity reactions]].
*   Topical application requires precise techniques to avoid under/over-dosing.
*   Greasy preparations (ointments, pastes) can stain clothing and are cosmetically less acceptable.
*   Absorption can be highly variable depending on the thickness of the stratum corneum, presence of inflammation, and degree of tissue perfusion.

#### Easy Memory Aid
To remember the main types of Semisolid Dosage Forms, use the mnemonic:
**P**lease **O**ffer **G**ood **C**ream **S**upplies!
*   **P**astes
*   **O**intments
*   **G**els
*   **C**reams
*   **S**uppositories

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
