---
status: pending
tags: []
subject: Anatomy
topic: Bone And Cartilage
up: 24
---

# Movements Allowed by Various Joints

### Functional Classification of Joints Based on Mobility
The joints of the human body are primarily categorized into three functional classes based on the degree of mobility they permit. 

*   **Synarthrosis (Immovable Joints):** Typically represented by [[fibrous joints]] where bones are rigidly united by fibrous tissue. Examples include the sutures of the skull and gomphosis (the peg-and-socket joint of a tooth root in its alveolar bone).
*   **Amphiarthrosis (Slightly Movable Joints):** Represented by secondary cartilaginous joints (or symphyses). The articulating bones are covered by [[hyaline cartilage]] and united by a compressible disc of [[fibrocartilage]], permitting limited mobility. Examples include the [[pubic symphysis]] and the intervertebral joints between vertebral bodies.
*   **Diarthrosis (Freely Movable Joints):** Represented by [[synovial joints]]. These joints feature a joint cavity filled with synovial fluid, which acts as a lubricant, allowing a wide range of movements.

> [!warning] Diagram Alert
> Flowchart classifying joints structurally and functionally with corresponding examples

### Categories of Joint Movements
Movements occurring specifically at synovial joints are categorized into four major kinematic groups:

1.  **Gliding movement (Translation):** Relatively flat articular surfaces slide back-and-forth or side-to-side over one another. The angle between the bones does not change significantly.
2.  **Angular movements:** The angle between articulating bones either increases or decreases. 
    *   **Flexion:** Bending that decreases the joint angle (e.g., bending the [[elbow joint]]).
    *   **Extension:** Straightening that increases the joint angle (e.g., straightening the [[knee joint]]).
    *   **Abduction:** Movement of a bone away from the midline of the body.
    *   **Adduction:** Movement of a bone toward the midline of the body.
    *   **Lateral flexion:** Sideways movement of the trunk at the waist.
3.  **Rotary movements:** 
    *   **Rotation:** A bone pivots or revolves around its own longitudinal axis (e.g., medial rotation or lateral rotation of the [[femur]]).
    *   **Circumduction:** A sequential combination of flexion, abduction, extension, and adduction. The distal end of the body part moves in a circle, carving a cone shape in space.

### Synovial Joints: Structural Classification and Permitted Movements
The architectural shape of the articular surfaces at a synovial joint dictates its degrees of freedom and the specific movements allowed. 

**Mnemonic to remember the 6 main types of synovial joints:**
**P**laying **H**ide & **P**eek **E**very **S**unday **B**reak
*(**P**lane, **H**inge, **P**ivot, **E**llipsoid, **S**addle, **B**all-and-socket)*

| Type of Synovial Joint | Degrees of Freedom / Axes | Permitted Movements | Classic Examples |
| :--- | :--- | :--- | :--- |
| **Plane joint** *(Gliding joint)* | Non-axial / Multiaxial | Gliding movement (sliding/translation) in various directions. | Intercarpal joints, Intertarsal joints, [[Acromioclavicular joint]], [[Sacroiliac joint]]. |
| **Hinge joint** *(Ginglymus)* | Uniaxial | Flexion and extension only. | Elbow joint, [[Ankle joint]], [[Interphalangeal joints]]. |
| **Pivot joint** *(Trochoid joint)* | Uniaxial | Rotation around a longitudinal axis. | Superior radioulnar joint, Inferior radioulnar joint, Median atlantoaxial joint. |
| **Condylar joint** *(Bicondylar)* | Biaxial | Mainly flexion and extension, with limited rotation allowed. | Knee joint, Temporomandibular joint. |
| **Ellipsoid joint** | Biaxial | Flexion, extension, abduction, adduction, and circumduction. Typical rotation does not occur. | Wrist joint (Radiocarpal joint), [[Metacarpophalangeal joints]], Atlanto-occipital joints. |
| **Saddle joint** *(Sellar joint)* | Biaxial / Multiaxial | Flexion, extension, abduction, adduction, and conjunct rotation. | [[First carpometacarpal joint]] (thumb), [[Sternoclavicular joint]], [[Calcaneocuboid joint]]. |
| **Ball-and-socket joint** *(Spheroidal)* | Multiaxial | Flexion, extension, abduction, adduction, circumduction, and rotation. Highly mobile. | [[Shoulder joint]] (Glenohumeral joint), [[Hip joint]], [[Talocalcaneonavicular joint]]. |

> [!warning] Diagram Alert
> Illustrations of the six types of synovial joints demonstrating their articular surface shapes and planes of movement

### Specific Specialized Movements
Certain joints permit highly specialized movements that do not strictly fall into standard angular or rotational paradigms:
*   **Supination & Pronation:** Specific to the forearm via the radioulnar joints. Supination turns the palm upward (giving/receiving position); pronation turns the palm downward.
*   **Inversion & Eversion:** Specific to the foot via the [[subtalar joint]] and transverse tarsal joints. Inversion elevates the medial border of the foot; eversion elevates the lateral border of the foot.
*   **Opposition:** Unique to the first carpometacarpal joint of the thumb, enabling the tip of the thumb to touch the tips of the other fingers (crucial for grasping).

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
