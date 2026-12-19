---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Blood Supply
up: 708
---

# External Iliac Artery

The external iliac artery is a major paired blood vessel of the pelvic region that serves as the primary conduit of blood supply to the lower limb, alongside contributing to the perfusion of the lower anterior abdominal wall. 

#### Origin, Course, and Termination
*   **Origin:** It is the larger of the two terminal branches of the Common iliac artery. It arises anterior to the sacroiliac joint at the level of the lumbosacral intervertebral disc (L5/S1).
*   **Course:** It courses downwards and laterally along the medial border of the psoas major muscle, following the pelvic brim. 
*   **Surface Marking:** It is represented by the inferior two-thirds of a broad line drawn from the aortic bifurcation (1.25 cm to the left of the midline at L4) down to the midinguinal point.
*   **Termination:** The artery exits the pelvic cavity by passing deep to the [[Inguinal ligament]] at the midinguinal point, where it formally changes its name and continues as the [[Femoral artery]].

> [!warning] Diagram Alert
> course of the external iliac artery from the common iliac bifurcation to the inguinal ligament showing its two main branches

#### Branches and Distribution
The external iliac artery gives off two major branches just before it passes beneath the inguinal ligament to exit the pelvis:

| Branch | Origin | Course & Distribution |
| :--- | :--- | :--- |
| **[[Inferior epigastric artery]]** | Arises from the anterior aspect of the external iliac artery, just superior to the inguinal ligament. | Ascends medially in the extraperitoneal tissue to enter the rectus sheath. It supplies the rectus abdominis muscle and the overlying skin, eventually anastomosing with the superior epigastric artery. |
| **Deep circumflex iliac artery** | Arises from the lateral aspect of the external iliac artery, nearly opposite the inferior epigastric artery. | Runs laterally and upwards toward the anterior superior iliac spine (ASIS). It supplies the muscles attached to the iliac crest and the lateral abdominal wall. |

> **Mnemonic for External Iliac Artery Branches:**
> **I** **D**o **E**xercise! 
> **I**nferior epigastric artery
> **D**eep circumflex iliac artery
> (From the **E**xternal iliac artery)

#### Important Anatomical Relations
As it courses through the false pelvis, the external iliac artery has several critical relationships with surrounding structures:
*   **Anteriorly:** It is covered by parietal peritoneum. Near its termination, it is crossed anteriorly by the ductus deferens in males, or the round ligament of the uterus in females. These structures hook laterally around its inferior epigastric branch at the deep inguinal ring.
*   **Posteriorly and Medially:** The external iliac vein lies medial and partly posterior to the artery. 
*   **Laterally:** The psoas major muscle and the genitofemoral nerve lie lateral to the artery. 

#### Clinical Anatomy
*   **Collateral Circulation:** If blood flow through the external iliac artery is compromised or occluded (e.g., due to severe atherosclerosis or surgical ligation), collateral circulation can preserve the viability of the lower limb. This is maintained by vast anastomotic networks between branches of the internal iliac artery (e.g., gluteal arteries) and branches of the femoral artery (e.g., circumflex femoral arteries) in the thigh and gluteal region.
*   **Inguinal Hernia Landmarks:** The inferior epigastric branch of the external iliac artery is a vital surgical landmark. It forms the lateral border of Hesselbach's (inguinal) triangle. Clinically, a **direct inguinal hernia** protrudes anteriorly through the posterior wall of the inguinal canal *medial* to these vessels, whereas an **indirect inguinal hernia** passes through the deep inguinal ring *lateral* to the inferior epigastric vessels.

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
