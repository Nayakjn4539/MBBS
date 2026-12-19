---
status: pending
tags: []
subject: Pharmacology
topic: Antiemetic, Prokinetic And Biliary Drugs
up: 797
---


# Meclozine (Meclizine)

### Classification
* Belongs to the class of **first-generation H1 receptor antagonists**.
* Chemically, it is a **piperazine derivative**.
* Primarily acts as an **antiemetic agent** and **antivertigo agent**.

### Mechanism of Action
* Acts as an **H1 receptor inverse agonist** (or antagonist).
* Possesses significant central **anticholinergic effects**. 
* By blocking H1 receptors and [[muscarinic receptors]], it interrupts the neural pathways originating from the **[[vestibular apparatus]]** of the inner ear to the **vomiting center** in the medulla, thereby suppressing nausea and vomiting.

### Therapeutic Uses
Meclozine is specifically indicated for the management of:
1. **[[Motion sickness]]**: Effective in the prevention and symptomatic treatment of nausea and vomiting due to travel/motion.
2. **[[Vertigo]]**: Used to manage dizziness and nausea associated with various vestibular disorders.

### Pharmacokinetics and Dosage
Meclozine has a longer duration of action compared to many other first-generation antihistamines, which allows for less frequent dosing.

| Parameter | Details |
| :--- | :--- |
| **Route of Administration** | Oral |
| **Duration of Action** | 12–24 hours |
| **Single Adult Dose** | 25–50 mg |

### Adverse Effects
The side effect profile is primarily driven by its central penetration and non-selective receptor blockade:
* **Central Nervous System**: **[[Sedation]]**, drowsiness, and impaired alertness.
* **Anticholinergic effects**: Dry mouth, blurred vision, urinary retention, and constipation.

### Precautions and Contraindications
* **Age Extremes**: Must be used with immense caution in **pediatric patients** and **elderly patients** (adults >65 years of age). Older adults are highly susceptible to the central nervous system depression and anticholinergic toxicities (e.g., confusion, falls, urinary retention).
* **Concurrent CNS Depressants**: Caution is advised when used alongside other sedative drugs or alcohol, as it can potentiate CNS depression.

> [!warning] Diagram Alert
> Flowchart depicting the neural pathways from the vestibular apparatus to the chemoreceptor trigger zone and vomiting center, highlighting the blocking site of H1 antihistamines like Meclozine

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
