---
status: pending
tags: []
subject: Anatomy
topic: Eye
up: 1193
---

# Orbit

### Features of the Orbit
The orbits are bilateral, bony, pyramidal cavities situated on each side of the root of the nose. They function as protective sockets for the eyeballs and allow for their rotatory movements. 
*   **Axes**: The medial walls of both orbits are completely parallel to each other and are separated by a distance of approximately 2.5 cm. The lateral walls, however, are set at right angles to each other. 
*   **Volume and Occupancy**: The eyeball occupies only the anterior one-third of the orbital cavity, representing about one-fifth of the total orbital volume. The rest of the space is heavily padded with orbital fat and connective tissue.

> [!warning] Diagram Alert
> Pyramidal shape of the bony orbit showing its boundaries, roof, floor, medial wall, lateral wall, and major foramina including superior orbital fissure and optic canal

### Bony Boundaries of the Orbit
The bony orbit is composed of 7 different skull bones. Its walls exhibit distinct anatomical features and varying degrees of strength.

| Boundary | Bones Forming the Wall | Key Anatomical Features |
| :--- | :--- | :--- |
| **Roof** | • Frontal bone<br>• Sphenoid bone (Lesser wing) | Separates the orbit from the anterior cranial fossa. |
| **Floor** | • Maxilla<br>• Palatine bone<br>• Zygomatic bone | Most common site of orbital fractures (e.g., blow-out fractures). |
| **Medial Wall** | • Sphenoid bone (body)<br>• Maxilla<br>• Lacrimal bone<br>• Ethmoid bone | **Thinnest wall** of the orbit; separated from the ethmoidal air cells. |
| **Lateral Wall** | • Sphenoid bone (Greater wing)<br>• Zygomatic bone | **Thickest wall** of the orbit; separates the orbit from the middle cranial fossa and infratemporal fossa. |

*Mnemonic for Medial Wall Bones:* **SMLE** (Sphenoid, Maxilla, Lacrimal, Ethmoid).

### Contents of the Orbit
The orbital cavity contains the visual apparatus and its supporting neurovascular structures.
*   **The Eyeball**: Occupies the anterior portion of the cavity.
*   **Fascia**: Orbital fascia and bulbar fascia (Tenon's capsule).
*   **Muscles**: The 7 [[extraocular muscles]] (4 recti, 2 obliques, and levator palpebrae superioris) and intraocular muscles.
*   **Vessels**: Ophthalmic artery and its branches, superior and inferior ophthalmic veins, and corresponding lymphatics.
*   **Nerves**: Optic nerve (II), Oculomotor nerve (III), Trochlear nerve (IV), Abducent nerve (VI), branches of the ophthalmic (V1) and maxillary (V2) divisions of the trigeminal nerve, and sympathetic nerves.
*   **Glands & Adipose**: Lacrimal gland and retro-orbital fat.

### Major Foramina and Structures Passing Through
The orbit communicates with the cranial cavity and face via multiple fissures and canals.

#### 1. Superior Orbital Fissure (SOF)
The superior orbital fissure is a cleft between the greater and lesser wings of the sphenoid bone. It is functionally divided into three compartments by the common tendinous ring (Annulus of Zinn).

*   **Superolateral Compartment (Outside the ring):**
    *   Lacrimal nerve (V1).
    *   Frontal nerve (V1).
    *   Trochlear nerve (CN IV).
    *   Superior ophthalmic vein.
    *   *Mnemonic:* **LFT** (Lacrimal, Frontal, Trochlear).
*   **Intermediate Compartment (Inside the ring):**
    *   Superior division of Oculomotor nerve (CN III).
    *   Nasociliary nerve (V1).
    *   Inferior division of Oculomotor nerve (CN III).
    *   Abducent nerve (CN VI).
    *   *Mnemonic:* **SONIA** (Superior oculomotor, Optic (passes through optic canal, not SOF, but closely related inside the ring), Nasociliary, Inferior oculomotor, Abducent). 
*   **Inferomedial Compartment (Outside the ring):**
    *   Inferior ophthalmic vein.

#### 2. Optic Canal
Located in the lesser wing of the sphenoid bone.
*   **Optic nerve (CN II)**.
*   **Ophthalmic artery**.

#### 3. Inferior Orbital Fissure (IOF)
Lies between the greater wing of the sphenoid and the maxilla.
*   Infraorbital vessels and nerve.
*   Zygomatic nerve.
*   Veins connecting the inferior ophthalmic vein to the pterygoid venous plexus.

### Applied Anatomy
*   **Orbital Blow-out Fractures:** Sudden increases in intra-orbital pressure (e.g., from a punch or tennis ball) usually fracture the *floor* of the orbit (maxilla), as it is structurally the weakest boundary, despite the medial wall being the thinnest. This can lead to herniation of orbital contents into the maxillary sinus.
*   **Exophthalmos (Proptosis):** Abnormal forward protrusion of the eyeball. Commonly caused by hyperthyroidism (Graves' disease) leading to swelling of the extraocular muscles and orbital fat, or by retro-orbital tumors pushing the globe forward.
*   **Cavernous Sinus Thrombosis:** The facial veins communicate with the superior and inferior ophthalmic veins. Because these veins are valveless, infections from the "dangerous area of the face" can track backward into the orbit and ultimately into the cavernous sinus.
*   **Ocular Muscle Paralysis (Squint):** Innervation of the extraocular muscles dictates clinical presentation in nerve palsies. 
    *   *Mnemonic for Innervation:* **LR6 SO4 Rest 3**.
    *   **L**ateral **R**ectus is supplied by CN **VI** (Abducent).
    *   **S**uperior **O**blique is supplied by CN **IV** (Trochlear).
    *   **Rest** of the muscles are supplied by CN **III** (Oculomotor).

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
