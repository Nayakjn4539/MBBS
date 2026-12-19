---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 516
---

# Tianeptine

> [!warning] Diagram Alert
> mechanism of action of tianeptine showing the enhancement of serotonin reuptake at the presynaptic neuronal membrane

#### Mechanism of Action
*   **Unique Action:** Unlike conventional antidepressant drugs (like SSRIs) that inhibit neurotransmitter reuptake, tianeptine works by **increasing (enhancing)** the reuptake of [[serotonin]] (5-HT) into the presynaptic neuron.
*   Because of this paradoxical action, it is classified as a **Selective Serotonin Reuptake Enhancer (SSRE)**.

#### Pharmacological Profile
*   It is neither a sedative nor a stimulant.
*   It possesses antidepressant properties that are highly effective but fundamentally distinct from standard reuptake inhibitors. 

#### Clinical Indications
*   **Endogenous depression**: Used as an effective agent for typical depressive episodes.
*   **Anxiodepressive states**: Highly effective in patients who present with depression accompanied by severe **psychosomatic symptoms**.

#### Adverse Effects
The side effect profile of tianeptine includes the following:
*   Dry mouth
*   Epigastric pain
*   Flatulence
*   Sleep disturbances (can manifest as either drowsiness or insomnia)
*   Tremor
*   Bodyache

**Mnemonic to remember Tianeptine Side Effects:**
Think of the phrase **"FIT BED"** (since depression makes you want to stay in a *fit bed*, but the side effects might bother you):
*   **F** - Flatulence
*   **I** - Insomnia
*   **T** - Tremor
*   **B** - Bodyache
*   **E** - Epigastric pain
*   **D** - Dry mouth / Drowsiness

#### Dosage and Administration

| Drug Name | Typical Dose | Route | Common Brand Name |
| :--- | :--- | :--- | :--- |
| **Tianeptine** | 12.5 mg BD to TDS (Twice or Thrice Daily) | Oral | STABLON (12.5 mg tablet) |

*(Note: Amineptine is another drug belonging to the same class that enhances 5-HT uptake, but it carries a higher risk of anticholinergic side effects, [[tachycardia]], confusion, and [[postural hypotension]].)*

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
