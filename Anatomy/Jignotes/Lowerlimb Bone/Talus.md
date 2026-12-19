---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Bone
up: 800
---

# Talus

### Talus: Gross Anatomy and Clinical Significance

The talus (ankle bone) is the second largest tarsal bone. It acts as the critical osseous link connecting the leg to the foot, playing a central role in transmitting the weight of the entire body from the tibia to the foot. Uniquely, the talus serves as a bony mechanism for movement and weight distribution but acts entirely as a "passive" bone.

> [!warning] Diagram Alert
> Superior and inferior views of the right talus showing articular facets and sulcus tali

#### Side Determination and Anatomical Position
To determine the side of a given talus, orient the bone using the following anatomical features:
1. **Anteriorly:** The rounded, convex **head** is directed forwards.
2. **Superiorly:** The convex, pulley-like **trochlear surface** of the body is directed upwards.
3. **Inferiorly:** The deeply concave articular surface faces downwards.
4. **Laterally:** The body bears a large **triangular facet**.
5. **Medially:** The body bears a narrow, **comma-shaped facet**.

**Anatomical Position:** Hold the bone horizontally with the head positioned anteriorly and slightly inferomedially, and the body positioned posteriorly.

---

#### Parts of the Talus
The talus is anatomically divided into three distinct parts: the head, the neck, and the body.

##### 1. Head
The head is directed forwards, slightly downwards, and medially. It presents several important articular surfaces:
*   **Anterior surface:** Oval and highly convex. It articulates with the proximal surface of the Navicular bone.
*   **Inferior surface:** Marked by three distinct articular areas separated by smooth ridges:
    *   *Posterior facet:* The largest, oval, and gently convex; articulates with the middle facet on the sustentaculum tali of the calcaneus.
    *   *Anterolateral facet:* Articulates with the anterior facet of the calcaneus.
    *   *Medial facet:* Rests on and articulates with the plantar calcaneonavicular ligament (spring ligament).

##### 2. Neck
The neck is the constricted segment connecting the head to the body. It is set obliquely so its medial surface is shorter than its lateral surface.
*   **Superior (Dorsal) surface:** Rough, providing attachment for the dorsal talonavicular ligament and the capsule of the ankle joint.
*   **Inferior (Plantar) surface:** Features a deep groove called the ***sulcus tali***. When articulated with the calcaneus, the sulcus tali roofs the sulcus calcanei to form a tunnel called the **sinus tarsi**.

##### 3. Body
The body is roughly cuboidal and features five distinct surfaces:
*   **Superior surface:** Covered entirely by the **trochlear surface**, which articulates with the distal end of the tibia to form the ankle joint. It is convex anteroposteriorly and gently concave from side to side. *Crucially, it is wider anteriorly than posteriorly.*
*   **Inferior surface:** Features a large, oval, and concave posterior calcaneal facet that articulates with the posterior facet of the [[Calcaneus]] (forming the subtalar joint).
*   **Medial surface:** Presents a comma-shaped articular facet superiorly for the medial malleolus of the tibia. 
*   **Lateral surface:** Presents a large, vertically concave, triangular facet for articulation with the lateral malleolus of the fibula.
*   **Posterior surface:** Very narrow and features a backward-projecting **posterior process**. This process is marked by an oblique groove for the tendon of the Flexor hallucis longus. The groove is flanked by a prominent *lateral tubercle* and a smaller *medial tubercle*.

---

#### Articulations of the Talus

| Surface of Talus | Articulating Bone/Structure | Joint Formed |
| :--- | :--- | :--- |
| Superior (Trochlea) | Distal end of Tibia | Ankle (Talocrural) joint |
| Medial | Medial Malleolus (Tibia) | Ankle (Talocrural) joint |
| Lateral | Lateral Malleolus (Fibula) | Ankle (Talocrural) joint |
| Inferior | Calcaneus | Subtalar (Talocalcanean) joint |
| Anterior (Head) | Navicular bone & Calcaneus | Talocalcaneonavicular joint |

---

#### Muscle and Ligament Attachments

**Muscles:**
*   The talus is unique among the bones of the foot as it is **completely devoid of any muscular attachments**.

**Ligaments:**
*   **Neck:** 
    *   *Inferiorly (in the sulcus tali):* Interosseous talocalcanean ligament and cervical ligament.
    *   *Superiorly:* Dorsal talonavicular ligament.
    *   *Laterally:* Anterior talofibular ligament.
*   **Body:**
    *   *Medial surface:* Deltoid ligament (specifically the anterior and posterior tibiotalar bands) attaches to the rough area below the comma-shaped facet.
    *   *Posterior process:* Posterior talofibular ligament attaches to the lateral tubercle.

> **Mnemonic for the Talus's lack of muscles:**
> **T**he **A**bsolutely **L**onely **U**nattached **S**keleton.
> *(Remember: The **TALUS** has zero muscles pulling on it; it acts entirely as a passive relay station for ligaments and weight-bearing!)*

---

#### Blood Supply and Ossification
*   **Blood Supply:** The talus receives its blood supply from branches of the dorsalis pedis, posterior tibial, and fibular arteries. The most critical vascular network enters the bone in a **retrograde fashion** through the foramina located in the neck and the sinus tarsi. 
*   **Ossification:** The talus ossifies from a **single primary center** that appears during the 6th month of intrauterine life. 

---

#### Clinical Anatomy

*   **Fracture of the Talar Neck:** This is the most common talar fracture, usually resulting from severe, forced dorsiflexion of the ankle (often seen in high-impact trauma, such as pressing hard on a brake pedal during a car collision). 
*   **[[Avascular necrosis]] (AVN):** Because the major blood vessels enter the talus through its neck and supply the body in a retrograde direction, a displaced fracture of the neck frequently tears these vessels. This deprives the body of its blood supply, leading to avascular necrosis of the talar body.
*   **Os Trigonum:** Occasionally, the lateral tubercle of the posterior process develops from an independent ossification center that fails to fuse with the rest of the bone. This separate bony ossicle is known as the *os trigonum* and can sometimes be mistaken for a fracture on a radiograph.
*   **Ankle Joint Stability:** The superior trochlear surface is wider anteriorly than posteriorly. During active dorsiflexion, the wider anterior part is wedged tightly between the medial and lateral malleoli (the tibiofibular mortise). This makes dorsiflexion the **close-packed** and most stable position of the ankle joint, whereas plantar flexion is the least stable position.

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
