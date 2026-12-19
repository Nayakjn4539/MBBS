---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1540
---

# Duke method

### Duke Method for Measuring Bleeding Time

**Purpose and Physiological Basis**
* The Duke method is a standard clinical evaluation used to determine Bleeding time (BT), which assesses the integrity of primary hemostasis and the formation of the temporary hemostatic plug following vascular injury.
* It specifically evaluates the adequacy of both platelet number and platelet functions.

**Normal Values**
* The normal Bleeding time determined by the Duke method is **1 to 5 minutes**.

**Alternative Methods**
* **[[Ivy method]]**: Another standard test used to measure BT. The normal Bleeding time using the Ivy method is slightly longer, establishing a normal range of **5 to 11 minutes**.

**Clinical Significance and Interpretation**
* **Prolonged Bleeding Time**: Suggests an abnormality in primary hemostasis, most commonly indicating [[Drug Induced Thrombocytopenia|thrombocytopenia]] (decreased platelet count) or a qualitative defect in platelet adhesion or [[Platelets|platelet aggregation]].
* **Normal Bleeding Time in Coagulation Disorders**: In conditions characterized by abnormalities in the [[definitive hemostatic plug]] (the secondary coagulation cascade), such as [[Hemophilia]], the Bleeding time remains strictly normal. These specific defects are instead identified by evaluating the [[Abnormalities of Coagulation\|prothrombin time]] or demonstrating a prolonged activated partial thromboplastin time (Activated Partial Thromboplastin Time).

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
