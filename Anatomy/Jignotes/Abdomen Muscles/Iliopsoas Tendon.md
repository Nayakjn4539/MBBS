---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Muscles
up: 561
---

# Iliopsoas Tendon

### Overview & Formation
The **iliopsoas** is a composite muscle of the posterior abdominal wall and anterior thigh. Because the **psoas major** and the **iliacus** share a common insertion and perform identical primary actions, they are collectively referred to as the iliopsoas. The psoas major descends from the lumbar spine and ends in a robust tendon, which receives the fleshy muscle fibers of the iliacus on its lateral aspect. 

> [!warning] Diagram Alert
> anatomy of the iliopsoas muscle showing the origins of psoas major and iliacus and their common insertion as the iliopsoas tendon on the lesser trochanter

### Anatomical Attachments & Nerve Supply

| Muscle Component | Origin | Insertion | Nerve Supply |
| :--- | :--- | :--- | :--- |
| **Psoas Major** | - Anterior surfaces and lower borders of transverse processes of all lumbar vertebrae (L1-L5)<br>- Bodies and intervertebral discs of T12 to L5 vertebrae<br>- Tendinous arches extending across the constricted parts of the lumbar vertebral bodies | Both muscles converge to form the **iliopsoas tendon**, which inserts into the tip and medial part of the anterior surface of the lesser trochanter of the femur. | Ventral rami of spinal nerves L1, L2, and L3. |
| **Iliacus** | - Upper two-thirds of the iliac fossa<br>- Inner lip of the iliac crest<br>- Ventral sacroiliac and iliolumbar ligaments<br>- Upper surface of the lateral part of the sacrum | See above (inserts onto the lateral side of the psoas major tendon). | Branches from the [[femoral nerve]] (L2, L3). |

### Topographical Relations
*   **Inguinal passage:** The iliopsoas tendon passes from the abdomen into the thigh by coursing posterior to the [[inguinal ligament]] and anterior to the [[hip joint]]. 
*   **Femoral Triangle Floor:** Together, the psoas major and iliacus form the lateral part of the floor of the femoral triangle.
*   **Neurovascular Relations:** The femoral nerve lies in the groove between the psoas major and the iliacus. The femoral vessels (artery and vein) lie anterior to the psoas major tendon as it enters the thigh.
*   **Bursa:** A significant bursa (the psoas bursa or iliopectineal bursa) separates the deep surface of the iliopsoas tendon from the capsule of the hip joint. This bursa frequently communicates with the joint cavity through a circular opening in the capsule.

### Actions
*   **Primary Hip Flexor:** The iliopsoas is the chief and most powerful flexor of the hip joint.
*   **Trunk Flexion:** When the lower limbs are fixed, bilateral contraction flexes the trunk upon the thighs (e.g., doing sit-ups).
*   **Posture and Stability:** It acts as an active posture controller, helping to maintain the normal lumbar lordosis and balancing the trunk while sitting.
*   **Rotation:** It acts as a weak medial rotator of the hip in some contexts, but following a fracture of the neck of the femur, its unopposed pull causes characteristic lateral rotation of the lower limb.

> **Mnemonic for Iliopsoas Action:**
> **"I P"** stands for **I**liacus & **P**soas = **I**nitiates **P**owerful flexion (of the hip).

### Clinical Anatomy
*   **Psoas Abscess:** Tuberculosis of the lumbar spine (Pott's disease) can cause pus to collect within the psoas fascial sheath. The pus tracks downwards along the psoas muscle, passing deep to the inguinal ligament, and presents as a soft, fluctuant swelling in the upper medial part of the thigh (femoral triangle). 
*   **Snapping Hip Syndrome:** The iliopsoas tendon can abnormally "snap" over the iliopectineal eminence or the lesser trochanter during hip flexion/extension, which can be painful and is sometimes treated with corticosteroid injections into the iliopsoas bursa.
*   **Fracture of the Femoral Neck:** The typical clinical presentation of a fractured femoral neck includes a shortened and laterally rotated lower limb. The lateral rotation is primarily produced by the strong, unopposed proximal pull of the iliopsoas muscle on the lesser trochanter.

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
