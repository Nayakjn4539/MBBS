---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 294
---

# Sternoclavicular Joint

### Overview of the Sternoclavicular Joint

The sternoclavicular joint is a highly mobile synovial joint of the saddle joint (or sellar) variety. It represents the only direct skeletal articulation between the upper limb and the axial skeleton. 

*   **Compound Joint:** It is formed by three elements: the medial (sternal) end of the [[clavicle]], the clavicular notch of the manubrium sterni, and the superior surface of the first costal cartilage.
*   **Complex Joint:** The joint cavity is completely subdivided into two distinct compartments (superomedial and inferolateral) by an intra-articular fibrocartilaginous disc.

> [!warning] Diagram Alert
> Anterior view and coronal section of the sternoclavicular joint showing the articular disc, joint cavities, and associated ligaments

### Articular Disc

The articular disc is a crucial functional component of the sternoclavicular joint. 

*   **Structure:** It is composed of [[fibrocartilage]] and is thicker peripherally (especially superoposteriorly and inferomedially) than centrally. The central portion of the disc may become perforated in later life.
*   **Attachments:** 
    *   *Superiorly:* Attached to the posterosuperior border of the articular surface of the clavicle.
    *   *Inferiorly:* Attached to the first costal cartilage near its junction with the [[sternum]].
    *   *Peripherally:* Blends into the surrounding fibrous capsule.
*   **Function:** It adapts to the incongruent articular surfaces, acts as a shock absorber, and prevents the medial end of the clavicle from displacing upwards and medially.

### Ligaments of the Sternoclavicular Joint

**Mnemonic to remember the ligaments:** ***CICS*** (The joint is so strong it can take powerful *kicks* without dislocating)
*   **C**ostoclavicular ligament
*   **I**nterclavicular ligament
*   **C**apsular ligament
*   **S**ternoclavicular ligaments (Anterior & Posterior)

| Ligament | Description & Attachments |
| :--- | :--- |
| **Fibrous capsule** | Broad and fibrous, attached to the articular margins of the clavicle, sternum, and first costal cartilage. Lined internally by a synovial membrane. |
| **Anterior sternoclavicular ligament** | A broad band that strengthens the anterior aspect of the joint capsule. |
| **Posterior sternoclavicular ligament** | A band that reinforces the posterior aspect of the capsule. |
| **Interclavicular ligament** | Connects the superior aspects of the medial ends of both clavicles and attaches centrally to the jugular notch (suprasternal notch) of the manubrium. |
| **Costoclavicular ligament** | A very strong, dense structure consisting of anterior and posterior laminae. Attached superiorly to a rough impression on the inferior aspect of the medial clavicle, and inferiorly to the first costal cartilage and first rib. |

### Blood and Nerve Supply

*   **Arterial Supply:** Branches from the [[internal thoracic artery]] and the suprascapular artery.
*   **Nerve Supply:** The medial supraclavicular nerve.

### Movements and Biomechanics

Despite being structurally a saddle joint, it functions similarly to a ball-and-socket joint, permitting a wide range of motion essential for shoulder girdle mobility. 

*   **Elevation and Depression:** The lateral end of the clavicle moves up and down. 
*   **Protraction and Retraction:** The lateral end of the clavicle moves anteriorly and posteriorly.
*   **Rotation:** Anterior and posterior rotation of the clavicle occurs along its long axis (up to a maximal range of 30 degrees). This rotation is critical during overhead movements of the upper limb.
*   The movements at the medial end of the clavicle are fundamentally translations or gliding motions.

### Clinical Anatomy

*   **Weight Transmission & Fracture vs. Dislocation:** The weight of the upper limb is transmitted from the [[scapula]] to the clavicle via the coracoclavicular ligament, and then from the clavicle to the axial skeleton via the sternoclavicular joint and the costoclavicular ligament. Because these ligaments are remarkably strong, direct or indirect trauma usually causes a fracture of the clavicle (typically in the middle third) rather than a dislocation of the sternoclavicular joint.
*   **Degenerative Changes:** Age-related degeneration of the sternoclavicular joint and ossification of the costoclavicular ligament (leading to claviculocostal synostosis) are conditions found almost exclusively in females over the age of 50.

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
