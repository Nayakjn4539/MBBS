---
status: pending
tags: []
subject: Anatomy
topic: Skull
up: 1044
---
# Zygomatic Bone

### Zygomatic Bone (Cheek Bone)

The zygomatic bone is a small, quadrilateral bone situated in the upper and lateral part of the face. It plays a crucial structural role by forming the prominence of the cheeks and contributing to the lateral and inferior boundaries of the facial skeleton. 

Functionally and structurally, it bridges the gap between the eye and the ear by participating in the formation of the Zygomatic Arch. Furthermore, it forms portions of the floor and lateral wall of the [[Orbit]], as well as the walls of the temporal and infraorbital fossae.

> [!warning] Diagram Alert
> Anterior, lateral, and orbital views of the zygomatic bone showing its surfaces, processes, and foramina

### Features of the Zygomatic Bone

The zygomatic bone presents with three distinct surfaces, five borders, and two processes. 

#### Surfaces
| Surface | Characteristics and Landmarks |
| :--- | :--- |
| **Lateral Surface** | Smooth and convex; presents the *zygomaticofacial foramen* which transmits the zygomaticofacial nerve. Gives origin to the zygomaticus muscles. |
| **Temporal Surface** | Smooth and concave; oriented posteromedially. It presents the *zygomaticotemporal foramen* on its deep surface. |
| **Orbital Surface** | Smooth and concave; forms the anterolateral part of the orbital floor and lateral wall. It contains one or two *zygomatico-orbital foramina* that lead internally to the zygomaticofacial and zygomaticotemporal foramina. |

#### Borders
The bone is demarcated by five borders:
1. **Anterosuperior (Orbital) border:** Forms the inferolateral margin of the orbit.
2. **Anteroinferior (Maxillary) border:** Articulates with the maxilla.
3. **Temporal border:** Projects backward.
4. **Posteroinferior border:** Lower free edge.
5. **Posteromedial border:** Articulates with the greater wing of the sphenoid.

#### Processes
1. **Frontal Process:** Directed upwards to articulate with the zygomatic process of the frontal bone at the *frontozygomatic suture*. It forms the majority of the lateral orbital margin. 
2. **Temporal Process:** Directed backwards to articulate with the zygomatic process of the temporal bone, completing the zygomatic arch.

---

### Articulations

The zygomatic bone acts as a central connecting pillar on the lateral face, articulating with four bones:
*   **Frontal bone:** At the frontozygomatic suture.
*   **[[Maxilla]]:** At the zygomaticomaxillary suture.
*   **Temporal bone:** At the temporozygomatic suture (forming the zygomatic arch).
*   **Sphenoid bone:** At the sphenozygomatic suture (articulating with the greater wing of the sphenoid).

> **Mnemonic for Zygomatic Articulations:**
> **F**ace **M**akes **T**he **S**mile 
> (**F**rontal, **M**axilla, **T**emporal, **S**phenoid)

---

### Muscle Attachments

*   **Zygomaticus minor:** Arises from the lateral surface of the zygomatic bone, just below the zygomaticofacial foramen.
*   **Zygomaticus major:** Arises from the lateral surface of the zygomatic bone, positioned lateral to the origin of the zygomaticus minor.

---

### Important Foramina and Contents

| Foramen | Transmitted Structures |
| :--- | :--- |
| **Zygomatic foramen** | Zygomatic nerve |
| **Zygomaticofacial foramen** | Zygomaticofacial nerve |
| **Zygomaticotemporal foramen** | Zygomaticotemporal nerve |

---

### Surface Anatomy and Bony Landmarks

The zygomatic bone provides several palpable landmarks critical for clinical examination and surface mapping:
*   **Frontozygomatic suture:** Can be palpated as a slight depression in the upper part of the lateral orbital margin.
*   **Marginal tubercle (Whitnall's tubercle):** Located a short distance below the frontozygomatic suture, situated along the posterior border of the frontal process of the zygomatic bone.
*   **Jugal point:** The anatomical landmark representing the anterior end of the upper border of the zygomatic arch, exactly where it meets the frontal process of the zygomatic bone.

---

### Clinical Anatomy

*   **Fractures:** Because the bones of the viscerocranium (facial skeleton) are delicate, the zygomatic bone and its associated arch are highly susceptible to fractures from direct facial trauma (e.g., typical zygomatic fractures).
*   **Surgical Approaches:** Knowledge of the anatomy of the [[Temporal Fossa]] and zygomatic arch is exploited in surgical reductions of facial fractures, such as utilizing the Gillies approach to elevate a depressed zygomatic arch fracture. 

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
