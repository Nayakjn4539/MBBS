---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 769
---

# Femoral Triangle

The femoral triangle is a prominent, wedge-shaped (triangular) depression located on the front of the upper one-third of the thigh, immediately below the inguinal ligament. It serves as a major transitional zone and conduit for neurovascular structures passing between the abdomen and the lower limb.

#### Boundaries
The triangle is defined by distinct muscular and ligamentous borders:
*   **Base (Superior):** Formed by the inguinal ligament.
*   **Lateral Boundary:** Formed by the medial border of the sartorius muscle.
*   **Medial Boundary:** Formed by the medial border of the adductor longus muscle.
*   **Apex (Inferior):** Directed downwards, formed by the point where the medial and lateral boundaries cross (sartorius overlapping the adductor longus). 

> [!warning] Diagram Alert
> boundaries and contents of the femoral triangle

#### Roof 
The roof of the femoral triangle overlies the depression and is formed from superficial to deep by:
1.  **Skin**
2.  **Superficial Fascia:** Contains the superficial inguinal lymph nodes, the great saphenous vein, superficial branches of the [[Femoral artery]], cutaneous nerves, and subcutaneous fat.
3.  **Deep Fascia (Fascia Lata):** Features a specialized defect known as the saphenous opening (covered by the cribriform fascia), which allows the great saphenous vein and lymphatics to pass through.

#### Floor
The floor is gutter-shaped and slopes posteriorly. It is formed by four muscles, arranged from lateral to medial:
1.  **Iliacus** 
2.  **Psoas major** (the tendon of which descends from the posterior abdominal wall)
3.  **Pectineus**
4.  **Adductor longus** 

> [!warning] Diagram Alert
> cross section showing the floor and roof of the femoral triangle

#### Contents
The femoral triangle contains major neurovascular structures supplying the lower limb. From lateral to medial, the key contents include:

*   **[[Femoral nerve]]:** Arises from the lumbar plexus (L2-L4). It lies outside and lateral to the femoral sheath, running in the groove between the iliacus and psoas major muscles before dividing into multiple branches.
*   **Femoral artery and its branches:** Enters the thigh behind the inguinal ligament at the midinguinal point. It gives off its largest branch, the profunda femoris artery, within the triangle.
*   **[[Femoral vein]] and its tributaries:** Receives the great saphenous vein (which pierces the cribriform fascia) and profunda femoris vein. 
*   **[[Femoral sheath]]:** A funnel-shaped fascial sleeve formed by the downward extension of abdominal fasciae (fascia transversalis anteriorly and fascia iliaca posteriorly). It encloses the upper 3-4 cm of the femoral vessels and is subdivided into three compartments:
    *   *Lateral compartment:* Contains the femoral artery.
    *   *Intermediate compartment:* Contains the femoral vein.
    *   *Medial compartment (Femoral canal):* Contains a little areolar tissue and the deep inguinal lymph node of Cloquet/Rosenmüller.
*   **Deep Inguinal Lymph Nodes:** Situated medial to the upper part of the femoral vein, within the femoral canal.
*   **Lateral Cutaneous Nerve of Thigh:** Crosses the lateral angle of the triangle.

#### Mnemonic for Contents
To remember the contents of the femoral triangle from **Lateral to Medial**, use the mnemonic **NAVEL**:
*   **N**erve (Femoral nerve)
*   **A**rtery (Femoral artery)
*   **V**ein (Femoral vein)
*   **E**mpty space (Femoral canal)
*   **L**ymphatics (Deep inguinal lymph nodes)

#### Clinical Anatomy

| Clinical Condition | Anatomical Basis & Presentation |
| :--- | :--- |
| **Femoral Pulse Palpation** | The pulse of the femoral artery can be easily felt immediately below the inguinal ligament, midway between the anterior superior iliac spine and the pubic symphysis (the midinguinal point). |
| **Femoral Hernia** | The femoral canal (medial compartment of the femoral sheath) is a potential area of weakness in the abdominal wall. Abdominal contents can protrude through it, forming a femoral hernia. It presents as a swelling inferolateral to the pubic tubercle. It is much more common in females due to a wider pelvis, wider femoral canal, and relatively smaller femoral vessels. |
| **Psoas Abscess** | Pus originating from tuberculosis of the lumbar vertebrae can track down the psoas fascial sheath. It presents as a soft swelling in the femoral triangle (beneath the inguinal ligament). |
| **Venous Access (Catheterization)** | The femoral vein is often used for central venous access or cardiac catheterization. The needle is inserted medial to the palpable femoral artery pulse. |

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
