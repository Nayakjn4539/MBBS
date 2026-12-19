---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1034
---
# Norma Lateralis

### Bones Forming Norma Lateralis
The lateral view of the skull is composed of several bones that articulate to form the lateral cranium and facial skeleton. The participating bones include:
*   **Frontal bone**
*   **Parietal bone**
*   **Occipital bone** (squamous and condylar parts)
*   **Temporal bone** (squamous, tympanic, mastoid, and petrous parts)
*   **Sphenoid bone** (greater wing)
*   **Zygomatic bone**
*   **Mandible**
*   **Maxilla**
*   **Nasal bone**

### Major Sutures
The articulations between these bones form distinct, immovable cranial sutures:
*   **Coronal suture:** Between the frontal and parietal bones.
*   **Squamous suture:** Between the parietal and squamous temporal bones.
*   **Lambdoid suture:** Between the parietal and occipital bones.
*   **Sphenoparietal suture:** Between the greater wing of the sphenoid and the parietal bone.
*   **Sphenosquamous suture:** Between the greater wing of the sphenoid and squamous temporal bone.
*   **Parietomastoid suture:** Between the parietal bone and the mastoid part of the temporal bone.
*   **Occipitomastoid suture:** Between the occipital bone and the mastoid part of the temporal bone.

### Key Landmarks and Features
*   **Temporal Lines:** The superior and inferior temporal lines begin as a single line from the zygomatic process of the frontal bone and diverge as they arch backward over the parietal bone. The inferior temporal line turns downwards and forwards to become the supramastoid crest on the squamous temporal bone, which is continuous anteriorly with the posterior root of the zygomatic arch.
*   **Zygomatic Arch:** A prominent bony bridge formed by the union of the temporal process of the zygomatic bone and the zygomatic process of the temporal bone.
*   **External Acoustic Meatus:** The bony canal leading to the middle ear, bordered by the tympanic and squamous parts of the temporal bone.
*   **Mastoid Process:** A large, conical, downward-pointing projection of the temporal bone located posterolateral to the external acoustic meatus. 
*   **Styloid Process:** A slender, pointed projection extending downwards and forwards from the inferior surface of the temporal bone.

### Important Regions and Intersections

#### Pterion
The Pterion is an H-shaped sutural junction marking the site of the anterolateral fontanelle in the neonatal skull. It is the weakest point of the skull.
*   **Bones meeting at the Pterion:** Frontal, Parietal, Greater wing of Sphenoid, and Squamous Temporal.
*   *Mnemonic to remember bones of Pterion:* **F**unny **P**eople **S**tudy **T**ime (**F**rontal, **P**arietal, **S**phenoid, **T**emporal).

#### Asterion
The Asterion is a star-shaped sutural junction marking the site of the posterolateral (mastoid) fontanelle in the neonatal skull.
*   **Bones meeting at the Asterion:** Parietal, Occipital, and Mastoid part of the Temporal bone.
*   **Sutures uniting:** Parietomastoid, occipitomastoid, and lambdoid sutures. 

#### Temporal Fossa
The [[Temporal fossa]] is a shallow depression on the side of the skull bounded superiorly by the superior temporal line and inferiorly by the zygomatic arch. It serves as the origin for the temporalis muscle.

### Foramina and Transmitting Structures
Several important foramina are visible on the lateral aspect of the skull.

| Foramen | Transmitting Structures |
| :--- | :--- |
| **Zygomaticofacial foramen** | Zygomaticofacial nerve |
| **Zygomaticotemporal foramen** | Zygomaticotemporal nerve and a minute artery |
| **Mastoid foramen** | Mastoid emissary vein and meningeal branch of occipital artery |

### Clinical Anatomy
*   **Extradural (Epidural) Haemorrhage:** The pterion is clinically vital because it overlies the anterior division of the Middle meningeal artery. A forceful blow to the side of the head (such as in road traffic accidents) can fracture the thin bone at the pterion, tearing the artery. This results in the collection of blood between the skull and the dura mater, leading to an extradural haemorrhage that can rapidly compress the brain.
*   **Mastoiditis:** Infections from the middle ear can easily spread to the mastoid air cells housed within the mastoid process, leading to mastoiditis. Due to its proximity to the transverse-sigmoid sinus complex (which lies deep to the asterion), severe infections may lead to sinus thrombosis.

> [!warning] Diagram Alert
> Lateral view of the skull highlighting the constituent bones, major sutures, temporal lines, Pterion, Asterion, and zygomatic arch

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
