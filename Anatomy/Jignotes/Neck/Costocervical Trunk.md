---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1130
---
# Costocervical Trunk

### Origin and Location
* The costocervical trunk is a major arterial vessel originating from the subclavian artery.
* Anatomically, it arises from the **second part (Part II)** of the subclavian artery.
* The subclavian artery is structurally divided into three distinct parts by the anterior scalene muscle. Because the costocervical trunk originates from the second part, it is situated behind this muscle.
* It is a critical vessel located at the base of the neck.

### Branches of the Costocervical Trunk
After a short upward and backward course from the subclavian artery, the costocervical trunk divides into two main terminal branches:

1. **Supreme intercostal artery**: Descends into the thorax to supply blood to the uppermost intercostal spaces.
2. **Deep cervical artery**: Ascends the back of the neck to provide arterial supply to the deep posterior cervical muscles.

> [!warning] Diagram Alert
> flowchart showing the origin of the costocervical trunk from the subclavian artery and its division into the supreme intercostal and deep cervical arteries

### Mnemonic for Subclavian Artery Branches
To easily recall all the branches of the subclavian artery (which includes the costocervical trunk), you can use the fun and simple mnemonic **ViTamin-C, D**:

* **V**i = Vertebral artery
* **T**amin = Thyrocervical trunk
* **C** = Costocervical trunk
* **D** = Dorsal scapular artery

### Summary Table

| Artery / Branch | Origin | Anatomical Region |
| :--- | :--- | :--- |
| **Costocervical trunk** | Second part of the subclavian artery | Base of the neck |
| **Supreme intercostal artery** | Costocervical trunk | Upper thoracic wall / Intercostal spaces |
| **Deep cervical artery** | Costocervical trunk | Deep posterior neck |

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
