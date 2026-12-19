---
status: pending
tags: []
subject: Anatomy
topic: Thoracic Muscles
up: 473
---

# Internal Intercostal Muscles

The internal intercostal muscles constitute the intermediate layer of the thoracic musculature within the intercostal spaces. They play a significant role in altering the dimensions of the thoracic cavity during the respiratory cycle, specifically during [[expiration]]. 

#### Extent and Location
*   **Anteriorly:** The muscle fibers extend to the lateral border of the [[sternum]] and are present between the costal cartilages.
*   **Posteriorly:** The muscle fibers extend only up to the angle of the rib. From the angle to the vertebral column, the muscle is replaced by the thin aponeurotic internal intercostal membrane (also known as the posterior intercostal membrane).

#### Attachments and Fiber Orientation

| Feature | Anatomical Description |
| :--- | :--- |
| **Superior Attachment (Origin)** | Originates from the floor of the costal groove of the rib above. |
| **Inferior Attachment (Insertion)** | Inserts into the superior, blunt upper border of the rib below. |
| **Fiber Direction** | The fibers run downwards, backwards, and laterally (posteroinferiorly). Their alignment is strictly at right angles to the overlying [[external intercostal muscles]]. |

> [!warning] Diagram Alert
> Cross-section of a typical intercostal space demonstrating the external, internal, and innermost intercostal muscles along with the neurovascular bundle

#### Topographical Relations and the Neurovascular Plane
*   **Superficial:** Covered by the external intercostal muscles.
*   **Deep:** Separated from the innermost intercostal muscles (intercostalis intimi) and the endothoracic fascia by the neurovascular plane.
*   **Neurovascular Bundle:** The main intercostal vessels and intercostal nerve course between the internal intercostal muscles and the innermost intercostal muscles. This bundle is safely tucked into the upper part of the intercostal space, directly under the costal groove. 

> **Mnemonic:** To remember the superior-to-inferior arrangement of the structures sheltered by the internal intercostal muscles in the costal groove, use **VAN**:
> *   **V** - Intercostal Vein
> *   **A** - Intercostal Artery
> *   **N** - Intercostal Nerve

#### Blood Supply and Innervation
*   **Arterial Supply:** Supplied by the [[anterior intercostal arteries]] and the [[posterior intercostal arteries]] running within the respective intercostal spaces.
*   **Venous Drainage:** Drained by the corresponding [[anterior intercostal veins]] and [[posterior intercostal veins]].
*   **Nerve Supply:** Innervated by the corresponding intercostal nerves (ventral rami of the thoracic spinal nerves T1-T11).

#### Actions
*   **Respiration:** The internal intercostal muscles are primarily active during forced expiration. 
*   **Mechanical Action:** By pulling the ribs downwards and inwards, they decrease the anteroposterior and transverse diameters of the thoracic cavity, thereby expelling air out of the lungs.
*   **Structural Integrity:** Along with the other layers of the intercostal muscles, they maintain the tone of the intercostal spaces, preventing the spaces from bulging outward during expiration or being sucked inward during [[inspiration]].

#### Clinical Significance
*   **Pleural Tap (Paracentesis Thoracis):** When a needle is introduced into the thoracic cavity to drain fluid, it must pass through the internal intercostal muscles. The needle is always inserted immediately above the upper border of the lower rib to avoid piercing the main neurovascular bundle positioned at the upper aspect of the intercostal space.
*   **Intercostal Nerve Block:** Anesthetic agents are injected into the neurovascular plane between the internal intercostal muscles and the innermost intercostal muscles, targeting the lower border of the upper rib where the nerve primarily lies.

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
