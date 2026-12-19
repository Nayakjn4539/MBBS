---
status: pending
tags: []
subject: Anatomy
topic: Neck
up: 1137
---
# Stylomandibular Ligament

The **stylomandibular ligament** is a specialized, thickened fascial band in the neck. It is classically described as an accessory ligament of the temporomandibular joint (TMJ) and plays a crucial role in compartmentalizing the glandular structures of the upper neck.

#### Origin and Formation
*   It is formed by a distinct thickening of the investing layer of the deep cervical fascia.
*   It is a key component of the **styloid apparatus**, which consists of three muscles and two ligaments attaching to the styloid process.

#### Anatomical Attachments
*   **Superior Attachment:** It attaches to the apex and the adjacent lateral surface of the styloid process of the temporal bone.
*   **Inferior Attachment:** It stretches downwards and forwards to insert into the angle and the adjacent posterior border of the ramus of the [[mandible]].

#### Relations and Functions
*   **Glandular Compartmentalization:** The ligament acts as a strong anatomical septum that separates the [[parotid gland]] (located superiorly and posteriorly) from the [[submandibular gland]] (located inferiorly and anteriorly).
*   **Vascular Relations:** The external carotid artery crosses the tip of the styloid process superficially and pierces the stylomandibular ligament as it ascends into the parotid region.
*   **Biomechanics:** Despite being grouped as an accessory ligament of the TMJ, its specific position and orientation dictate that it does not mechanically constrain the normal functional movements of the lower jaw.

| Feature | Description |
| :--- | :--- |
| **Fascial Origin** | Investing layer of the deep cervical fascia |
| **Superior Attachment** | Lateral surface and apex of the styloid process |
| **Inferior Attachment** | Angle and posterior border of the mandibular ramus |
| **Structures Separated** | Parotid and submandibular salivary glands |
| **Piercing Structure** | External carotid artery |

#### Clinical Anatomy
*   **Submandibular Gland Excision:** During the surgical removal of the submandibular salivary gland, the related arterial supply (such as the facial artery or branches of the external carotid) must be securely ligated *before* division. If it is cut before being secured, the artery may retract deeply through the stylomandibular ligament into the upper neck, causing severe and highly inaccessible hemorrhage. 
*   **Infections:** Because it forms a dense fascial barrier, it prevents the direct spread of localized superficial infections between the parotid and submandibular fascial spaces.

> [!warning] Diagram Alert
> lateral view of the neck and jaw showing the styloid process, angle of the mandible, stylomandibular ligament, and its separation of the parotid and submandibular glands

#### Mnemonic for the Styloid Apparatus
To remember the structures attached to the styloid process (3 Muscles, 2 Ligaments), use the mnemonic:
**"S**ome **H**appy **P**eople **M**ake **H**istory"
*   **S**tylo**G**lossus (Muscle)
*   **S**tylo**H**yoid (Muscle)
*   **S**tylo**P**haryngeus (Muscle)
*   **S**tylo**M**andibular (Ligament)
*   **S**tylo**H**yoid (Ligament)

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
