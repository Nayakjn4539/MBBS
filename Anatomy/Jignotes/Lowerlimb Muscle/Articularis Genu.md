---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 877
---

# Articularis Genu

The **articularis genu** is a small, flat muscle located deep within the Anterior compartment of the thigh. It consists of a few muscular slips and is closely related to the deeper aspect of the lower vastus intermedius muscle. 

#### Origin and Insertion
*   **Origin:** It arises from the anterior surface of the lower shaft of the femur. These muscular slips originate a few centimeters above the patellar articular margin, situated just below the vastus intermedius.
*   **Insertion:** The muscle fibers travel downwards to insert directly into the upper part of the Suprapatellar bursa and the synovial membrane of the [[Knee joint]].

#### Nerve Supply and Blood Supply
*   **Nerve Supply:** It is innervated by the [[Femoral nerve]] (root value: L2, L3, L4), which supplies all the muscles of the anterior compartment of the thigh.
*   **Blood Supply:** Branches of the femoral artery and lateral circumflex femoral artery.

#### Action and Function
*   **Action:** During extension of the knee, the articularis genu contracts to pull the synovial membrane and the suprapatellar bursa upwards.
*   **Functional Significance:** By elevating the bursa and synovial membrane, it actively prevents these delicate structures from being pinched, compressed, or crushed between the patella and the femur as the knee joint extends.

### Summary Table: Articularis Genu

| Feature | Anatomical Details |
| :--- | :--- |
| **Compartment** | Anterior compartment of the thigh |
| **Origin** | Anterior surface of the distal shaft of the femur (just above the patellar articular margin) |
| **Insertion** | Superior part of the synovial membrane of the knee joint and suprapatellar bursa |
| **Nerve Supply** | Femoral nerve (L2, L3, L4) |
| **Action** | Pulls the synovial membrane/suprapatellar bursa upwards during knee extension |

> [!warning] Diagram Alert
> sagittal cross section of the distal femur and knee joint showing the articularis genu muscle slips originating from the anterior femur and inserting into the suprapatellar bursa

#### Applied Anatomy
*   **Joint Protection:** The articularis genu is a functional protective mechanism for the knee. If this muscle becomes weak or atrophies (often alongside the quadriceps femoris group), the patient may experience catching or pinching of the synovial membrane during knee extension, leading to localized pain and inflammation.

#### Mnemonic
To remember the unique function of the articularis genu, use the phrase:
**A**lways **G**uard **S**ynovial **P**ouches
*   **A**rticularis **G**enu
*   **S**uprapatellar **P**ouch (elevates it to guard against pinching during extension).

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
