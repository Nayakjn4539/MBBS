---
status: pending
tags: []
subject: Pathology
topic: Endocrine System
up: 862
---

# Myxedema

### Definition and Pathogenesis
*   Myxedema refers to the abnormal accumulation of [[glycosaminoglycans]], specifically [[chondroitin sulfate]] and [[hyaluronic acid]], within the skin and soft tissue. 
*   This accumulation leads to characteristic myxomatous changes in the dermis.
*   While generalized myxedema is classically associated with severe[[Pathology/Jignotes/Endocrine System/Hypothyroidism]]], localized forms (such as [[Myxedema#Pretibial Myxedema|pretibial myxedema]]) are seen in [[Graves Disease|Graves disease]].

> [!warning] Diagram Alert
> flowchart showing the pathogenesis of myxedema from altered thyroid stimulating hormone receptor activation or hypometabolic state to the deposition of glycosaminoglycans in the dermis and subsequent clinical features

### Clinical Manifestations of Generalized Myxedema
In the context of severe hypothyroidism, the widespread accumulation of glycosaminoglycans results in several key physical and systemic findings:
*   **Voice and Oral Cavity:** Patients characteristically develop a deepening of the voice and an enlarged [[tongue]] ([[macroglossia]]).
*   **Systemic and Neuromuscular Features:** Patients exhibit a progressive slowing of mental activity and pronounced muscle weakness.
*   **Metabolic and Thermoregulatory:** A prominent cold intolerance is observed, along with decreased sweating.
*   **Cardiovascular:** Patients typically present with [[bradycardia]] accompanied by decreased [[cardiac output]], which clinically leads to shortness of breath and fatigue.
*   **Gastrointestinal and Gynecological:** Features include [[constipation]] and [[oligomenorrhea]].
*   **Laboratory Findings:** [[Hypercholesterolemia]] is frequently identified.

**Mnemonic to remember the generalized features of Hypothyroidism with Myxedema:**
**"MOM'S BAC"**
*   **M**uscle weakness
*   **O**ligomenorrhea
*   **M**ental activity slowing
*   **S**weating decreased
*   **B**radycardia / Breathlessness
*   **A**nemia (macrocytic/hypometabolic)
*   **C**old intolerance / **C**onstipation / **C**holesterol elevated

### Hematological Consequences
*   Myxedema represents a hypometabolic state that is a well-known cause of [[Definition and Classification of Anemia|anemia]].
*   Specifically, it is classified as a nonmegaloblastic cause of macrocytic anemia.

### Pretibial Myxedema
*   Unlike generalized myxedema, pretibial myxedema is uniquely associated with Graves disease.
*   It frequently occurs alongside exophthalmos.
*   **Mechanism:** Activation of the TSH receptor results in the localized buildup of glycosaminoglycans, accompanied by [[inflammation]], [[fibrosis]], and [[edema]].

### Differentiating Myxedema Contexts

| Feature | Generalized Myxedema | Pretibial Myxedema |
| :--- | :--- | :--- |
| **Primary Associated Condition** | Hypothyroidism | Graves disease [[Pathology/Jignotes/Endocrine System/Hyperthyroidism]]]) |
| **Pathogenesis** | Systemic deposition of glycosaminoglycans in the skin and soft tissue | TSH activation causing localized glycosaminoglycan buildup, inflammation, and fibrosis |
| **Key Clinical Findings** | Deep voice, large tongue, bradycardia, cold intolerance, constipation | Localized edema over the tibia, associated with exophthalmos |
| **Hematological Link** | Associated with nonmegaloblastic macrocytic anemia | Not specifically linked to macrocytic anemia |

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
