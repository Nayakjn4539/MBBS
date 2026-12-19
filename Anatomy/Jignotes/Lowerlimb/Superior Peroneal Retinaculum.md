---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 784
---

# Superior Peroneal Retinaculum

**Definition and Location**
*   The superior peroneal retinaculum is a thickened band of deep fascia located on the lateral aspect of the ankle.
*   It is specifically situated just above the lateral malleolus. 
*   It functions in tandem with the inferior peroneal retinaculum, which is located just below the lateral malleolus.

**Function**
*   **Tendon Retention:** Its primary role is to retain the tendons of the lateral compartment muscles of the leg firmly in place.
*   **Mechanical Advantage:** By strapping the tendons down against the bone, it prevents them from bowstringing outwards during movements of the ankle and subtalar joints (such as eversion).

**Structures Passing Deep to the Retinaculum**
The superior peroneal retinaculum creates an osteofascial tunnel on the lateral side of the ankle. The structures passing deep to it include:
1.  **Tendon of [[peroneus brevis]]**: This tendon lies more anteriorly and is in direct contact with the posterior surface of the lateral malleolus.
2.  **Tendon of [[peroneus longus]]**: This tendon lies slightly posterior to the peroneus brevis tendon as it passes behind the lateral malleolus.

*Mnemonic to remember the contents behind the lateral malleolus:*
**P**lease **L**ook **B**ehind
**P**eroneus **L**ongus & **B**revis

**Clinical Anatomy**
*   ***Tenosynovitis:*** The synovial tendon sheaths surrounding the peroneus longus and brevis as they pass under the peroneal retinacula can become inflamed, leading to a painful condition known as tenosynovitis of the peronei tendons.

> [!warning] Diagram Alert
> Lateral view of the ankle and foot showing the superior and inferior peroneal retinacula holding the tendons of the peroneus longus and peroneus brevis behind the lateral malleolus

### Summary of Features

| Feature | Description |
| :--- | :--- |
| **Tissue Type** | Specialized thickening of deep fascia |
| **Location** | Lateral side of the ankle, just above the lateral malleolus |
| **Major Contents** | Tendons of the peroneus longus and peroneus brevis muscles |
| **Core Function** | Retains tendons in position during various joint movements, preventing displacement |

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
