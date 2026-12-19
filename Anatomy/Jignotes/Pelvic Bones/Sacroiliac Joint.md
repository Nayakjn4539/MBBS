---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Bones
up: 678
---

# Sacroiliac Joint

The sacroiliac joint is a complex articulation between the axial skeleton and the pelvic girdle, primarily functioning as a stress-relieving and weight-transmitting joint between the spine and the lower limbs. 

#### Type and Articular Surfaces
*   **Joint Classification:** It is a plane synovial joint. Structurally, it consists of both syndesmotic and synovial components.
*   **Bones Involved:** The joint is formed between the auricular surfaces of the [[sacrum]] and the [[ilium]]. 
*   **Articular Features:** In infants, the articular surfaces are relatively flat. As an individual matures into adulthood, the surfaces develop interlocking irregularities, elevations, and depressions that restrict excessive movement and enhance structural stability. 

#### Stability and Ligaments
The stability of the sacroiliac joint is its primary requirement, given its role in transmitting the entire weight of the upper body to the lower limbs. This is achieved through the interlocking articular surfaces and a massive complex of ligaments. 

*   **Interosseous sacroiliac ligament:** This is the strongest ligament in the human body, positioned deeply to bind the sacral and iliac tuberosities together. It is the major bond resisting the separation of the iliac bones.
*   **Dorsal (Posterior) and Ventral (Anterior) Sacroiliac Ligaments:** Provide strong capsular reinforcement anteriorly and posteriorly.
*   **Iliolumbar Ligament:** Connects the transverse process of the fifth lumbar vertebra to the iliac crest, further resisting the separation of the joint.
*   **Accessory Ligaments:** The sacrotuberous and sacrospinous ligaments act as secondary stabilizers by anchoring the sacrum to the ischium, which limits superior segmental movement and excessive upward tilting of the sacrum under body weight.

#### Important Relations
The sacroiliac joint is intimately related to several major muscular, vascular, and neural structures across its different surfaces. 

| Surface | Related Structures |
| :--- | :--- |
| **Posterior** | Erector spinae, gluteus maximus, and sacrotuberous ligaments. A dimple overlying the posterior superior iliac spine marks the middle of the joint posteriorly. |
| **Abdominal (Anterior)** | Covered by the psoas and iliacus muscles. Deep to the psoas, the joint is crossed by the iliolumbar vessels and the obturator nerve. The femoral nerve is separated from the joint by the iliacus. |
| **Pelvic** | Lumbosacral trunk, anterior and posterior divisions of the internal iliac artery, internal iliac vein, superior gluteal vessels, first sacral nerve (S1), and the upper part of the piriformis muscle. |

*Mnemonic to remember the major structures crossing the **Pelvic Surface** of the Sacroiliac Joint:*
***L**azy **I**guanas **S**leep **P**eacefully*
*   **L**umbosacral trunk
*   **I**nternal iliac vessels (vein and divisions of the artery)
*   **S**uperior gluteal vessels and S1 nerve
*   **P**iriformis (upper part)

#### Movements
Due to its robust ligamentous attachments and interlocking articular surfaces, the sacroiliac joint has a highly restricted range of motion. 
*   The sacrum glides slightly downwards during extension of the spine and rises during flexion.
*   A small degree of rotation occurs concurrently with the rotatory movements of the vertebral column. 

> [!warning] Diagram Alert
> A cross-sectional view of the pelvis showing the auricular surfaces of the sacrum and ilium, highlighting the synovial cavity and the thick interosseous sacroiliac ligaments binding the bones posteriorly

#### Age Changes and Anatomical Variants
*   **Age-Related Obliteration:** Fibrous adhesions and gradual obliteration of the joint cavity occur naturally in both sexes. This begins earlier in males, while in females it typically occurs after menopause. By old age, the joint is completely fibrosed and occasionally ossifies entirely. 
*   **Accessory Sacroiliac Articulations:** These are relatively common acquired variants resulting from the stresses of weight-bearing. They develop as saddle-shaped, encapsulated fibrocartilaginous joints behind the main articular surface, between the lateral sacral crest, the posterior superior iliac spine, and the iliac tuberosity. 

#### Clinical Anatomy
*   **Pain Localization:** Sacroiliac joint pain or tenderness is classically assessed clinically by applying pressure directly over the posterior superior iliac spine, which is visible as a distinct skin dimple on the lower back.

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
