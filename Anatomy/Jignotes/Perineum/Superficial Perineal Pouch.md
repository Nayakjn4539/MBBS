---
status: pending
tags: []
subject: Anatomy
topic: Perineum
up: 746
---

# Superficial Perineal Pouch

### Definition and Location
The **superficial perineal pouch** (or space) is a completely enclosed fascial compartment located in the urogenital triangle of the perineum. It lies inferior (superficial) to the [[Perineal membrane]] and superior (deep) to the membranous layer of the superficial perineal fascia.

> [!warning] Diagram Alert
> Boundaries and contents of the superficial perineal pouch in coronal section

### Boundaries of the Superficial Perineal Pouch
The boundaries are identical in both males and females, defined by the surrounding fascial and bony frameworks:

| Boundary | Anatomical Structure |
| :--- | :--- |
| **Superficial (Inferior)** | [[Colles' fascia]] (*deep membranous layer of the superficial perineal fascia*) |
| **Deep (Superior)** | Perineal membrane (*inferior fascia of the urogenital diaphragm*) |
| **Lateral (On each side)** | Ischiopubic rami |
| **Posterior** | Closed tightly by the fusion of the perineal membrane with Colles' fascia and the [[Perineal body]] |
| **Anterior** | Open and continuous with the superficial spaces of the external genitalia (scrotum/penis or labia/clitoris) and the anterior abdominal wall (deep to Scarpa's fascia) |

### Contents: Male vs. Female Comparison
The contents vary based on the embryological derivatives of the external genitalia. 

| Feature | Male | Female |
| :--- | :--- | :--- |
| **Erectile Tissues** | **Root of penis:** Comprises two *corpora cavernosa* and one *corpus spongiosum* (which is traversed by the spongy urethra). | **Root of clitoris:** Comprises two *corpora cavernosa* and the two *bulbs of the vestibule* (separated by the vagina and urethra). |
| **Muscles** | 1. Bulbospongiosus <br> 2. Ischiocavernosus <br> 3. Superficial transversus perinei | 1. Bulbospongiosus (split into two by the vagina) <br> 2. Ischiocavernosus <br> 3. Superficial transversus perinei |
| **Glands & Ducts** | **No glands** are located here. Only the *ducts* of the bulbourethral (Cowper's) glands pass through to open into the spongy urethra. | **Greater vestibular (Bartholin's) glands** and their ducts are located entirely within this space. |
| **Arteries** | Branches of the internal pudendal artery: <br> - Posterior scrotal <br> - Transverse perineal <br> - Artery to the bulb, urethral artery, deep and dorsal arteries of the penis. | Branches of the internal pudendal artery: <br> - Posterior labial <br> - Transverse perineal <br> - Artery to the bulb of vestibule, urethral artery, deep and dorsal arteries of the clitoris. |
| **Nerves** | Branches of the [[Pudendal nerve]]: <br> - Posterior scrotal nerves <br> - Muscular branches <br> - Long perineal nerve (from posterior cutaneous nerve of thigh). | Branches of the pudendal nerve: <br> - Posterior labial nerves <br> - Muscular branches <br> - Long perineal nerve (from posterior cutaneous nerve of thigh). |

*Mnemonic to remember the muscular contents of the superficial perineal pouch:* **SIB**
* **S**uperficial transverse perineal
* **I**schiocavernosus
* **B**ulbospongiosus

### Muscles of the Superficial Perineal Pouch
All three muscles in this space are supplied by the **perineal branch of the pudendal nerve** and act collectively to stabilize the perineum and assist in sexual function.

1. **Bulbospongiosus**:
   * *In males*: Arises from the perineal body and midline raphe, wrapping around the bulb of the penis. **Action**: Compresses the bulb to empty the urethra of residual urine or semen; assists in erection by compressing the deep dorsal vein.
   * *In females*: Arises from the perineal body and separates to surround the vaginal orifice and bulbs of the vestibule. **Action**: Acts as a vaginal sphincter and assists in the erection of the clitoris.
2. **Ischiocavernosus**:
   * *In males and females*: Arises from the medial surface of the ischial ramus and covers the crus of the penis/clitoris. 
   * **Action**: Compresses the crus to force blood into the body of the penis/clitoris, maintaining erection.
3. **Superficial Transversus Perinei**:
   * *In males and females*: A narrow muscular slip extending from the ischial ramus medially to insert into the perineal body.
   * **Action**: Fixes and steadies the central perineal tendon (perineal body).

### Clinical Anatomy: Superficial Extravasation of Urine
* **Mechanism**: Rupture of the spongy urethra (e.g., from a straddle injury or improper catheterization) leads to the leakage of urine into the superficial perineal pouch. 
* **Path of Spread**: Because of the specific fascial attachments of Colles' fascia, the extravasated urine and blood track into anatomically specific areas:
  * *It spreads anteriorly* into the scrotum, the penis, and upward into the lower anterior abdominal wall (deep to Scarpa's fascia).
  * *It is prevented from spreading posteriorly* into the ischioanal fossa because Colles' fascia fuses with the posterior edge of the perineal membrane.
  * *It is prevented from spreading laterally* into the medial thighs due to the firm attachment of Colles' fascia to the ischiopubic rami and the fascia lata.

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
