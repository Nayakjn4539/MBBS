---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Circulation
up: 827
---

# Superficial External Pudendal Artery

#### Origin and Classification
The **superficial external pudendal artery** is one of the three superficial branches of the [[femoral artery]] (along with the superficial epigastric and superficial circumflex iliac arteries). It arises from the medial aspect of the proximal femoral artery, approximately 1 cm distal to the inguinal ligament, within the femoral triangle.

#### Anatomical Course and Relations
*   **Emergence:** After originating from the femoral artery, it courses medially and pierces the cribriform fascia at the saphenous opening.
*   **Venous Relation:** It typically passes medially *deep* to the great (long) saphenous vein as the vein approaches the saphenofemoral junction.
*   **Ligamentous/Cord Relations:** It courses medially across the superficial aspect of the [[spermatic cord]] in males, or the round ligament of the uterus in females.

> [!warning] Diagram Alert
> Anterior view of the femoral triangle showing the proximal femoral artery giving off its three superficial branches, with the superficial external pudendal artery piercing the cribriform fascia and crossing the spermatic cord.

#### Area of Distribution
This artery primarily supplies the skin and superficial fascial layers of the lower abdomen and the external genitalia:
*   **In Males:** Supplies the skin of the lower abdomen, the penile skin, and the anterior scrotal wall.
*   **In Females:** Supplies the skin of the lower abdomen and the labia majora.

#### Anastomoses
The superficial external pudendal artery forms vital collateral networks by anastomosing with branches of the [[internal pudendal artery]] (which is a branch of the internal iliac artery). This creates an important connection between the external iliac/femoral arterial system and the internal iliac arterial system.

#### Clinical and Surgical Anatomy
*   **Scrotal Surgery Incisions:** The branches of the superficial external pudendal artery that supply the anterior scrotal wall run parallel to the scrotal rugae and critically **do not cross the median raphe**. This anatomical detail is highly important in urological surgery; incisions made along the median raphe or parallel to the rugae help avoid transecting these vessels, thereby minimizing surgical bleeding. 
*   **Differentiation:** It must be distinguished from the *deep external pudendal artery*, which also arises from the femoral artery but passes deep to the fascia lata, crossing the pectineus and adductor longus muscles before piercing the fascia to supply the perineum and scrotum/labia.

#### Summary Table: Superficial External Pudendal Artery

| Feature | Description |
| :--- | :--- |
| **Origin** | Medial aspect of the proximal femoral artery |
| **Fascial Piercing** | Pierces the cribriform fascia at the saphenous opening |
| **Key Crossings** | Crosses deep to the great saphenous vein; superficial to the spermatic cord / round ligament |
| **Structures Supplied** | Skin of the lower abdomen, penis, anterior scrotum (males), labia majora (females) |
| **Anastomosis** | Branches of the internal pudendal artery |

#### Mnemonic for Superficial Branches of the Femoral Artery
To remember the three superficial branches of the femoral artery that emerge from the saphenous opening, use the mnemonic **SEC** (like the *Super Easy Circulation*):
*   **S**uperficial **E**pigastric artery
*   **S**uperficial **E**xternal pudendal artery
*   **S**uperficial **C**ircumflex iliac artery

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
