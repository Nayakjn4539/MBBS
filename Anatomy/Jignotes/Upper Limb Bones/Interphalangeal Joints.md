---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 302
---

# Interphalangeal Joints

### Interphalangeal Joints of the Upper Limb

The interphalangeal joints of the hand are **uniaxial hinge joints** (a variety of [[synovial joints]]). 

### Articular Surfaces
*   They are formed between the pulley-shaped head of the more proximal phalanx and the shallow, reciprocally contoured base of the adjacent distal phalanx.
*   The thumb possesses only one interphalangeal joint, whereas the second to fifth digits each possess a proximal interphalangeal joint (PIP) and a distal interphalangeal joint (DIP).

> [!warning] Diagram Alert
> Sagittal and coronal sections of a digital interphalangeal joint demonstrating the articular surfaces, fibrous capsule, collateral ligaments, and the thick volar plate

### Joint Capsule and Ligaments
Each interphalangeal joint is surrounded by a fibrous capsule that is lined internally by a synovial membrane. The stability of the joint is actively and passively maintained by a highly specialized ligamentous complex:
*   **Palmar ligament (or Volar plate)**: A thick, dense, fibrocartilaginous plate that replaces the anterior (palmar) part of the joint capsule. It is firmly attached to the base of the distal bone and loosely attached to the proximal bone. Its primary function is to prevent hyperextension of the joint. At the proximal interphalangeal joint, the fibrous flexor sheath inserts into the side of the volar plate as well as the base and neck of the proximal phalanx, conferring exceptional stability.
*   **Collateral ligaments**: Two strong oblique bands placed at the medial and lateral sides of the joint. Each runs downwards and forwards from the head of the proximal bone to the base of the distal bone. They remain taut in flexion and relaxed in extension.

### Factors Maintaining Stability
The proximal interphalangeal joint is remarkably stable in all positions. This stability is conferred by:
1.  The congruency of the **articular contours** of the joint surfaces.
2.  The three-dimensional "box" arrangement produced by the **collateral ligament-volar plate complex**.
3.  Secondary dynamic stabilization provided by the **flexor tendons** and **extensor tendons** crossing the joint.

### Movements and Muscle Actions
As hinge joints, the primary active movements permitted are **flexion** and **extension**.
*   **Range of Motion**: The range of movement is considerably greater at the proximal interphalangeal joint than at the distal interphalangeal joint.
*   **Rotational Component**: Flexion and extension are accompanied by a slight rotation. During flexion, this rotation turns the digital pulps into slight supination to face the opposed thumb, optimizing the precision grip. An opposite rotation occurs during extension.
*   **Limitation**: Extension is structurally limited by the tension of the digital flexors and is abruptly terminated by the tension in the palmar ligaments.

| Movement | Target Joint | Principal Muscles |
| :--- | :--- | :--- |
| **Flexion** | PIP joints (Digits 2-5) | [[Flexor digitorum superficialis]] |
| **Flexion** | DIP joints (Digits 2-5) | [[Flexor digitorum profundus]] |
| **Flexion** | Thumb IP joint | [[Flexor pollicis longus]] |
| **Extension** | PIP and DIP joints (Digits 2-5) | [[Lumbricals]], Palmar interossei, and Dorsal interossei (acting via the [[Dorsal digital expansion]]) |
| **Extension** | Thumb IP joint | [[Extensor pollicis longus]] |

### Clinical Anatomy
*   **[[Orthopaedics/Jignotes/Joint Disorders/Rheumatoid Arthritis]]**: The proximal interphalangeal joint and metacarpophalangeal joint are highly susceptible to this chronic inflammatory systemic disease, leading to synovial proliferation and characteristic deformities of the fingers.
*   **Boutonnière deformity**: Caused by a rupture of the central slip of the extensor expansion at the proximal interphalangeal joint. Consequently, the lateral bands slide palmarward (anterior to the axis of the joint). The displaced bands cause the PIP joint to act as a flexor while hyperextending the DIP joint.
*   **Mallet finger**: Results from an avulsion or rupture of the terminal extensor tendon at its insertion into the base of the distal phalanx. This leads to an inability to actively extend the distal interphalangeal joint, leaving the fingertip permanently flexed.
*   **Swan neck deformity**: Characterized by hyperextension of the proximal interphalangeal joint coupled with flexion of the distal interphalangeal joint. It is commonly seen in advanced rheumatoid arthritis due to severe ligamentous and capsular laxity.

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
