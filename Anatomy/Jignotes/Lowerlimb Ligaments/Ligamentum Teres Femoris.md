---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 813
---

# Ligamentum Teres Femoris

# Ligamentum Teres Femoris (Ligament of the Head of the Femur)

The **ligamentum teres femoris** (often referred to as the ligament of the head of the femur or ligamentum capitis femoris) is a somewhat flattened, triangular band of connective tissue located deep within the hip joint. 

> [!warning] Diagram Alert
> coronal section of the hip joint showing the ligament of the head of the femur bridging the acetabular fossa and the fovea capitis

### Morphology and Attachments
Structurally, the ligament resides inside the joint cavity but is ensleeved by a tubular reflection of the synovial membrane. Therefore, it is technically classified as *intracapsular but extrasynovial*.

| Part of Ligament | Osseous/Ligamentous Attachment |
| :--- | :--- |
| **Apex** | Attached anterosuperiorly to a distinct roughened pit on the femoral head known as the *fovea capitis*. |
| **Base** | Attached broadly to the margins of the acetabular notch and blends inferiorly with the **transverse acetabular ligament**. |

*Note:* The ligament may also receive variable connective tissue contributions from the margins of the non-articular acetabular fossa and the deepest layers of the hip joint capsule.

### Contents of the Ligament
While the ligament is mechanically weaker than the thick external capsule of the hip, it serves as a highly vital neurovascular conduit:
*   **Vascularity:** It houses the **artery of the ligament of the head of the femur**, which is a direct continuation of the acetabular branch of the [[obturator artery]]. 
*   **Innervation:** The ligament is richly supplied with fine, free nerve endings that primarily transmit nociceptive (pain) and proprioceptive (spatial awareness) signals. 

### Functional Significance
*   **Vascular Lifeline in Youth:** In the growing skeleton (childhood and adolescence), the artery within the ligament provides a crucial blood supply to the developing epiphysis of the femoral head. 
*   **Secondary Restraint:** Though not the primary stabilizer of the hip joint, the ligament becomes taut during adduction and lateral (external) rotation of the thigh, helping to prevent excessive movement.

### Clinical Anatomy
*   **[[Avascular necrosis]] of the Femoral Head:** In adults, the artery within the ligamentum teres frequently regresses and is insufficient to supply the entire femoral head. The primary blood supply shifts to the retinacular vessels running along the femoral neck. If a patient suffers a fracture of the neck of the femur, these retinacular vessels are often torn. Because the adult ligamentum teres cannot provide adequate compensatory blood flow, the femoral head is at a high risk of undergoing ischemic death (avascular necrosis). 
*   **Ligamentous Tears:** The ligament can be torn or avulsed during traumatic hip dislocations. Because of its dense population of free nerve endings, lesions here can be a source of severe, chronic hip pain. 

### Mnemonic
To easily remember the specific artery that runs inside the ligamentum teres, use this simple mnemonic:
**O**ur **A**rtery **L**ives **H**ere!
*   **O**bturator artery 
*   **A**cetabular branch 
*   **L**igament of the **H**ead (of the femur)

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
