---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 764
---

### Superficial Inguinal Lymph Nodes

The superficial inguinal lymph nodes are a highly significant collection of lymph nodes situated in the superficial fascia of the femoral triangle, just distal to the [[inguinal ligament]]. They are clinically vital as they receive lymphatic drainage from an extensive area of the body, encompassing the entire lower limb, the perineum, and the trunk below the umbilical plane. 

#### Anatomical Arrangement
These nodes vary in size and number but are classically arranged in a **T-shaped** pattern. Based on this arrangement, they are divided into two main intersecting groups:
*   **Horizontal Group:** Situated parallel and just inferior to the inguinal ligament. It is further subdivided into lateral and medial clusters.
*   **Vertical Group:** Descends vertically along the proximal segment of the saphenous vasculature.

> [!warning] Diagram Alert
> A T-shaped anatomical diagram illustrating the upper horizontal (lateral and medial) and lower vertical groups of superficial inguinal lymph nodes relative to the inguinal ligament and great saphenous vein

#### Subdivisions and Drainage Territories

| Group | Location | Areas of Lymphatic Drainage |
| :--- | :--- | :--- |
| **Lower Vertical Group** | Placed longitudinally along both sides of the terminal part of the great saphenous vein. Consists of about 4 or 5 nodes. | Drains the skin and superficial fascia of the majority of the lower limb (great saphenous territory). *Note: Lymphatics accompanying the short saphenous vein cross the leg to join the great saphenous vein and ultimately drain into this group.* |
| **Upper Lateral Group** | Placed horizontally below the lateral part of the inguinal ligament. Consists of 2 or 3 nodes. | Drains the skin and fascia of the lateral aspect of the infraumbilical anterior abdominal wall, the gluteal region (buttock), the flank, and the back below the umbilical plane. |
| **Upper Medial Group** | Placed horizontally below the medial end of the inguinal ligament. Consists of 2 or 3 nodes. | Drains the medial part of the infraumbilical anterior abdominal wall, external genitalia (scrotum/penis in males, labia/clitoris in females), perineum, terminal urethra, lower vagina, anal canal (below pectinate line), and the superolateral angle of the uterus (via the round ligament). |

*Mnemonic to remember the drainage of the Upper Medial Group:* **A PAVE**
*   **A**bdominal wall (medial infraumbilical part)
*   **P**erineum (and prostate/penis)
*   **A**nal canal (lower part)
*   **V**agina (lower part)
*   **E**xternal genitalia & superolateral uterus

#### Efferent Lymphatic Pathway
*   The efferent lymphatic vessels originating from all superficial inguinal lymph nodes penetrate the cribriform fascia covering the saphenous opening.
*   They predominantly terminate in the deep inguinal nodes, which are situated deep to the deep fascia, medial to the upper part of the femoral vein. 
*   A small number of efferent vessels may bypass the deep inguinal nodes entirely and drain directly into the external iliac nodes located within the pelvis.

#### Clinical Anatomy
*   **Lymphadenopathy:** Because the superficial inguinal lymph nodes drain such a vast territory, infections, venereal diseases, or malignancies in the lower limb, perineum, external genitalia, or lower abdomen can result in painful swelling and enlargement of these nodes (lymphadenitis).
*   **Filariasis:** Parasitic infections, such as those caused by *Wuchereria bancrofti*, commonly target the lymphatics of the lower limb and groin. The microfilariae can block the lymphatic vessels, leading to massive, solid edema and thickening of the skin known as elephantiasis, which frequently involves the lower limb or the scrotum.
*   **Metastatic Spread:** Malignant cells from cancers of the skin of the lower limb, the anal canal (below the pectinate line), or the external genitalia often metastasize first to the superficial inguinal nodes.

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
