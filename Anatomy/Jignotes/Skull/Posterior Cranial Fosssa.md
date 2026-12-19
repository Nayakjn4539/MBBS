---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1056
---
# Posterior Cranial Fosssa

### Gross Anatomy of the Posterior Cranial Fossa

The posterior cranial fossa is the largest and deepest of the three cranial fossae. It primarily houses the hindbrain, which consists of the cerebellum behind and the pons and medulla oblongata in front. 

#### Boundaries
The boundaries separating the posterior cranial fossa from the middle cranial fossa and the exterior of the skull are formed by several bony landmarks:
*   **Anteriorly:** Bounded by the superior border of the petrous temporal bone and the dorsum sellae of the sphenoid bone.
*   **Posteriorly:** Bounded by the squamous part of the occipital bone.
*   **Laterally (on each side):** Bounded by the mastoid part of the temporal bone and the mastoid angle of the parietal bone.

#### Floor and Bony Features
The floor of the posterior cranial fossa is highly irregular to accommodate the structures of the brainstem and cerebellum, and is divided into median and lateral areas.

**Median Area Features:**
*   **Clivus:** A sloping surface located just in front of the foramen magnum. It is formed by the fusion of the posterior part of the body of the sphenoid bone (including the dorsum sellae) with the basilar part of the occipital bone (basiocciput). It is related to the basilar plexus of veins and supports the pons and medulla.
*   **Foramen magnum:** Located in the middle of the floor, it is the largest foramen in the skull, opening downwards into the vertebral canal. The anterior part is narrow because it is overlapped by the medial surfaces of the occipital condyles.
*   **Internal Occipital Protuberance:** Located on the squamous part of the occipital bone, opposite the external occipital protuberance. It is related to the confluence of sinuses and grooved on each side by the beginning of the transverse sinuses.
*   **Internal Occipital Crest:** Runs in the median plane from the internal occipital protuberance to the foramen magnum, where it forms a shallow depression known as the vermian fossa. It gives attachment to the falx cerebelli.

**Lateral Area Features:**
*   Formed by the condylar (lateral) part of the occipital bone, the posterior surface of the petrous temporal bone, the mastoid temporal bone, and the mastoid angle of the parietal bone.
*   **Jugular Tubercle:** Found near the foramen magnum and is grooved by the 9th, 10th, and 11th cranial nerves as they pass to the jugular foramen.
*   **Subarcuate Fossa:** Located on the posterior surface of the petrous temporal bone, it lies below the arcuate eminence and lodges the flocculus of the cerebellum.
*   **Sigmoid Sulcus:** A prominent groove on the mastoid part of the temporal bone that lodges the sigmoid sinus. It begins as a downward continuation of the transverse sulcus and ends at the jugular foramen. The mastoid foramen opens into its upper part.

#### Major Foramina and Transmitting Structures

| Foramen/Aperture | Location | Key Structures Transmitted |
| :--- | :--- | :--- |
| **Foramen Magnum** | Floor of the fossa (central) | Medulla oblongata, meninges, vertebral arteries and venous plexus, meningeal branches of vertebral arteries, and spinal roots of accessory nerves. |
| **Jugular Foramen** | Posterior end of the petro-occipital fissure | **Anterior part:** Inferior petrosal sinus, meningeal branch of ascending pharyngeal artery. <br> **Middle part:** Cranial nerves IX, X, and XI. <br> **Posterior part:** Internal jugular vein, meningeal branch of occipital artery. |
| **Hypoglossal Canal** | Anterosuperior to the occipital condyles | Hypoglossal nerve (CN XII). |
| **Internal Acoustic Meatus** | Posterior surface of the petrous temporal bone | Facial nerve (CN VII), Vestibulocochlear nerve (CN VIII), and labyrinthine vessels. |

*Mnemonic for cranial nerves passing through the Jugular Foramen:* 
**GVA** - **G**lossopharyngeal (IX), **V**agus (X), **A**ccessory (XI).

#### Nerve Supply to the Dura Mater
The dura mater lining the floor of the posterior cranial fossa has a rich nerve supply, making it highly sensitive to pain. It is supplied chiefly by recurrent branches from the first, second, and third cervical spinal nerves, and partly by the meningeal branches of the 9th (glossopharyngeal) and 10th (vagus) cranial nerves.

#### Clinical Anatomy
*   **Skull Base Fractures:** A fracture involving the posterior cranial fossa causes blood to seep downwards, leading to bruising over the mastoid region. This bruising typically extends down over the sternocleidomastoid muscle.
*   **Herniation:** Because the brainstem sits in this enclosed fossa directly above the foramen magnum, increased intracranial pressure can force the cerebellar tonsils down through the foramen magnum (tonsillar herniation), pressing on the medulla oblongata and potentially causing fatal respiratory arrest.

> [!warning] Diagram Alert
> Map of the posterior cranial fossa showing its bony boundaries, major foramina, and the grooves for venous sinuses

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
