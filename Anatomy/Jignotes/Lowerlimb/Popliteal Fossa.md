---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 777
---

# Popliteal Fossa

### Location and Definition
The popliteal fossa is a shallow, diamond-shaped depression located at the back of the knee joint, the lower part of the femur, and the upper part of the tibia. It corresponds anatomically to the cubital fossa of the forearm. The fossa is best palpated and examined when the knee joint is semi-flexed.

### Boundaries
The boundaries of the popliteal fossa are formed by the muscles of the posterior compartment of the thigh and the leg. 

> [!warning] Diagram Alert
> boundaries and contents of the right popliteal fossa

| Boundary | Muscle(s) Forming the Boundary |
| :--- | :--- |
| **Superolateral** | Biceps femoris. |
| **Superomedial** | Semitendinosus and semimembranosus (supplemented by gracilis, sartorius, and adductor magnus). |
| **Inferolateral** | Lateral head of gastrocnemius (supplemented by plantaris). |
| **Inferomedial** | Medial head of gastrocnemius. |

### Roof and Floor
#### Roof
The roof is formed by the deep fascia, also known as the **popliteal fascia**. The superficial fascia overlying the roof contains several important structures:
*   The small saphenous vein.
*   Three cutaneous nerves: the terminal part of the posterior cutaneous nerve of the thigh, the posterior division of the medial cutaneous nerve of the thigh, and the peroneal (sural) communicating nerve.

#### Floor
From above downwards, the floor of the popliteal fossa is formed by:
1.  The popliteal surface of the femur.
2.  The capsule of the knee joint and the oblique popliteal ligament.
3.  The strong popliteal fascia covering the posterior surface of the popliteus muscle.

> [!warning] Diagram Alert
> floor of the popliteal fossa showing the posterior femur and knee joint capsule

### Contents of the Popliteal Fossa
The fossa contains major neurovascular structures and lymphatics embedded in a significant amount of fat. 
*   [[popliteal artery]] and its branches.
*   Popliteal vein and its tributaries.
*   [[tibial nerve]] and its branches.
*   [[common peroneal nerve]] and its branches.
*   Posterior cutaneous nerve of thigh.
*   Genicular branch of the obturator nerve.
*   Popliteal lymph nodes (usually 6 or 7 nodes embedded in the fat).

#### Arrangement of Major Structures
The neurovascular structures cross the fossa vertically and present a specific anatomical arrangement from superficial to deep: the tibial nerve is the most superficial, the popliteal vein lies deep to the nerve, and the popliteal artery is the deepest structure resting directly against the floor. 

Their relative medial-to-lateral relationship changes as they descend through the fossa:

| Part of Fossa | Arrangement of Structures |
| :--- | :--- |
| **Upper Part** | From medial to lateral: Artery, Vein, Nerve. |
| **Middle Part** | From behind forwards (superficial to deep): Nerve, Vein, Artery. |
| **Lower Part** | From medial to lateral: Nerve, Vein, Artery. |

> **Mnemonic:** 
> To remember the arrangement of the main structures in the Popliteal Fossa:
> *Upper part (medial to lateral):* **A V N** (Artery, Vein, Nerve)
> *Middle part (superficial to deep):* **N V A** (Nerve, Vein, Artery)
> *Lower part (medial to lateral):* **N V A** (Nerve, Vein, Artery).

#### Detailed Neurovascular Anatomy
*   **Popliteal Artery:** The deepest structure in the fossa, it is the continuation of the femoral artery starting at the adductor hiatus. It terminates at the lower border of the popliteus muscle by dividing into the anterior and posterior tibial arteries. It gives off five genicular branches (superior lateral/medial, middle, inferior lateral/medial) that participate in the extensive anastomoses around the knee joint.
*   **Popliteal Vein:** Lies superficial to the artery and is formed at the lower border of the popliteus by the union of the anterior and posterior tibial veins. It receives the small saphenous vein within the fossa.
*   **Tibial Nerve:** Courses vertically through the center of the fossa. It gives off three delicate articular branches in the upper part, a cutaneous branch (sural nerve) in the middle part, and muscular branches in the lower part of the fossa.
*   **Common Peroneal Nerve:** Runs along the superolateral boundary (medial border of the biceps femoris) and leaves the fossa by winding around the posterolateral aspect of the neck of the fibula.

### Clinical Anatomy
*   **Pulse Palpation:** Because the popliteal artery is the deepest structure in the fossa, its pulse is notably difficult to feel. It can only be palpated by applying deep pressure just medial to the midline with the knee slightly flexed.
*   **Blood Pressure Measurement:** The popliteal artery is auscultated for measuring blood pressure in the lower limb. 
*   **Popliteal Lymphadenopathy:** The popliteal lymph nodes enlarge in response to infections located on the lateral side of the foot or sole, tracing the lymphatic drainage pathway alongside the small saphenous vein.
*   **Arterial Thrombosis:** The popliteal artery is tethered to the knee joint capsule by a fibrous band just above the femoral condyles; continuous stretching or traction at this site can cause primary thrombosis in young adults.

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
