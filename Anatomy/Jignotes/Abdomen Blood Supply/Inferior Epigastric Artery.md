---
status: pending
tags: []
subject: Anatomy
topic: Abdomen Blood Supply
up: 618
---

# Inferior Epigastric Artery

### Origin
*   The inferior epigastric artery arises from the [[External iliac artery]] immediately superior to the inguinal ligament.

### Course
*   It ascends obliquely and medially towards the umbilicus, running deep to the transversalis fascia.
*   It courses along the medial margin of the deep inguinal ring.
*   The artery enters the [[rectus sheath]] by passing anterior to the arcuate line (of Douglas).
*   It then continues its ascent between the rectus abdominis muscle and the posterior layer of the rectus sheath.

### Branches and Anastomoses
*   **Terminal Branches:** Ascend and anastomose with the [[superior epigastric artery]] (a terminal branch of the internal thoracic artery) within the substance of the rectus abdominis muscle, typically at a variable level proximal to the umbilicus. This forms a crucial collateral circulation pathway between the subclavian and external iliac systems.
*   **Lateral Branches:** Anastomose with the terminal branches of the lower five posterior intercostal arteries, the subcostal artery, and the lumbar arteries at the lateral border of the rectus sheath.
*   **Inferolateral Branches:** Anastomose with the deep circumflex iliac artery.
*   **Pubic Branch:** Descends behind the pubis to anastomose with the pubic branch of the obturator artery. 

### Key Anatomical Relations
*   **Deep Inguinal Ring:** The artery forms the medial boundary of the deep inguinal ring. The ductus deferens (in males) or the round ligament of the uterus (in females) passes medially into the pelvis by hooking around the lateral side of the inferior epigastric artery at this ring.
*   **Inguinal Triangle ([[Hesselbach's triangle]]):** The inferior epigastric vessels form the superolateral border of this clinically significant space. 

> [!warning] Diagram Alert
> Course of the inferior epigastric artery within the rectus sheath and its relations to the deep inguinal ring and Hesselbach's triangle

### Clinical Anatomy
**Differentiation of Inguinal Hernias**
The inferior epigastric artery is the primary surgical landmark for distinguishing between direct and indirect inguinal hernias during examination or surgery.

| Feature | Direct Inguinal Hernia | Indirect Inguinal Hernia |
| :--- | :--- | :--- |
| **Relation to Inferior Epigastric Artery** | Medial | Lateral |
| **Site of Protrusion** | Hesselbach's triangle (posterior wall of inguinal canal) | Deep inguinal ring |

*Mnemonic to remember hernia relations to the artery:* 
**MD LI** (**M**edial to artery = **D**irect hernia; **L**ateral to artery = **I**ndirect hernia).

**Abnormal Obturator Artery**
*   The pubic branch of the inferior epigastric artery may be unusually large and entirely replace the normal obturator artery. 
*   This aberrant vessel descends across the pelvic brim and is highly susceptible to dangerous iatrogenic hemorrhage during inguinal and femoral hernia repairs.

**Laparoscopic Surgery and Trocars**
*   Because the artery runs vertically in the abdominal wall, disruption of the vessel during surgical incisions (e.g., lateral insertion of laparoscopic trocars or abdominal drains) can cause a massive rectus sheath hematoma. 
*   Bleeding here is significant because there is no rigid adjacent tissue against which the bleeding can be effectively tamponaded.

### Variations
*   Occasionally, the inferior epigastric artery arises directly from the femoral artery. In this variant, it ascends anterior to the femoral vein before passing deep to the inguinal ligament into the abdominal cavity.
*   Rarely, it arises from the external iliac artery from a common trunk shared with an aberrant obturator artery.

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
