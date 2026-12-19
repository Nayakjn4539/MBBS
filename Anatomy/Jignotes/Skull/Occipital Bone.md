---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1046
---
# Occipital Bone

### General Features and Location
The occipital bone is a trapezoid-shaped, internally concave bone that forms much of the back and the base of the cranium. It is situated at the posterior and inferior aspects of the skull and serves as the primary skeletal housing for the posterior cranial fossa. Its central feature is the foramen magnum, which represents the largest foramen of the skull and provides the major communication pathway between the cranial cavity and the vertebral canal. 

> [!warning] Diagram Alert
> internal and external surfaces of the occipital bone highlighting the squamous, basilar, and condylar parts with major foramina

### Parts of the Occipital Bone
Morphologically, the occipital bone is divided into three distinct parts oriented around the foramen magnum: the squamous part (above and behind), the basilar part (in front), and the two condylar or lateral parts (on each side).

#### 1. Squamous Part
The squamous part is an expanded, curved plate located posterosuperior to the foramen magnum. It is bounded by two lambdoid borders superiorly and two mastoid borders inferiorly.
*   **External Surface:**
    *   **External occipital protuberance:** A prominent median projection marking the junction of the head and the neck. The most prominent point on this structure is known as the *inion*. 
    *   **External occipital crest:** A midline ridge extending descending from the external occipital protuberance to the foramen magnum.
    *   **Nuchal lines:** Curved ridges traversing laterally. The **superior nuchal lines** extend laterally from the external occipital protuberance. The **inferior nuchal lines** originate from the middle of the external occipital crest. Occasionally, *highest nuchal lines* are visible above the superior lines. 
*   **Internal Surface:**
    *   **Internal occipital protuberance:** A central elevation situated opposite the external protuberance, related to the confluence of venous sinuses.
    *   **Internal occipital crest:** Runs inferiorly from the internal protuberance to the foramen magnum, giving attachment to the falx cerebelli and bifurcating near the foramen to form the shallow vermian fossa.
    *   **Grooves for venous sinuses:** Broad grooves extend from the internal protuberance housing the transverse sinuses (laterally) and the superior sagittal sinus (superiorly).
    *   The internal surface is divided into four distinct fossae: two superior (cerebral) fossae for the occipital lobes of the cerebrum, and two inferior (cerebellar) fossae for the cerebellar hemispheres.

#### 2. Basilar Part (Basiocciput)
The basilar part is a quadrilateral-shaped mass lying anterior to the foramen magnum.
*   **Superior Surface:** Slopes superiorly and anteriorly to fuse with the body of the sphenoid bone, forming the clivus. The clivus supports the pons and medulla oblongata. Its lower part gives attachment to the apical ligament of the dens, the upper vertical band of the cruciate ligament, and the membrana tectoria.
*   **Inferior Surface:** Presents a small midline elevation called the **pharyngeal tubercle** (located just anterior to the foramen magnum) which provides attachment for the pharyngeal raphe. 

#### 3. Condylar (Lateral) Parts
Located on either side of the foramen magnum, these parts feature critical articular and neurovascular structures.
*   **Occipital Condyles:** Oval-shaped articular prominences situated on the anterolateral margins of the foramen magnum. Their long axes are directed forwards and medially. They articulate with the superior articular facets of the atlas (C1) to form the atlanto-occipital joints.
*   **Jugular Process:** Extends laterally from the condyles and forms the posterior boundary of the jugular foramen.
*   **Jugular Tubercle:** An internal prominence overlying the occipital condyle, which is grooved by the glossopharyngeal (IX), vagus (X), and accessory (XI) cranial nerves as they travel toward the jugular foramen.

### Foramina and Transmitting Structures

| Foramen / Canal | Location | Key Structures Transmitted |
| :--- | :--- | :--- |
| **Foramen Magnum** | Central opening of the occipital bone | Medulla oblongata, meninges, vertebral arteries, meningeal branches of vertebral arteries, spinal roots of the accessory nerves (XI), apical ligament of the dens, and tectorial membrane. |
| **Hypoglossal Canal** | Anterosuperior to the occipital condyles | hypoglossal canal transmits the Hypoglossal nerve (XII), meningeal branch of ascending pharyngeal artery, and an emissary vein. |
| **Condylar Canal** | Floor of the condylar fossa (posterior to the condyles); occasionally absent | Emissary vein connecting the sigmoid sinus to the suboccipital venous plexus. |
| **Jugular Foramen** | Formed between the jugular notch of the occipital bone and the petrous temporal bone | Glossopharyngeal (IX), Vagus (X), and Accessory (XI) nerves; internal jugular vein, inferior petrosal sinus. |

### Ossification and Development
*   The occipital bone ossifies in four parts: one squamous, two condylar (lateral), and one basilar part. 
*   The base of the skull (basiocciput and exocciput) develops via endochondral ossification from the four occipital sclerotomes.
*   The upper segment of the squamous part undergoes intramembranous ossification. Occasionally, this membranous portion fails to fuse with the rest of the bone, remaining as a separate triangular bone called the *interparietal bone* (or Inca bone).

### Articulations
The occipital bone articulates with six bones:
1.  **Parietal bones (x2):** At the lambdoid suture.
2.  **Temporal bones (x2):** At the occipitomastoid sutures.
3.  **Sphenoid bone (x1):** At the spheno-occipital synchondrosis, which eventually fuses to form a solid bony base.
4.  **Atlas/C1 vertebra (x1):** Via the occipital condyles at the atlanto-occipital joints.

***

**Mnemonic to remember structures passing through the Foramen Magnum:**
*“**M**ake **V**ery **S**pecial **M**argaritas”*
*   **M**edulla oblongata
*   **V**ertebral arteries
*   **S**pinal roots of the accessory nerve (XI)
*   **M**eninges

***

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
