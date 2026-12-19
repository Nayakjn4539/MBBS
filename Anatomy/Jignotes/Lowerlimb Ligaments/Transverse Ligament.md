---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 824
---

# Transverse Ligament

### Transverse Ligaments of the Lower Limb

In the lower extremity, the term **"transverse ligament"** refers to several distinct, horizontally oriented fibrous bands that stabilize specific joints. They are found in the hip, knee, ankle, and foot regions. 

#### 1. Transverse Acetabular Ligament (Hip Joint)
The transverse acetabular ligament is a strong, flat, and crucial stabilizing structure of the [[hip joint]].
*   **Location and Attachments:** It bridges the acetabular notch, which is the inferior deficiency in the bony margin of the acetabulum. 
*   **Structural Features:** 
    *   It is continuous peripherally with the acetabular labrum but, unlike the labrum, it does not possess any cartilage cells.
    *   The fibrous capsule of the hip joint attaches directly to it.
*   **Functional Significance:** 
    *   **Vascular Gateway:** By bridging the notch, it converts it into a foramen through which vital articular vessels and nerves pass to enter the joint cavity.
    *   **Ligamentous Anchor:** It serves as the broad baseline attachment for the ligament of the head of the femur (ligamentum teres), blending with it tightly at the edges of the notch.

#### 2. Transverse Ligament of the Knee
This is an intracapsular, horizontally oriented ligament situated in the anterior aspect of the [[knee joint]].
*   **Location and Attachments:** It connects the anterior convex margin of the lateral meniscus to the anterior horn of the medial meniscus.
*   **Structural Features:** Its thickness is highly variable among individuals, and it is entirely absent in a significant portion of the population.
*   **Functional Significance:** Its exact role is conjectural, but research shows it becomes slightly taut during knee extension. It is believed to decrease the tension generated in the longitudinal, circumferential fibers of the menisci when the knee is subjected to heavy compressive loads.

#### 3. Inferior Transverse Tibiofibular Ligament
This ligament is a critical component of the inferior tibiofibular joint (syndesmosis) near the ankle.
*   **Location and Attachments:** It is situated deeply at the distal radioulnar equivalent of the leg, connecting the lateral malleolus of the fibula to the posterior aspect of the distal tibia.
*   **Functional Significance:** It passes backwards and strongly resists the forward displacement of the tibia and fibula, keeping the bones tightly bound together to maintain the integrity of the ankle mortise. 

#### 4. Deep Transverse Metatarsal Ligaments
These are a series of four short, wide, and flat ligamentous bands located in the sole of the foot.
*   **Location and Attachments:** They unite the plantar ligaments of the adjoining metatarsophalangeal joints. 
*   **Topographical Relations:** 
    *   *Dorsally:* Related to the interossei muscles.
    *   *Ventrally (Plantar aspect):* Related to the lumbrical muscles, as well as the digital vessels and nerves.
    *   They connect with the vertical fibers of the plantar aponeurosis.
*   **Functional Significance:** They act as essential intersegmental "tie beams" that prevent the metatarsal heads from excessive splaying, thereby playing a major role in maintaining the anterior transverse arch of the foot.

> [!warning] Diagram Alert
> anatomical locations of the transverse ligaments in the hip, knee, tibiofibular joint, and plantar foot

***

### Mnemonic for Transverse Ligaments of the Lower Limb
To remember the major joints that possess a **Transverse Ligament** from proximal to distal:
**H**uge **K**nees **A**lways **F**lex
*   **H**ip (Transverse Acetabular Ligament)
*   **K**nee (Transverse Ligament of the Knee)
*   **A**nkle (Inferior Transverse Tibiofibular Ligament)
*   **F**oot (Deep Transverse Metatarsal Ligaments)

***

| Transverse Ligament | Associated Joint | Primary Function |
| :--- | :--- | :--- |
| **Acetabular** | Hip | Forms a foramen for neurovascular entry; anchors ligament of the femoral head |
| **Of the Knee** | Knee | Links anterior menisci; reduces circumferential tension under load |
| **Inferior Tibiofibular** | Inferior Tibiofibular / Ankle | Prevents forward displacement of the tibia and fibula |
| **Deep Metatarsal** | Metatarsophalangeal | Prevents metatarsal splaying; maintains the anterior transverse arch |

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
