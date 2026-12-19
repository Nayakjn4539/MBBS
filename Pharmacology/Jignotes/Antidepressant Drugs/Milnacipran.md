---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 507
---

# Milnacipran

#### Classification
*   Milnacipran belongs to the pharmacological class of **Serotonin/Norepinephrine Reuptake Inhibitors (SNRIs)**.
*   It is broadly categorized as a **typical antidepressant**.
*   Its active enantiomer, **[[Levomilnacipran]]**, is also utilized therapeutically as an antidepressant.

#### Mechanism of Action
*   Like other members of the SNRI class, Milnacipran exerts its effects by inhibiting the reuptake of both **[[serotonin]]** (5-HT) and **[[norepinephrine]]** (NE). This blockade increases the synaptic concentrations of these monoamine neurotransmitters, thereby enhancing neurotransmission in the [[central nervous system]].

#### Therapeutic Indications
*   **[[Fibromyalgia]]:** Milnacipran is specifically indicated for the management of fibromyalgia, a chronic condition characterized by widespread musculoskeletal pain, allodynia, fatigue, and insomnia. It provides relief where classical analgesics like NSAIDs or opioids are often ineffective.
*   **Depression:** It is utilized in the treatment of depressive disorders, functioning similarly to other SNRIs.

#### Related SNRI Medications
Other commonly prescribed Serotonin/Norepinephrine Reuptake Inhibitors include:
*   **[[Venlafaxine]]**
*   **[[Desvenlafaxine]]** (the active metabolite of venlafaxine)
*   **[[Duloxetine]]**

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
