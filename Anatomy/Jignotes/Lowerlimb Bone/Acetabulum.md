---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Bone
up: 792
---

# Acetabulum

### General Features
The acetabulum is a deep, cup-shaped, hemispherical cavity situated approximately at the centre of the lateral aspect of the hip bone. 
*   **Direction/Orientation:** It is directed laterally, downwards, and forwards.
*   **Function:** It articulates with the head of the femur to form the ball-and-socket hip joint.

> [!warning] Diagram Alert
> lateral view of the hip bone focusing on the acetabulum showing the lunate surface, acetabular fossa, and acetabular notch

### Bony Contributions
All three components of the hip bone fuse within the acetabulum at the Y-shaped triradiate cartilage, contributing unequally to its formation:
*   **Ilium:** Forms the upper (superior) **two-fifths** of the articular surface.
*   **Ischium:** Forms the posteroinferior **two-fifths** of the articular surface and the floor of the acetabular fossa.
*   **Pubis:** Forms the anteroinferior **one-fifth** of the articular surface.

*Mnemonic to remember the bony contributions:* **I** **I**gnore **P**roportions: **I**lium (2/5), **I**schium (2/5), **P**ubis (1/5).

### Structural Components
The acetabulum is divided into distinct articular and non-articular parts, along with specialized rims and notches.

#### 1. Lunate Surface (Articular Part)
*   **Shape:** It is a horseshoe-shaped articular surface covering the anterior, superior, and posterior margins of the acetabulum. 
*   **Weight Transmission:** It is widest superiorly (known as the *dome*), which is the primary area where the weight of the body is transmitted to the femur.
*   **Lining:** It is completely lined by [[hyaline cartilage]] in the living state.

#### 2. Acetabular Fossa (Non-Articular Part)
*   **Location:** Forms the central floor of the cavity.
*   **Features:** It is a roughened, non-articular depression. 
*   **Contents:** It lodges a mass of fat (the Haversian fat pad) which is covered and lined by a synovial membrane.

#### 3. Acetabular Notch
*   **Location:** The bony margin of the acetabulum is deficient inferiorly, creating a distinct gap known as the acetabular notch.
*   **Transverse Acetabular Ligament:** This ligament bridges the acetabular notch, converting it into a foramen through which blood vessels and nerves enter the joint space.

#### 4. Acetabular Labrum
*   A fibrocartilaginous ring, the acetabular labrum, is firmly attached to the bony margins of the acetabulum. 
*   **Function:** It significantly deepens the acetabular cavity, actively gripping the head of the femur to provide immense stability to the hip joint.

### Ossification and Clinical Anatomy
*   **Ossification:** The three bones forming the acetabulum fuse completely around **17 years of age**.
*   **Fractures:** Because the superior "dome" of the lunate surface is the primary weight-bearing area, fractures passing through this specific region generally have very poor functional outcomes.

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
