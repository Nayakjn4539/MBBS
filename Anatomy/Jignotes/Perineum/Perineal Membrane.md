---
status: pending
tags: []
subject: Anatomy
topic: Perineum
up: 744
---

# Perineal Membrane

The perineal membrane is a strong, almost triangular fibrous fascial sheet located within the urogenital triangle of the perineum. It serves as a primary anatomical landmark and foundational support structure, forming the floor of the deep perineal space and the roof of the superficial perineal space. 

#### Morphological Features and Attachments
The perineal membrane is horizontally oriented and stretches across the pubic arch. Its attachments are anatomically crucial for sealing off compartments:
*   **Lateral Attachment:** Firmly attached to the periosteum of the ischiopubic rami on each side.
*   **Anterior Attachment (Apex):** Attached to the arcuate ligament of the pubis. At this specific point, the membrane thickens considerably and is referred to as the ***transverse perineal ligament***. A small gap exists between the transverse perineal ligament and the arcuate pubic ligament, which allows the passage of the deep dorsal vein of the penis/clitoris into the pelvis.
*   **Posterior Attachment (Base):** The posterior border is free but firmly fused centrally to the fibromuscular [[perineal body]]. Laterally, it is continuous with the fascia covering the deep transversus perinei muscle and blends tightly with the membranous layer of the superficial fascia (Colles' fascia).

#### Compartmentalization of the Urogenital Triangle
The perineal membrane acts as a horizontal septum, dividing the urogenital region into two distinct fascial spaces:
1.  **Deep Perineal Space/Pouch:** Located *above* (deep to) the perineal membrane.
2.  **Superficial Perineal Space/Pouch:** Located *below* (superficial to) the perineal membrane. 

> [!warning] Diagram Alert
> coronal section of the male and female pelvis showing the perineal membrane separating the deep and superficial perineal pouches with structures piercing it

#### Structures Piercing the Perineal Membrane
The perineal membrane provides a passageway for neurovascular and ductal structures travelling from the deep perineum (or pelvis) to the superficial perineum and external genitalia. 

*Note: The perineal membrane is structurally weaker and more ill-defined in females because it is widely split by the passage of the vagina.*

| Category | In Males | In Females |
| :--- | :--- | :--- |
| **Visceral Tubes** | [[urethra]] (membranous part becoming the spongy part) | Urethra and Vagina |
| **Glandular Ducts** | Ducts of the bulbourethral (Cowper's) glands | *None* (Greater vestibular/Bartholin's glands are already located in the superficial pouch) |
| **Arteries** | 1. Artery to the bulb of the penis <br> 2. Deep artery of the penis <br> 3. Dorsal artery of the penis | 1. Artery to the bulb of the vestibule <br> 2. Deep artery of the clitoris <br> 3. Dorsal artery of the clitoris |
| **Nerves** | Dorsal nerve of the penis | Dorsal nerve of the clitoris |

**Mnemonic for structures piercing the perineal membrane in MALES:**
**U**ncle **B**ob **A**lways **D**rinks **D**ark **N**ectar
*   **U**rethra
*   **B**ulbourethral ducts
*   **A**rtery to the bulb
*   **D**eep artery of penis
*   **D**orsal artery of penis
*   **N**erve (Dorsal nerve of penis)

#### Clinical Anatomy: Extravasation of Urine
The posterior fusion of the perineal membrane plays a vital role in directing fluid in the event of trauma:
*   **Rupture of the Spongy Urethra:** If the urethra ruptures *below* the perineal membrane, urine leaks into the [[superficial perineal pouch]].
*   **Path of Spread:** Because Colles' fascia is firmly fused to the posterior border of the perineal membrane and the ischiopubic rami, the extravasated urine **cannot** spread backward into the ischioanal fossae or laterally into the thighs.
*   Instead, the urine is forced to track anteriorly and superiorly, filling the scrotum, the penis, and continuing upward into the lower anterior abdominal wall (deep to Scarpa's fascia).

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
