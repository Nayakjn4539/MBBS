---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1033
---
# Norma Frontalis

The **Norma Frontalis** is the anterior view of the human skull. It is roughly oval in outline, being wider superiorly than inferiorly. This aspect provides a comprehensive view of the facial skeleton and the anterior portion of the cranial vault.

> [!warning] Diagram Alert
> anterior view of the human skull highlighting the bones, sutures, and foramina of the norma frontalis

#### Bones Forming Norma Frontalis
The anterior aspect of the skull is constructed by the following major bones:
1. **[[frontal bone]]**: Forms the forehead and the superior margin of the orbits.
2. **[[maxilla]] (Right and Left)**: Forms the upper jaw, the boundaries of the nasal aperture, and the floor of the orbits.
3. **Nasal Bones (Right and Left)**: Form the bridge of the nose.
4. **[[zygomatic bone]] (Right and Left)**: Forms the bony prominences of the cheeks and the lateral margins of the orbits.
5. **[[mandible]]**: Forms the entire lower jaw.

---

#### Topographical Subdivisions
For systematic study, the norma frontalis is divided into four distinct regions:

##### 1. Frontal Region
The frontal region is formed entirely by the squamous part of the frontal bone. Its key features include:
*   **Superciliary Arch:** A rounded, curved bony elevation situated just above the medial part of each orbit. It overlies the frontal air sinus and is generally more prominent in males.
*   **Glabella:** A smooth, median bony elevation connecting the right and left superciliary arches.
*   **Nasion:** A median anthropometric landmark at the root of the nose where the internasal suture meets the frontonasal suture. Below the glabella, the skull recedes to form this point.
*   **Frontal Tuber (Eminence):** A low, rounded elevation situated just above the superciliary arch on each side. It is typically more prominent in females and children.

##### 2. Orbital Openings
Each orbital opening is quadrangular in shape and is bounded by four distinct margins:
*   *Supraorbital margin:* Formed by the frontal bone.
*   *Infraorbital margin:* Formed by the maxilla medially and the zygomatic bone laterally.
*   *Medial margin:* Formed by the frontal bone above and the lacrimal crest of the frontal process of the maxilla below.
*   *Lateral margin:* Formed by the zygomatic process of the frontal bone above and the frontal process of the zygomatic bone below.

##### 3. Anterior Bony Aperture of the Nose
Also known as the **piriform aperture** due to its pear-like shape.
*   **Boundaries:** Bounded superiorly by the lower borders of the nasal bones and laterally/inferiorly by the nasal notches of the maxillae.
*   **Anterior Nasal Spine:** A sharp, median bony projection located at the inferior boundary of the piriform aperture, formed by the articulation of the two maxillae.
*   **Rhinion:** The lowermost point of the internasal suture.

##### 4. Lower Part of the Face
This region is primarily formed by the maxilla and the mandible. 
*   **Maxillary Features:** 
    *   *Incisive fossa:* A depression located above the incisor teeth.
    *   *Canine fossa:* A deeper depression situated lateral to the canine eminence (the ridge produced by the root of the canine tooth).
    *   *Alveolar process:* Bears the sockets for the upper teeth.
    *   *Frontal process:* Directed upwards to articulate with the nasal, lacrimal, and frontal bones.
    *   *Zygomatic process:* Short and stout, articulating laterally with the zygomatic bone.

---

#### Sutures of Norma Frontalis

| Suture Name | Articulating Bones |
| :--- | :--- |
| **Internasal** | Between the right and left nasal bones. |
| **Frontonasal** | Between the frontal bone and the two nasal bones. |
| **Nasomaxillary** | Between the nasal bone and the frontal process of the maxilla. |
| **Frontomaxillary** | Between the frontal bone and the frontal process of the maxilla. |
| **Lacrimomaxillary** | Between the lacrimal bone and the maxilla. |
| **Intermaxillary** | Between the right and left maxillae (below the anterior nasal spine). |
| **Zygomaticomaxillary** | Between the zygomatic bone and the zygomatic process of the maxilla. |
| **Zygomaticofrontal** | Between the zygomatic bone and the zygomatic process of the frontal bone. |

---

#### Key Foramina and Transmitted Structures
There are several critical foramina visible on the anterior aspect of the skull that transmit important neurovascular bundles.

*Mnemonic:* To remember the three major foramina that lie in a single vertical line on the face, think of a **"SIM card"**:
*   **S**upraorbital foramen
*   **I**nfraorbital foramen
*   **M**ental foramen
*(These three foramina lie in a vertical sagittal plane passing roughly 2.5 to 3 cm from the midline).*

| Foramen | Location | Transmitting Structures |
| :--- | :--- | :--- |
| **Supraorbital foramen / notch** | Junction of the medial 1/3 and lateral 2/3 of the supraorbital margin (Frontal bone). | Supraorbital nerve and vessels. |
| **Infraorbital foramen** | About 1 cm below the infraorbital margin (Maxilla). | Infraorbital nerve and vessels. |
| **Mental foramen** | On the body of the mandible, midway between upper and lower borders, usually below the premolars. | Mental nerve and vessels. |
| **Zygomaticofacial foramen** | On the lateral surface of the zygomatic bone. | Zygomaticofacial nerve and vessels. |
| **External nasal foramen** | Near the junction of the nasal bone and nasal cartilage. | External nasal nerve. |

---

#### Important Muscle Attachments

| Muscle | Site of Attachment | Action / Note |
| :--- | :--- | :--- |
| **Corrugator supercilii** | Medial part of the superciliary arch. | Draws eyebrows medially and downward (frowning). |
| **Procerus** | Nasal bone near the median plane. | Pulls medial angle of eyebrows down; creates transverse wrinkles over the nasal bridge. |
| **Orbicularis oculi (Orbital part)** | Frontal process of maxilla and the nasal part of the frontal bone. | Closes the eye tightly. |
| **Levator labii superioris alaeque nasi** | Frontal process of the maxilla. | Elevates the upper lip and dilates the nostril. |
| **Zygomaticus major & minor** | Lateral surface of the zygomatic bone. | Draws the angle of the mouth upward and laterally (smiling). |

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
