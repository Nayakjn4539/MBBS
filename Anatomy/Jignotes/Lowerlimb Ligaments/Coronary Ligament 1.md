---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 825
---
# Coronary Ligament 1

### Coronary Ligaments of the Knee
> [!warning] Diagram Alert
> anterior and cross-sectional view of the knee joint showing the coronary ligaments attaching the peripheral margins of the menisci to the tibial plateau

**Definition and Location**
*   The **coronary ligaments** (also functionally referred to as the meniscotibial ligaments) are continuous, specialized deep bands of the fibrous articular capsule of the [[knee joint]].
*   They act as the primary anchoring structures that tether the inferior edges of the fibrocartilaginous menisci to the peripheral articular margins of the tibial plateau. 

**Anatomical Attachments**
The menisci are two crescent-shaped fibrocartilaginous discs that deepen the articular surfaces of the tibial condyles. Their structural stability on the tibia is maintained by the coronary ligaments via the following attachments:
1.  **Superior Attachment:** The ligaments attach firmly to the thick, convex peripheral borders of the medial and lateral menisci.
2.  **Inferior Attachment:** They descend vertically to attach directly to the non-articular periphery of the medial and lateral condyles of the tibia.

**Functional Significance**
*   **Stabilization:** They firmly anchor the menisci to the tibia, preventing excessive displacement or extrusion of the menisci during high-impact weight-bearing activities.
*   **Controlled Mobility:** While anchoring the menisci, the coronary ligaments possess a slight degree of laxity. This laxity allows the menisci to glide anteriorly and posteriorly on the tibial plateau to accommodate the changing shapes of the femoral condyles during knee flexion, extension, and rotation. 
*   **Joint Sealing:** They act as a seal for the inferior portion of the joint space, assisting in the containment of synovial fluid within the joint cavity.

**Differences Between Medial and Lateral Coronary Ligaments**

| Feature | Medial Coronary Ligament | Lateral Coronary Ligament |
| :--- | :--- | :--- |
| **Attachment Site** | Medial meniscus to medial tibial condyle | Lateral meniscus to lateral tibial condyle |
| **Length and Laxity** | Shorter and much tighter | Longer and significantly more lax |
| **Meniscal Mobility** | Severely restricts medial meniscus movement | Allows greater gliding mobility of the lateral meniscus |
| **Collateral Association** | Blends intimately with the deep fibers of the tibial collateral ligament | Remains physically separate from the fibular collateral ligament |

**Clinical Anatomy**
*   **Coronary Ligament Sprain:** These ligaments are highly susceptible to injury during sudden, forceful twisting or rotational movements of the knee while the foot is firmly planted on the ground.
*   **Diagnostic Overlap:** Injuries to the coronary ligaments closely mimic true meniscal tears because both present with localized *joint line tenderness*. However, isolated coronary ligament sprains typically lack the mechanical "clicking," "catching," or "locking" symptoms that are classically associated with meniscal tears.
*   **Healing Potential:** Because the peripheral, thick, convex borders of the menisci and the adjacent coronary ligaments share a rich blood supply (the "red zone"), isolated coronary ligament tears have a much higher healing potential compared to tears occurring in the avascular inner margins of the menisci.

**Mnemonic for Meniscal Attachments**
To remember how the menisci are held down onto the tibia, use the mnemonic:
***C*oronary *C*rowns the *C*artilage**
*   **C**oronary ligaments
*   **C**rown (encircle) the peripheral
*   **C**artilage (menisci) to hold them down to the tibia.

---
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
