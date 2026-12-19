---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 782
---

# Posterior Intermuscular Septum

### Posterior Intermuscular Septum of the Lower Limb

The posterior intermuscular septum is a fascial partition located within the lower limb that divides the muscular compartments. It is primarily discussed in the anatomical context of the thigh, though a similarly named structure is also present in the leg.

#### 1. In the Thigh
The fascial septa of the thigh are inward extensions of the deep fascia (the [[fascia lata]]) that attach to the femur, creating distinct muscular compartments (anterior, medial, and posterior). 

*   **Structural Characteristics:** Unlike the lateral intermuscular septum which is very thick and strong, the posterior intermuscular septum is notoriously **poorly defined** and often appears incomplete. 
*   **Bony Attachments:** It extends from the deep fascia of the thigh to attach to the linea aspera on the posterior aspect of the femur.
*   **Compartments Separated:** It forms the anatomical boundary that separates the medial compartment (adductor compartment) anteriorly from the posterior compartment (flexor or hamstring compartment) posteriorly.

**Anatomical Significance & Muscle Overlap**
Because this septum is ill-defined, the anatomical separation between the medial and posterior compartments of the thigh is incomplete. This physical blurring is best represented by the **[[adductor magnus]]** muscle, which acts as a massive composite (hybrid) muscle that physically and functionally bridges both compartments. The muscle possesses an "adductor part" (medial compartment, supplied by the obturator nerve) and a "hamstring part" (posterior compartment, supplied by the tibial part of the sciatic nerve).

#### 2. In the Leg
Below the knee, the deep fascia of the leg (crural fascia) similarly sends septa inward to attach to the fibula.
*   **Location & Attachments:** The posterior intermuscular septum of the leg extends from the deep fascia to the posterior border of the fibula.
*   **Compartments Separated:** It separates the lateral (peroneal/fibular) compartment from the posterior (calf/flexor) compartment.
*   **Neurovascular Relations:** Perforating branches of the fibular artery pierce through this septum from the posterior compartment to supply the lateral compartment.

> [!warning] Diagram Alert
> cross section of the thigh and leg showing the deep fascia, the location of the posterior intermuscular septum, and the resulting muscular compartments

### Summary Table: Compartmental Separation by the Posterior Intermuscular Septum

| Anatomical Region | Bony Attachment | Compartment Anterior to Septum | Compartment Posterior to Septum |
| :--- | :--- | :--- | :--- |
| **Thigh** | Linea aspera of the femur | Medial (Adductor) Compartment | Posterior (Hamstring) Compartment |
| **Leg** | Posterior border of the fibula | Lateral (Fibular) Compartment | Posterior (Calf) Compartment |

### Mnemonic
To remember the compartments separated by the posterior intermuscular septum of the thigh, remember **PMS**:
**P**osterior septum separates the **M**edial and **S**ciatic (posterior) compartments.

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
