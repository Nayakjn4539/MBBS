---
status: pending
tags: []
subject: Pharmacology
topic: Antidepressant Drugs
up: 494
---

# Reboxetine

**Overview and Classification**
* **Drug Class:** Selective Norepinephrine Reuptake Inhibitor (NRI).
* **Therapeutic Category:** Antidepressant. 

> [!warning] Diagram Alert
> Flowchart illustrating the mechanism of action of Reboxetine blocking the norepinephrine transporter at the presynaptic terminal, leading to increased synaptic norepinephrine levels

**Mechanism of Action**
* Acts as a selective norepinephrine reuptake inhibitor by blocking the reuptake of [[norepinephrine]] into the presynaptic neuron, thereby increasing its synaptic concentration and prolonging its action.

**Clinical Indications**
* **Depression / Major depressive disorder:** Used in the management of depressive symptoms.
* **[[Attention deficit hyperactivity disorder]] (ADHD):** Serves as an effective non-stimulant pharmacological therapy. It is specifically favored for treating ADHD in patients who have a family history of [[drug abuse]], providing a safer alternative to psychostimulants. 

**Pharmacokinetics**

| Pharmacokinetic Parameter | Characteristic |
| :--- | :--- |
| **Metabolism** | Primarily metabolized in the liver by the [[cytochrome P450]] isoenzyme CYP3A4. |
| **Elimination Half-life ($t_{1/2}$)** | Approximately 12 hours. |

**Mnemonic to Remember Reboxetine**
> **REBOX**
> **R**euptake inhibitor of Norepinephrine (Class: NRI)
> **E**nzyme CYP3A4 metabolizes it
> **B**eneficial for Depression
> **O**ption for ADHD
> **X**-out stimulants (Preferred when there is a family history of drug abuse)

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
