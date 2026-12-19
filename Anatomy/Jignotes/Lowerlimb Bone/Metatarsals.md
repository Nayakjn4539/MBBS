---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Bone
up: 798
---

# Metatarsals

### General Features
The metatarsals consist of five miniature long bones located in the distal half of the foot, connecting the tarsus to the phalanges. They are numbered from medial to lateral (1st to 5th). Each metatarsal bone possesses three main parts:
*   **Head (distal end):** Flattened from side-to-side. The heads articulate with the proximal phalanges, and their articular surfaces extend further on the plantar surface than on the dorsal surface.
*   **Shaft:** Long and slender (except for the 1st metatarsal), tapering distally from the base to the head. The shaft is longitudinally convex on its dorsal aspect and concave on its plantar aspect. 
*   **Base (proximal end):** Set obliquely so that it projects backwards and laterally. The bases articulate with the distal row of tarsal bones and with the adjacent metatarsal bases to form the Tarsometatarsal joints.

### Differences Between Metatarsals and Metacarpals
| Feature | Metatarsals | Metacarpals |
| :--- | :--- | :--- |
| **Head and Shaft** | Flattened from side-to-side. | Prismoid in shape. |
| **Shaft Thickness** | Tapers distally. | Uniform thickness. |
| **Dorsal Surface** | Uniformly convex. | Has an elongated, flat triangular area. |
| **Base** | Appears to be cut sharply and obliquely. | Irregularly expanded. |

### Characteristics of Individual Metatarsals

**1st Metatarsal**
*   **Size and Strength:** It is the shortest, thickest, and stoutest of all the metatarsal bones.
*   **Weight Transmission:** Adapted for weight transmission, it carries double the weight (approx. 5 kg via its two sesamoids) compared to the other metatarsals.
*   **Base:** The proximal surface has a kidney-shaped articular facet. 
*   **Head:** The plantar surface of the head features two grooved facets that articulate with two sesamoid bones.

**2nd Metatarsal**
*   **Size:** It is the longest metatarsal bone.
*   **Base:** Has a wedge-shaped base that fits securely into a deep recess formed by the medial, intermediate, and lateral cuneiform bones. 

**3rd Metatarsal**
*   **Base:** The lateral side of the base has one facet for the 4th metatarsal, while the medial side has two facets for articulating with the 2nd metatarsal.

**4th Metatarsal**
*   **Base:** The proximal surface is quadrangular and articulates predominantly with the Cuboid bone. 

**5th Metatarsal**
*   **Base:** Characterized by a prominent tuberosity on its lateral side, which projects proximally and laterally. It articulates proximally with the cuboid.

### Muscle Attachments
*   **Tibialis anterior:** Inserts into the medial surface of the base of the 1st metatarsal (along with the medial cuneiform).
*   **Peroneus longus:** Inserts into the plantar surface of the base of the 1st metatarsal (and the medial cuneiform).
*   **Peroneus brevis:** Inserts into the prominent tuberosity on the lateral side of the base of the 5th metatarsal.
*   **Peroneus tertius:** Inserts into the medial part of the dorsal surface of the base of the 5th metatarsal.
*   **Interossei:** The shafts of the metatarsals give origin to the dorsal and plantar interossei muscles.

> [!warning] Diagram Alert
> Anterior, lateral, and plantar views of the articulated foot highlighting the unique tuberosity of the 5th metatarsal, the stout 1st metatarsal, and the recessed base of the 2nd metatarsal

### Mnemonic
To remember the unique characteristics of the 1st, 2nd, and 5th metatarsals:
**"First is Fat, Second is Stretched, Fifth has a Flange"**
*   **F**irst is **F**at (Stoutest and thickest)
*   **S**econd is **S**tretched (Longest)
*   **F**ifth has a **F**lange (Prominent lateral tuberosity)

### Clinical Anatomy
*   **March Fracture:** A stress fracture commonly occurring in the shaft of the 2nd, 3rd, or 4th metatarsal bones. It is frequently seen in soldiers or policemen due to the repetitive stress of prolonged walking or marching.
*   **Avulsion Fracture of the 5th Metatarsal:** The tuberosity of the 5th metatarsal can be fractured or avulsed due to a sudden, violent pull of the peroneus brevis muscle during an inversion injury of the foot.
*   **Sesamoiditis/Injury:** The two sesamoid bones under the head of the 1st metatarsal bear significant weight and friction, making them susceptible to inflammation or fracture.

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
