---
status: pending
tags: []
subject: Gynaecology
topic: Anatomy Of Female Genital Tract
up: 12
---

# Pelvic Cellular tissue

### Definition and Location
**Pelvic cellular tissue** is a layer of loose areolar connective tissue located between the pelvic peritoneum (superiorly) and the [[pelvic floor]]/levator ani muscles (inferiorly). It acts as a packing material, filling all the available spaces between the pelvic viscera and the pelvic walls.

> [!warning] Diagram Alert
> coronal section of the female pelvis showing the uterus, broad ligament, pelvic floor, and the location of pelvic cellular tissue

### Composition and Structure
The tissue is primarily composed of:
*   **Loose fatty tissue** and connective tissue.
*   **Unstriated muscle fibers**.
*   **Vascular structures:** It forms sheaths for blood vessels and lymphatics.
*   **Nerves:** It contains autonomic nerve plexuses.

### Nomenclature Based on Location
The cellular tissue is continuous but is named differently according to its location relative to the genital tract:
*   **[[Pelvic Fascia#Parametrium|Parametrium]]:** The tissue distributed around the vaginal vault, the supravaginal cervix, and extending laterally between the layers of the broad ligament.
*   **Paracolpos:** The tissue surrounding the vagina.
*   **Paracystium:** The tissue around the urinary bladder.
*   **Paraproctium:** The tissue surrounding the rectum.

### Endopelvic Fascia
The [[Pelvic Cellular tissue#Endopelvic Fascia|endopelvic fascia]] is closely related to the pelvic cellular tissue. It is divided into two layers:
1.  **Parietal Layer:** Forms the sheaths covering the pelvic muscles (e.g., obturator internus, levator ani).
2.  **Visceral Layer:** Ensheathes the pelvic organs (bladder, uterus, rectum).

### Condensations of Pelvic Cellular Tissue (Ligaments)
In specific areas, particularly near the **cervico-vaginal junction**, the pelvic cellular tissue condenses to form strong fibromuscular bands known as ligaments. These extend from the viscera to the pelvic walls and constitute the primary supports of the [[uterus]].

| Ligament | Synonyms | Attachment/Course | Contents/Relations |
| :--- | :--- | :--- | :--- |
| **Mackenrodt's Ligament** | Cardinal ligament, Transverse cervical ligament | Extends from the lateral side of the cervix and vagina to the lateral pelvic wall. | • **Uterine artery**: Crosses superiorly.<br>• **[[Ureter]]**: passes through the ureteric canal within this ligament, about 2 cm lateral to the cervix. |
| **Uterosacral Ligament** | | Extends from the posterior supravaginal cervix, encircling the rectum to attach to the sacrum (S2, S3, S4 vertebrae). | • **Frankenhauser plexus**: Autonomic nerve supply to the uterus runs along these ligaments. |
| **Pubocervical Ligament** | Vesicocervical ligament | Extends from the anterior aspect of the cervix, passing around the bladder to the posterior surface of the pubis. | • forms the **Bladder pillars** anteriorly. |

> [!warning] Diagram Alert
> superior view of the pelvis showing the cervix and the radiating condensations of pelvic fascia: pubocervical ligaments anteriorly, cardinal ligaments laterally, and uterosacral ligaments posteriorly

### Pelvic Spaces
The pelvic cellular tissue is arranged in such a way that it creates potential spaces between organs. These spaces are avascular and are exploited during pelvic surgery (e.g., radical hysterectomy) to isolate organs and vessels.

*   **Prevesical space (Space of Retzius):** Between the bladder and the pubic symphysis.
*   **Paravesical space:** Bounded medially by the bladder and laterally by the pelvic sidewall.
*   **Pararectal space:** Bounded medially by the rectum and laterally by the internal iliac artery.
*   **Rectovaginal space:** Potential space between the vagina and rectum.

### Clinical Importance
The pelvic cellular tissue serves several critical clinical functions:

1.  **Support:** It provides essential support to the pelvic organs (uterus, bladder, rectum, vagina), keeping them in position.
2.  **Protection:** It forms a protective sheath for pelvic blood vessels and the terminal part of the ureter.
3.  **Pregnancy Adaptations:** Marked **[[hypertrophy]]** and hyperplasia occur during pregnancy to widen the spaces and accommodate the growing uterus.
4.  **Routes of Infection Spread:** The cellular tissue creates continuous planes through which infection (cellulitis) can spread from the pelvis to distant sites.

**Spread of Pelvic Cellulitis:**
*   **To Perinephric Region:** Infection spreads upwards along the **ureter**.
*   **To the Buttock:** Infection spreads through the greater sciatic foramen along the **gluteal vessels**.
*   **To the Thigh:** Infection spreads through the femoral canal along the **external iliac vessels**.
*   **To the Groin:** Infection spreads through the inguinal canal along the **round ligament**.

### Mnemonic
**Spread of Pelvic Infection**
*Think of where the infection "Runs":*
*   **G**roin (**R**ound ligament)
*   **T**high (**E**xternal iliac vessels)
*   **B**uttock (**G**luteal vessels)
*   **K**idney (**U**reter)
*(Mnemonic: **G**reat **T**ime **B**uying **K**it-kats)*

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
