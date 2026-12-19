---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 482
---

# Moclobemide

## Overview
**Moclobemide** is an antidepressant drug belonging to the specific class of **Reversible Inhibitors of Monoamine Oxidase-A (RIMAs)**. It is primarily used as an alternative to Antidepressant Drugs (TCAs) for the treatment of various mood disorders. 

## Mechanism of Action
*   **Selective Inhibition**: It acts as a reversible and selective inhibitor of the monoamine oxidase-A (MAO-A) enzyme, which is responsible for the oxidative deamination of biogenic amines.
*   **Short Duration of Action**: The drug has a short duration of action; full MAO activity is naturally restored within 1 to 2 days after stopping the medication.
*   **Interaction with Tyramine**: Because the enzyme inhibition is competitive in nature, tyramine (found in certain foods like aged cheeses and red wine) can easily displace moclobemide from the enzyme. 
*   **Lack of Cheese Reaction**: As a result of this competitive displacement, the potentiation of the pressor response to ingested amines is clinically insignificant. Therefore, the strict dietary restrictions usually mandated with older, irreversible MAO inhibitors are not required when taking moclobemide.

## Therapeutic Uses
*   **Depression**: It is an efficacious antidepressant, particularly indicated as a well-tolerated option for **mild to moderate depression** and **atypical depression** (though it may be less effective in very severe cases).
*   **Anxiety**: It is also useful in the management of anxiety-related mood disorders.
*   **Special Populations**: Because of its highly favorable safety profile, it serves as a valuable alternative option for **elderly patients** and individuals with **heart disease** or other cardiovascular risk factors.

## Advantages Over Tricyclic Antidepressants (TCAs)
Moclobemide is frequently preferred over typical Antidepressant Drugs because it completely lacks many of their troublesome side effects:
*   No **anticholinergic effects** (e.g., dry mouth, urinary retention, blurred vision).
*   No significant **sedative effects** or cognitive and psychomotor impairment.
*   No **cardiovascular adverse effects**.
*   It is significantly **safer in drug overdose** compared to TCAs.

## Dosage and Administration
| Feature | Details |
| :--- | :--- |
| **Typical Dose** | 150 mg given twice a day (BD) to three times a day (TDS) |
| **Maximum Dose** | 600 mg/day |
| **Common Brand Names** | RIMAREX, TRIMA, TRINA (available as 150 mg and 300 mg tablets) |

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
