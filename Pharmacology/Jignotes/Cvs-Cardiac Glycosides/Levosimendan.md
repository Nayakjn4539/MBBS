---
status: pending
tags: []
subject: Pharmacology
topic: Cvs-Cardiac Glycosides
up: 586
---
# Levosimendan

**Overview**
Levosimendan is a cardiovascular drug utilized primarily in the management of [[heart failure]]. It belongs to a unique class of medications known as myofilament calcium sensitizers. Clinically, it is characterized as an inodilator because it simultaneously provides positive inotropic properties and vasodilatory properties. 

**Mechanism of Action**
The dual action of levosimendan provides significant hemodynamic benefits by acting on two distinct cellular targets. Its mechanism is biphasic:
*   **Positive Inotropic Action**: It exerts a Ca2+-sensitizing action by directly binding to troponin-C within the myocardial myofilaments. This enhances myocardial contractility without requiring a proportional increase in intracellular calcium levels.
*   **Vasodilation**: It acts as a K+ channel opener by opening potassium channels in vascular smooth muscle. This specific action is responsible for profound vasodilation, which effectively reduces vascular resistance.

> [!warning] Diagram Alert
> flowchart illustrating the dual mechanism of action of levosimendan showing binding to troponin c leading to positive inotropy and opening of potassium channels leading to vasodilation

**Pharmacological Profile**

| Feature | Description |
| :--- | :--- |
| **Drug Class** | Myofilament calcium sensitizers, Inodilator |
| **Primary Target (Heart)** | Troponin-C |
| **Primary Target (Vessels)** | K+ channels |
| **Net Clinical Effect** | Enhanced cardiac contractility and systemic vasodilation |
| **Major Indication** | Heart failure |

**Mnemonic for Levosimendan Action**
***"LEVO"***
*   **L** – **L**owers vascular resistance (via vasodilation).
*   **E** – **E**nhances contractility (inotropic action).
*   **V** – **V**essel relaxation (via K+ channel opening action).
*   **O** – **O**ptimizes troponin-C sensitivity to calcium.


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
