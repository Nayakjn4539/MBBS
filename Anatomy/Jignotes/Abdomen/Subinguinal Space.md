---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 576
---

# Subinguinal Space

### Subinguinal Space (Structures Beneath the Inguinal Ligament)

The subinguinal space acts as the primary anatomical doorway connecting the abdominopelvic cavity to the anterior compartment of the lower limb (femoral triangle). It transmits essential neurovascular structures and muscles deep to the [[inguinal ligament]].

#### Boundaries
*   **Anterior (Roof):** Inguinal ligament (a thickened band of the external oblique aponeurosis extending from the anterior superior iliac spine to the pubic tubercle).
*   **Posterior (Floor):** Pectineal ligament, pectineus muscle, psoas major muscle, and iliacus muscle. 
*   **Medial:** Lacunar ligament.
*   **Lateral:** Anterior superior iliac spine (ASIS) and the iliac bone.

> [!warning] Diagram Alert
> Anterior view of the inguinal region demonstrating the muscles and neurovascular structures passing beneath the inguinal ligament

#### Contents (from Lateral to Medial)
The structures passing through this space transition from the posterior abdominal wall and pelvis into the thigh. They are highly organized in their mediolateral arrangement:

| Structure | Description & Location |
| :--- | :--- |
| **Lateral femoral cutaneous nerve** | Passes deep to the lateral aspect of the inguinal ligament to supply the lateral thigh. |
| **Iliopsoas Muscle** | Formed by the union of the iliacus and psoas major muscles; acts as a powerful hip flexor. |
| **[[femoral nerve]]** | Lies outside the femoral sheath, lateral to the femoral artery, positioned over the iliacus muscle. |
| **[[femoral artery]]** | Housed within the lateral compartment of the femoral sheath. |
| **Femoral vein** | Housed within the intermediate compartment of the femoral sheath. |
| **[[femoral canal]] (Lymphatic compartment)** | The most medial compartment of the femoral sheath. Contains lymphatic vessels and the deep inguinal lymph node (Lymph node of Cloquet). |

*(Note: The femoral sheath is a downward fascial funnel formed by the fascia transversalis anteriorly and fascia iliaca posteriorly. It encloses the femoral vessels and lymphatic canal but strictly **excludes** the femoral nerve).*

#### Mnemonic
To easily recall the order of the major structures passing beneath the inguinal ligament from **Lateral to Medial**, remember the classic acronym **NAVEL**:
*   **N**erve (Femoral nerve)
*   **A**rtery (Femoral artery)
*   **V**ein (Femoral vein)
*   **E**mpty space (Femoral canal)
*   **L**ymph node (Node of Cloquet)

#### Applied Clinical Anatomy
*   **[[Femoral hernia]]:** The femoral canal normally functions as an "empty" expansion space to permit the dilation of the adjacent femoral vein during increased venous return. However, loops of intestine or peritoneum can protrude into this canal, presenting clinically as a soft swelling *below and lateral* to the pubic tubercle. 
    *   **Demographics:** It is significantly more common in females due to a broader pelvis, making the femoral ring wider, combined with relatively smaller femoral vessels.
    *   **Congenital status:** Unlike indirect inguinal hernias, femoral hernias are *never* congenital.
    *   **Complications:** Because the borders of the femoral ring are rigid (e.g., the sharp edge of the lacunar ligament medially and the inguinal ligament anteriorly), femoral hernias carry a high risk of obstruction and strangulation.
*   **Psoas Abscess:** Infections such as tuberculosis in the lumbar vertebrae can produce pus that tracks downwards within the investing sheath of the psoas major muscle. This fluid tracks deep to the inguinal ligament and can present as a painless, soft swelling in the upper medial part of the thigh.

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
