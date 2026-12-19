---
status: pending
tags: []
subject: Anatomy
topic: Upper Limb Bones
up: 300
---

# First Carpometacarpal Joint

### Classification and Articular Surfaces

The first carpometacarpal joint is a highly specialized articulation in the human hand that allows for the unique, versatile prehensile functions of the thumb, such as grasping and pinching.

*   **Type of Joint:** It is a unique **saddle joint** (sellar joint), which is a variety of a synovial joint.
*   **Articular Cavity:** Unlike other carpometacarpal joints that share a common joint cavity, the first carpometacarpal joint possesses its own distinct and separate joint cavity.
*   **Articulating Bones:** 
    *   The distal articular surface of the **[[trapezium]]**.
    *   The proximal articular surface (base) of the **first metacarpal bone**.
*   **Surface Anatomy:** The articulating surfaces are concavoconvex (saddle-shaped), which directly permits a wide range of multiaxial movements.

> [!warning] Diagram Alert
> sagittal and coronal cross-sections of the first carpometacarpal joint showing the saddle-shaped articular surfaces of the trapezium and first metacarpal bone

### Ligaments and Capsule

The stability of the first carpometacarpal joint relies on the joint capsule and reinforcing ligaments, although it is characteristically loose to permit extensive mobility.

*   **[[Capsular ligament]] (Joint Capsule):** It completely surrounds the joint. It is thick but remarkably loose to allow free movement. It is thickest dorsally and laterally.
*   **Lateral ligament:** A broad, strong fibrous band that reinforces the capsule on its lateral aspect.
*   **Anterior (Palmar) and Posterior (Dorsal) Ligaments:** These further reinforce the capsule, resisting excessive extension and flexion.

### Movements and Muscles

Because the first metacarpal bone is rotated medially through 90 degrees relative to the other metacarpals, the movements of the thumb take place at right angles to the movements of the other digits. 

| Movement | Description | Principal Muscles |
| :--- | :--- | :--- |
| **Flexion** | Movement of the thumb across the palm (in the coronal plane) | [[Flexor pollicis longus]], [[Flexor pollicis brevis]] |
| **Extension** | Movement of the thumb away from the palm | [[Extensor pollicis longus]], [[Extensor pollicis brevis]] |
| **Abduction** | Movement of the thumb away from the index finger (in the sagittal plane) | [[Abductor pollicis longus]], [[Abductor pollicis brevis]] |
| **Adduction** | Movement of the thumb towards the index finger | [[Adductor pollicis]] |
| **Opposition** | A complex combination of abduction, flexion, and medial rotation bringing the thumb pad to face other digits | **[[Opponens pollicis]]** |
| **Circumduction** | Sequential combination of flexion, abduction, extension, and adduction | All of the above |

*Mnemonic to remember the Thenar muscles acting heavily on this joint: **OAF*** 
*   **O**pponens pollicis
*   **A**bductor pollicis brevis
*   **F**lexor pollicis brevis

### Clinical Anatomy

**1. [[Osteoarthritis]] of the First Carpometacarpal Joint:**
Due to the high mechanical demands and constant use during grasping and pinching, this joint is highly susceptible to degenerative wear and tear. It frequently undergoes osteoarthritis (degenerative changes) with advancing age, presenting as a severely painful condition at the base of the thumb. 

**2. Bennett's Fracture:**
This is an intra-articular fracture-dislocation of the base of the first metacarpal bone. 
*   **Mechanism:** Caused by a longitudinal force along the axis of the thumb when it is in a partially flexed position.
*   **Clinical Presentation:** The unbroken palmar fragment remains articulated with the trapezium, but the main shaft of the metacarpal is pulled upward and backward by the abductor pollicis longus. The patient cannot oppose the thumb, and clenching a fist becomes impossible.

**3. [[De Quervain's Tenosynovitis]]:**
While not directly a disease of the joint itself, inflammation of the synovial lining of the tendons crossing the joint laterally (Extensor pollicis brevis and Abductor pollicis longus) leads to severe pain near the base of the thumb and first CMC joint, especially aggravated by thumb movements.

> [!warning] Diagram Alert
> radiograph of the hand showing bennetts fracture with proximal displacement of the first metacarpal shaft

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
