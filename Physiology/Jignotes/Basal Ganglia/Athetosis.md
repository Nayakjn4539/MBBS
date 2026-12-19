---
status: pending
tags: []
subject: Physiology
topic: Basal Ganglia
up: 1278
---

# Athetosis

### Definition & Clinical Characteristics
*   **Athetosis** is a hyperkinetic movement disorder characterized clinically by **continuous but slow writhing movements**. 
*   It is a major sign of extrapyramidal motor system dysfunction and is classified among other classic basal ganglia disorders.

### Pathophysiology & Anatomical Basis
*   **Site of Lesion:** Athetosis occurs specifically due to damage to the **striatum**. 
*   **Functional Impact:** The basal ganglia network is primarily meant for the planning, programming, and regulation of movements. When the striatum (the major input nucleus of the basal ganglia) is damaged, the regulatory pathways (direct and indirect) that normally inhibit unwanted movements are disrupted, leading to the continuous, uncontrolled slow writhing seen in patients.

### Differential Diagnosis of Basal Ganglia Disorders
Athetosis is frequently assessed alongside other movement disorders resulting from specific localized lesions within the basal ganglia.

| Feature | Athetosis | [[Chorea]] |
| :--- | :--- | :--- |
| **Movement Quality** | Continuous, *slow*, writhing movements | Rapid, involuntary *dancing* movements |
| **Site of Damage** | Striatum | [[Caudate nucleus]] |

> **Mnemonic:** 
> Remember **"S-S"**: Athetosis is **S**low and caused by damage to the **S**triatum.

> [!warning] Diagram Alert
> Schematic flowchart of the basal ganglia motor loop showing the direct and indirect pathways, explicitly highlighting a lesion at the level of the striatum and its resulting hyperkinetic effect (athetosis)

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
