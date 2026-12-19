---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 815
---

# Tibial Collateral Ligament

The **tibial collateral ligament** (commonly known as the medial collateral ligament or MCL) is a long, strong, and broad fibrous band situated on the medial aspect of the knee joint. It acts as a primary stabilizer of the knee, protecting the joint against valgus (abduction) stresses. 

#### Morphology
Morphologically, the tibial collateral ligament represents the degenerated tendon of the adductor magnus muscle. 

#### Attachments and Parts
The ligament originates from a single bony point superiorly but divides into two distinct parts inferiorly as it courses downwards.

**Superior Attachment:** 
It is attached to the medial epicondyle of the femur, located just below the adductor tubercle.

**Inferior Attachments (Divisions):**
The ligament splits into an anterior (superficial) part and a posterior (deep) part.

| Feature | Anterior (Superficial) Part | Posterior (Deep) Part |
| :--- | :--- | :--- |
| **Size & Shape** | Approximately 10 cm long and 1.25 cm broad. | Short and thick. |
| **Tibial Attachment** | Attached to the medial border and posterior part of the medial surface of the tibial shaft. | Attached to the medial condyle of the tibia, above the groove for the semimembranosus. |
| **Relation to Capsule** | Separated from the fibrous joint capsule by one or two bursae. | Blends intimately with the joint capsule. |
| **Relation to Meniscus**| Free from the meniscus. | Blends firmly with the peripheral margin of the [[medial meniscus]]. |

#### Anatomical Relations
Understanding the structures immediately deep and superficial to the tibial collateral ligament is highly relevant for surgical approaches to the medial knee.

*   **Deep Relations (Structures covered by the ligament):**
    1. Inferior medial genicular vessels and nerve.
    2. Anterior part of the tendon of the semimembranosus muscle. 
    3. The joint capsule (separated from the superficial part by bursae).
*   **Superficial Relations (Structures crossing over the ligament):**
    1. The tendons of the [[sartorius]], gracilis, and semitendinosus muscles cross the lower portion of the ligament.
    2. The **anserine bursa** intervenes between these overlying tendons and the tibial collateral ligament to reduce friction.

*Mnemonic to remember the tendons crossing superficially (Pes Anserinus):*
**S**ome **G**irls **S**mile
*   **S**artorius
*   **G**racilis
*   **S**emitendinosus

> [!warning] Diagram Alert
> medial view of the right knee joint showing the superior and inferior attachments of the tibial collateral ligament along with the overlying pes anserinus tendons

#### Clinical Anatomy
*   **Ligament Sprains and Tears:** The ligament is most frequently injured when a violent lateral blow is applied to the knee while the foot is firmly planted, creating an extreme valgus stress. 
*   **Unhappy Triad (of O'Donoghue):** Because the deep part of the tibial collateral ligament is firmly adhered to the medial meniscus, a severe valgus injury that tears the ligament frequently tears the medial meniscus as well. This is often accompanied by an anterior cruciate ligament (ACL) tear.
*   **Testing:** Clinical integrity of the ligament is tested by applying a valgus stress to the knee joint. Excessive medial joint line opening indicates a ruptured ligament.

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
