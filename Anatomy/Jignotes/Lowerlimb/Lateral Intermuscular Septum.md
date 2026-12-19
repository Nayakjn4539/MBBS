---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 783
---

# Lateral Intermuscular Septum

### Lateral Intermuscular Septum of the Lower Limb

**Overview and Derivation**
The lateral intermuscular septum is a strong, inward extension of the [[deep fascia]] of the lower limb. It anchors the enveloping superficial fascial sleeve to the underlying bones, thereby creating distinct fascial compartments that house specific muscle groups, nerves, and blood vessels. It is most prominently defined in the thigh but also plays a crucial role in the compartmentalization of the leg.

> [!warning] Diagram Alert
> Cross-section of the mid-thigh and mid-leg illustrating the fascial compartments, highlighting the lateral intermuscular septum attaching to the bone and separating muscle groups

### 1. Lateral Intermuscular Septum of the Thigh
The lateral intermuscular septum of the thigh is the thickest and most well-defined fascial septum in the upper leg. It is derived from the deep fascia of the thigh, known as the [[fascia lata]], and lies deep to the strong iliotibial tract.

**Attachments**
*   **Superficial Attachment:** Blends with the deep surface of the fascia lata and the iliotibial tract on the lateral aspect of the thigh.
*   **Deep Attachment:** Attaches securely to the lateral lip of the linea aspera and extends inferiorly to the lateral supracondylar line of the femur.

**Compartmentalization**
It serves as a thick, unyielding partition that divides the thigh into two major functional compartments:
*   **Anterior (Extensor) Compartment:** Lies anterior to the septum.
*   **Posterior (Flexor) Compartment:** Lies posterior to the septum.

**Muscular Relations and Attachments**
The lateral intermuscular septum acts as an extensive aponeurotic surface area for muscle origins on both of its sides:
*   **Anterior Surface:** Gives origin to the vastus lateralis, which is the largest component of the quadriceps femoris muscle.
*   **Posterior Surface:** Gives origin to the short head of the [[biceps femoris]] muscle.

**Structures Piercing the Septum**
Because it forms a continuous barrier down the lateral thigh, neurovascular structures must pierce it to supply adjacent tissues. Notably, the **perforating arteries** (branches of the profunda femoris artery) pierce the lateral intermuscular septum to reach the anterior compartment and anastomose, providing crucial collateral circulation to the thigh muscles. 

> **Mnemonic:**
> To remember the main muscles attached to the lateral intermuscular septum of the thigh, remember: **L**ateral **S**eptum is **V**ery **B**usy!
> *   **V** = **V**astus lateralis (anterior to the septum)
> *   **B** = **B**iceps femoris short head (posterior to the septum)

### 2. Lateral Intermuscular Septa of the Leg
In the leg, the deep fascia (fascia cruris) sends two distinct septa towards the fibula on the lateral side, effectively isolating the lateral musculature into a separate compartment.

**Anterior Intermuscular Septum**
*   **Attachments:** Extends from the deep fascia of the leg to the anterior border of the fibula.
*   **Separation:** Separates the anterior (extensor) compartment from the lateral (peroneal) compartment.

**Posterior Intermuscular Septum**
*   **Attachments:** Extends from the deep fascia of the leg to the posterior border of the fibula.
*   **Separation:** Separates the lateral (peroneal) compartment from the posterior (flexor) compartment.

### Summary of Compartments Separated by Lateral Septa

| Region | Septum | Separates Anteriorly | Separates Posteriorly |
| :--- | :--- | :--- | :--- |
| **Thigh** | Lateral intermuscular septum | Anterior (Extensor) Compartment | Posterior (Flexor) Compartment |
| **Leg** | Anterior intermuscular septum | Anterior (Extensor) Compartment | Lateral (Peroneal) Compartment |
| **Leg** | Posterior intermuscular septum | Lateral (Peroneal) Compartment | Posterior (Flexor) Compartment |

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
