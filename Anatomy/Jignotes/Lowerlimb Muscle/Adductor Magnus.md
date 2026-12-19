---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Muscle
up: 887
---

# Adductor Magnus

### Adductor Magnus Muscle

The Adductor Magnus is the largest and most powerful muscle of the medial (adductor) compartment of the thigh. It is a classic example of a **composite or hybrid muscle**, meaning it develops from two different embryological compartments and consequently receives a dual nerve supply. 

> [!warning] Diagram Alert
> posterior and anterior views of the adductor magnus muscle highlighting the adductor hiatus and its dual attachments

#### Morphological Parts
The muscle is broadly divided into two distinct parts based on its functional and developmental anatomy:
1.  **Adductor Part (True Adductor):** Belongs to the medial compartment of the thigh.
2.  **Hamstring Part (Ischial Part):** Belongs to the posterior (hamstring) compartment of the thigh.

#### Origin and Insertion

| Muscle Part | Origin | Insertion |
| :--- | :--- | :--- |
| **Adductor Part** | Lower part of the inferior ramus of the pubis and the ramus of the ischium. | Medial margin of the gluteal tuberosity, linea aspera, and the upper part of the medial supracondylar line. |
| **Hamstring Part** | Inferolateral part of the ischial tuberosity. | Adductor tubercle of the femur. |

*Note: Between the lower part of the medial supracondylar line insertion and the adductor tubercle insertion, there is a large tendinous gap known as the adductor hiatus.*

#### Nerve Supply and Actions

Because it is a hybrid muscle, it receives innervation from two different nerves corresponding to its two functional components.

| Muscle Part | Nerve Supply | Primary Actions |
| :--- | :--- | :--- |
| **Adductor Part** | Posterior division of the [[obturator nerve]] (L2, L3, L4). | Powerful adduction of the thigh at the hip joint; aids in medial rotation. |
| **Hamstring Part**| Tibial part of the [[sciatic nerve]] (L4, L5, S1, S2, S3). | Extension of the hip joint and assists in flexion of the knee. |

#### Anatomical Relations
The expansive size of the Adductor Magnus makes its anatomical relationships clinically and surgically highly significant:

*   **Anterior Relations:** 
    *   Pectineus, adductor brevis, and adductor longus muscles.
    *   Femoral artery and vein (in the adductor canal).
    *   Profunda femoris vessels.
    *   Posterior division of the obturator nerve (which runs anterior to the adductor magnus and posterior to the adductor brevis).
*   **Posterior Relations:** 
    *   The sciatic nerve rests directly on its posterior surface.
    *   Gluteus maximus, biceps femoris, semitendinosus, and semimembranosus muscles.
*   **Superior Relations:** 
    *   The superior border runs parallel to the quadratus femoris muscle. 
    *   The transverse branch of the medial circumflex femoral artery passes between the adductor magnus and quadratus femoris.
*   **Medial Relations:** 
    *   Gracilis, sartorius, and the fascia lata.

#### Key Anatomical and Clinical Features

*   **The Adductor Hiatus (Opening of Hunter's Canal):** 
    This is a large circular gap situated at the lower end of the muscle between its aponeurotic insertion on the medial supracondylar line and its tendinous insertion on the adductor tubercle. It allows the **femoral artery and vein** to pass from the anterior compartment of the thigh into the popliteal fossa, where their names change to the **popliteal artery and vein**.
*   **Perforating Arteries:** 
    The aponeurotic insertion of the muscle along the linea aspera is pierced by four perforating branches of the profunda femoris artery, forming a rich vascular anastomosis at the back of the thigh.
*   **Morphological Vestige:** 
    The **tibial collateral ligament** of the knee joint is morphologically considered the degenerated, detached distal tendon of the hamstring part of the Adductor Magnus muscle.

#### Mnemonic
To remember the dual innervation and dual action of this massive hybrid muscle, remember **"Magnus has an O.S. (Operating System)"**:
*   **O** = **O**bturator nerve (Adducts)
*   **S** = **S**ciatic nerve (Extends)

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
