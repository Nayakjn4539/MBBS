---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb
up: 319
---
# Extensor Retinaculum

### General Features
The extensor retinaculum is an oblique, thickened band of the [[deep fascia]] situated on the back of the wrist. 
*   **Dimensions & Orientation:** It is approximately 2 cm broad vertically and is directed downwards and medially.
*   **Core Function:** It firmly holds the extensor tendons in place, preventing them from "bowstringing" away from the carpal bones during active extension of the wrist and digits.

### Attachments
The retinaculum forms a secure roof over the extensor tendons by anchoring to specific bony landmarks:
*   **Lateral Attachment:** Lower part of the anterior border of the [[radius]] (just above the styloid process of radius).
*   **Medial Attachment:** Styloid process of ulna, the triquetral bone, and the pisiform bone.

### Surface Marking
The surface projection of the extensor retinaculum can be mapped out using two parallel lines:
*   **Upper Border:** Draw a line joining a point on the anterior border of the radius (above its styloid process) to a point on the styloid process of ulna.
*   **Lower Border:** Draw a line joining the lower border of the anterior end of the radius to a point on the triquetral bone.

### Extensor Compartments and Contents
The deep surface of the extensor retinaculum sends vertical septa downwards to attach to the longitudinal ridges on the posterior surfaces of the radius and [[ulna]]. These septa divide the underlying space into **six distinct fibro-osseous compartments**, numbered from lateral to medial (I to VI). 

Every compartment is lined by a synovial sheath that lubricates the tendons, protecting them from friction against the bones and the retinaculum.

> [!warning] Diagram Alert
> cross section of the dorsal wrist showing the six compartments deep to the extensor retinaculum along with their respective tendons, nerves, and vessels

| Compartment | Anatomical Bony Relation | Contents (Tendons, Nerves, and Vessels) |
| :--- | :--- | :--- |
| **Compartment I** | Lateral aspect of radius | [[Abductor pollicis longus]] tendon <br> [[Extensor pollicis brevis]] tendon |
| **Compartment II** | Posterior surface of radius | [[Extensor carpi radialis longus]] tendon <br> [[Extensor carpi radialis brevis]] tendon |
| **Compartment III** | Posterior surface of radius | [[Extensor pollicis longus]] tendon |
| **Compartment IV** | Posterior surface of radius | [[Extensor digitorum]] tendons <br> [[Extensor indicis]] tendon <br> [[Posterior interosseous nerve]] <br> Anterior interosseous artery |
| **Compartment V** | Junction of lower ends of radius and ulna | [[Extensor digiti minimi]] tendon |
| **Compartment VI** | Posterior surface of ulna (between head and styloid process) | [[Extensor carpi ulnaris]] tendon |

#### *Mnemonic for the Extensor Compartments*
To easily recall the number of tendons in each compartment from lateral (I) to medial (VI), remember the "phone number" **221-211**:
*   **Compartment I:** **2** tendons (APL, EPB)
*   **Compartment II:** **2** tendons (ECRL, ECRB)
*   **Compartment III:** **1** tendon (EPL)
*   **Compartment IV:** **2** main tendon groups (ED, EI) — *Don't forget the hidden passengers: the nerve and artery!*
*   **Compartment V:** **1** tendon (EDM)
*   **Compartment VI:** **1** tendon (ECU)

### Clinical Anatomy
*   **De Quervain's Tenovaginitis (or De Quervain's disease):** This condition arises from an inflammatory thickening of the synovial sheath shared by the tendons of the abductor pollicis longus and extensor pollicis brevis within **Compartment I**. It causes severe, localized pain on the lateral side of the wrist, which worsens with movements of the thumb.
*   **[[Ganglion Cyst]]:** A benign, cystic swelling frequently found on the dorsum of the wrist. It is formed by the mucoid degeneration of the [[synovial sheaths]] enveloping the extensor tendons as they pass beneath the extensor retinaculum.
*   **Tendon Attrition and Rupture:** The tendon of the extensor pollicis longus (in Compartment III) is highly susceptible to friction-induced degeneration and delayed rupture. This often happens following a Colles' fracture of the distal radius, as the tendon sharply hooks around the bony prominence of the dorsal tubercle of the radius (Lister's tubercle).

---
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
