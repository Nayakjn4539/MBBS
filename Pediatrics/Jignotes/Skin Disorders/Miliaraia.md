---
status: pending
tags: []
subject: Pediatrics
topic: Skin Disorders
up: 517
---

# Miliaraia

### Miliaria

**Etiology and Pathogenesis**
[[Miliaria]] is a disorder of the [[Sweat#Eccrine Sweat Glands|eccrine sweat glands]]. It develops due to the obstruction and subsequent rupture of the eccrine sweat ducts, which results in the spillage of sweat into the adjacent [[epidermis]] or dermis. 

> [!warning] Diagram Alert
> anatomical cross-section of skin showing the level of eccrine sweat duct obstruction in different types of miliaria

**Classification and Clinical Features**
Depending on the exact anatomical level of the duct rupture, miliaria is classified into three distinct subtypes:

1. **Miliaria Crystallina**
   * Usually observed during episodes of high fever.
   * Characterized clinically by tiny, non-inflamed, superficial vesicles.
2. **Miliaria Rubra**
   * Most commonly seen in individuals exposed to hot, humid climates.
   * Characterized by small erythematous papules, which are frequently surmounted by vesicles.
3. **Miliaria Profunda**
   * Represents the deepest form of the condition.
   * Clinically characterized by deep-seated erythematous papules.

### Summary of Miliaria Subtypes

| **Subtype** | **Common Triggers / Setting** | **Clinical Morphology** |
| :--- | :--- | :--- |
| **Miliaria Crystallina** | High fever | Tiny, non-inflamed, superficial vesicles |
| **Miliaria Rubra** | Hot, humid climates | Small erythematous papules, commonly with vesicles |
| **Miliaria Profunda** | Repeated exposure to heat/humidity | Deep erythematous papules |

**Treatment and Management**
The therapy for miliaria is primarily symptomatic and revolves around reducing heat and sweat retention. 
* **Environmental and Lifestyle Modifications**: Patients should be advised to avoid high humidity environments.
* **Clothing**: Recommend wearing loose-fitting, breathable cotton clothes to prevent further sweat duct occlusion.
* **Topical Pharmacotherapy**: 
  * Calamine lotion is highly effective and can be applied locally to reduce itching and burning sensations.
  * Corticosteroids may be prescribed to control inflammation and alleviate severe symptoms.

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
