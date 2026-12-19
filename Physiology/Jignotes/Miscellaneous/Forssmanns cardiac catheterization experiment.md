---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1508
---

### **Forssmann's Cardiac Catheterization Experiment**

**Historical Background**
*   **First Performed:** The first cardiac catheterization was famously performed by Forssmann on himself in the year 1928.
*   **Methodology:** He successfully introduced a long, flexible radio-opaque catheter equipped with a fluorescence tip directly into a peripheral vessel to reach the heart.

> [!warning] Diagram Alert
> flowchart showing the path of the catheter from a peripheral vessel to the heart chambers

### **Indications of Cardiac Catheterization**
The foundational experiment by Forssmann paved the way for modern cardiac catheterization. Today, it serves critical diagnostic and therapeutic purposes in modern cardiovascular medicine.

**Mnemonic to remember indications:** **P B E D A H** (Please Bring Every Doctor A Heart)
*   **P**ressure measurement
*   **B**lood sampling
*   **E**CG (Intracardiac)
*   **D**ye injection
*   **A**ngioplasty
*   **H**eart sounds/defects

| Primary Purpose | Specific Indications |
| :--- | :--- |
| **Hemodynamic Assessment** | Measurement of pressure in chambers and pulmonary wedge pressure. |
| **Laboratory Analysis** | Collection of blood sample specifically for ABG analysis (Arterial Blood Gas). |
| **Electrophysiology** | Performance of intracardiac ECG measurement to map electrical activity. |
| **Imaging** | To inject radiopaque dye for the evaluation of various diagnostic procedures. |
| **Therapeutic Interventions** | To dilate an atherosclerotic area by introducing stents (a procedure known as angioplasty). |
| **Cardiac Function** | To record internal [[Heart sounds]] and detect focal conduction defects. |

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
