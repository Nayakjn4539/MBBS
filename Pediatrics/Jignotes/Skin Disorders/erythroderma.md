---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 525
---

# erythroderma

### Definition
Erythroderma, frequently referred to as exfoliative dermatitis, is defined as a widespread, generalized erythema—usually accompanied by scaling—that involves more than 90% of the child’s [[Normal maintenance fluid and electrolyte requirements|body surface area]]. 

### Etiology
Childhood erythroderma is typically a clinical manifestation of underlying dermatoses or a severe adverse drug reaction. 

**Major Causes:**
*   **Dermatitis**: Severe forms of [[atopic dermatitis]] or [[seborrheic dermatitis]].
*   **[[Ichthyoses]]**: Including nonbullous ichthyosiform erythroderma.
*   **Papulosquamous dermatoses**: Such as [[psoriasis]] and [[pityriasis rubra pilaris]].
*   **Drug Eruptions**: Commonly implicated medications include antibacterials, [[anticonvulsants]], [[isoniazid]], and griseofulvin.

*Mnemonic to remember the common causes of Erythroderma:*
**PAID**
*   **P** - **Psoriasis** / **Papulosquamous dermatoses**
*   **A** - **Atopic dermatitis** (and other eczemas)
*   **I** - **Ichthyoses** / **Isoniazid** 
*   **D** - **Drugs** (**antibacterials**, **anticonvulsants**)

### Clinical Features
*   The entire skin (>90% of the body surface area) becomes vividly erythematous, intensely scaly, and edematous. 

### Complications
Because the structural integrity of the skin barrier is compromised over a massive surface area, patients are highly susceptible to severe, life-threatening systemic complications:
*   **Thermodysregulation** (inability to maintain core body temperature).
*   **[[Hospital Infection Control|Sepsis]]** (due to cutaneous barrier breakdown allowing bacterial entry).
*   **Fluid and electrolyte imbalance** (due to massive insensible fluid losses through the inflamed skin).
*   **Nutritional imbalance** (due to increased metabolic demand and protein loss through extensive scaling).

### Management and Treatment
*   **Core Strategy**: Treatment revolves around addressing the specific underlying disease and aggressively preventing or correcting complications.
*   **Supportive Care**: Meticulous maintenance of fluid-electrolyte balance, [[thermoregulation]], and supportive skin care are critical.
*   **Initial Therapy**: Treatment must be initiated with bland topical applications (such as [[emollients]] or calamine lotion) to soothe the skin, alongside systemic antihistamines for symptomatic relief. 
*   **Recalcitrant Disease**: In cases that are severe or unresponsive to initial management, systemic oral corticosteroids and other immunosuppressives may be required.

> [!warning] Diagram Alert
> clinical photograph demonstrating a newborn or child with greater than 90% body surface area covered by generalized erythema and diffuse scaling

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
