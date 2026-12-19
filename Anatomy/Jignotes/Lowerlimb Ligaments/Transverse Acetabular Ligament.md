---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 814
---

# Transverse Acetabular Ligament

The **transverse acetabular ligament** is a crucial fibrous band located within the anatomy of the [[Hip joint]]. It serves as an inferior continuation of the acetabular labrum but possesses distinct morphological characteristics that set it apart.

#### Anatomical Features
*   **Location:** It bridges the inferior deficiency of the [[Acetabulum]], a gap known as the Acetabular notch. 
*   **Composition:** It is composed of strong, flat connective tissue fibers. Unlike the rest of the peripheral acetabular labrum, the transverse acetabular ligament *does not possess any cartilage cells*.
*   **Continuity:** Peripherally, it is completely continuous with the acetabular labrum, completing the fibrocartilaginous rim that deepens the hip socket.

> [!warning] Diagram Alert
> inferior view of the acetabulum showing the transverse acetabular ligament bridging the acetabular notch

#### Attachments and Relations
The transverse acetabular ligament is intimately related to several surrounding structures:
1.  **Foramen Formation:** By bridging the acetabular notch, the ligament converts the bony notch into a closed **foramen**. 
2.  **Neurovascular Passage:** This newly formed foramen allows the critical **acetabular vessels and nerves** to safely pass into the joint cavity to supply the internal structures (such as the fat pad in the acetabular fossa and the femoral head).
3.  **Ligamentum Teres:** The base of the Ligament of the head of the femur (also known as ligamentum teres) attaches to both edges of the acetabular notch. Between these two bony attachments, the fibers of the ligamentum teres directly blend with the transverse acetabular ligament.
4.  **Fibrous Capsule:** The tough fibrous capsule of the hip joint attaches anteriorly and inferiorly to the acetabular labrum, including its transverse acetabular ligament component.

#### Functional Significance
*   **Joint Deepening & Stability:** By completing the acetabular ring, it helps deepen the hip socket, contributing to the overall stability of the femoral head within the acetabulum without restricting mobility.
*   **Protection:** It acts as a protective tension band over the neurovascular structures entering the hip joint space, preventing them from being compressed by the femoral head during weight-bearing movements.

#### Summary Table: Key Anatomical Traits

| Feature | Description |
| :--- | :--- |
| **Origin / Nature** | Continuation of the acetabular labrum bridging the acetabular notch |
| **Histology** | Strong, flat fibrous connective tissue; lacks cartilage cells |
| **Structures Transmitted** | Acetabular vessels and nerves (via the foramen it creates) |
| **Associated Ligaments** | Blends with the base of the ligament of the head of the femur |
| **Capsular Relation** | Provides attachment for the fibrous capsule of the hip joint |

#### Mnemonic
To remember the core function of the Transverse acetabular ligament, remember **TRANS**:
**T**ransmits 
**R**elevant 
**A**cetabular 
**N**erves & 
**S**upply (vessels) through the notch!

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
