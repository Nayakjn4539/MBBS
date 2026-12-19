---
status: pending
tags: []
subject: Physiology
topic: Miscellaneous
up: 1545
---

### Müller's Maneuver

**Definition**
Müller's maneuver is defined as a strong, forced inspiratory effort executed against a closed glottis. This action generates an exaggerated, highly negative intrathoracic pressure within the chest cavity.

**Hemodynamic Effects and Venous Return**
Normally, standard inspiration decreases intrathoracic pressure, which aids in pulling [[blood]] into the thoracic cavity and increasing [[venous return]] to the [[heart]]. However, the extreme conditions created by Müller's maneuver lead to a unique set of hemodynamic consequences:

*   **Disproportionate Venous Return:** Despite the profoundly negative intrathoracic pressure achieved during the maneuver, the overall venous return does not increase proportionately.
*   **Collapse of Extrathoracic Veins:** The extremely low pressure inside the thorax creates a suction effect that causes the highly compliant extrathoracic veins (such as the jugular veins and other vessels located just outside the chest) to physically collapse near their entry point into the chest. This collapse happens because the internal pressure within these veins drops below the surrounding ambient (atmospheric) pressure.
*   **Cyclic Blood Flow Interruption:** 
    1. As the extrathoracic veins collapse, the blood flow entering the chest momentarily stops.
    2. Because blood from the peripheral capillary beds continues to flow into the veins, the cessation of forward flow causes the venous pressure upstream (distal to the collapsed segment) to progressively build up and rise.
    3. Once this upstream intravascular pressure becomes high enough, it physically forces the collapsed venous segment to reopen, allowing blood to surge forward into the chest until the segment is sucked closed again.

> [!warning] Diagram Alert
> Hemodynamic changes and cyclic collapse of extrathoracic veins entering the thoracic cavity during Müller's maneuver

**Clinical and Physiological Significance**
The primary takeaway regarding Müller's maneuver is that there is a physical limit to how much negative intrathoracic pressure can enhance venous return. Once the pressure becomes too negative, the structural compliance of veins works against the system, causing them to collapse and intermittently obstruct flow.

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
