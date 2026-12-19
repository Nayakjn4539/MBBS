---
status: pending
tags: []
subject: Anatomy
topic: Perineum
up: 749
---

# Ischiorectal Fossa

### Ischiorectal Fossa (Ischioanal Fossa)

**Definition:** A wedge-shaped space situated on each side of the [[anal canal]] below the [[pelvic diaphragm]]. 
**Primary Function:** It acts as an expandable, fat-filled cushion that accommodates the distention of the rectum and anal canal during the passage of feces.

**Dimensions:**
*   **Length (anteroposteriorly):** ~5 cm
*   **Width (side-to-side):** ~2.5 cm
*   **Depth (vertically):** 5 to 6.2 cm

> [!warning] Diagram Alert
> coronal section of the pelvis showing boundaries and contents of the ischiorectal fossa

### Boundaries
The fossa is wedge-shaped with its base directed downwards towards the skin surface and its apex directed upwards into the pelvic cavity.

| Boundary | Anatomical Structures |
| :--- | :--- |
| **Base** | Skin of the perineum. |
| **Apex** | The line where the obturator fascia meets the inferior fascia of the pelvic diaphragm (anal fascia). This corresponds directly to the origin of the levator ani muscle. |
| **Anterior** | Posterior border of the perineal membrane (with the exception of the anterior recess). |
| **Posterior** | Lower border of the gluteus maximus muscle and the sacrotuberous ligament. |
| **Lateral Wall** | *Vertical.* Formed by the obturator internus muscle with its overlying obturator fascia, and the medial surface of the ischial tuberosity. |
| **Medial Wall** | *Sloping downwards and medially.* Formed by the levator ani muscle with anal fascia (in the upper part) and the external anal sphincter with its covering fascia (in the lower part). |

### Recesses
The ischiorectal fossa is not a perfectly closed box; it presents narrow extensions (recesses) beyond its primary boundaries:
1. **Anterior Recess:** Extends forwards above the perineal membrane, reaching almost to the posterior surface of the body of the pubis. It is closely related to the prostate gland in males or the vagina in females.
2. **Posterior Recess:** A smaller extension projecting deep to the sacrotuberous ligament.
3. **Horseshoe Recess:** A connective posterior pathway that joins the left and right ischiorectal fossae behind the anal canal.

### Internal Spaces and Canals
The internal architecture is partitioned by fascial layers into distinct functional spaces:
*   **Perianal Space:** Separated from the deep ischioanal space by a fascial septum (perianal fascia). The fat here is tightly arranged in *small loculi* (complete septa). **Clinical Note:** Infections here are extremely painful due to high tissue tension.
*   **Ischioanal Space:** Large and deep. The fat is loosely arranged in *large loculi* (incomplete, delicate septa). Infections here are less painful initially because the swelling can expand without creating immediate high tension.
*   **[[pudendal canal]] (Alcock's Canal):** A fascial tunnel situated in the lateral wall of the fossa (split within the obturator fascia). It transmits the pudendal nerve and internal pudendal vessels.

### Contents
*   **Ischioanal pad of fat:** The main, bulky tissue filling the space.
*   **Inferior rectal nerve and vessels:** Pass through the fossa from the lateral to the medial side, arching upwards above the fat to supply the external anal sphincter, anal mucosa, and perianal skin.
*   **Pudendal canal contents:** Pudendal nerve and internal pudendal vessels.
*   **Posterior scrotal (or posterior labial) nerves and vessels:** Cross the anterolateral part of the fossa before entering the urogenital triangle.
*   **Perineal branch of the fourth sacral (S4) nerve:** Enters the posterior angle of the fossa and runs over the levator ani.
*   **Perforating cutaneous branches (S2, S3):** Appear at the lower border of the gluteus maximus in the posterior part of the fossa.

**Mnemonic for Contents:**
*To remember the nerves, vessels, and tissues traversing the fossa:* **"P**udgy **P**elvic **P**arts **P**refer **I**ntense **F**at"
*   **P**udendal canal contents
*   **P**osterior scrotal/labial nerves & vessels
*   **P**erineal branch of S4
*   **P**erforating cutaneous branches (S2, S3)
*   **I**nferior rectal nerve & vessels
*   **F**at (Ischioanal pad of fat)

### Clinical Anatomy (Applied Anatomy)
*   **Ischioanal Abscess:** The fat-filled spaces are common sites for infection. An abscess can burst internally into an anal crypt or externally onto the perineal skin, creating a draining tract.
*   **fistula in ano:** Often arises from a spontaneously ruptured or surgically drained ischioanal abscess. It presents as an abnormal epithelialized tract connecting the lumen of the anal canal to the exterior perianal skin. 
*   **Contralateral Spread:** Because of the *horseshoe recess*, a unilateral abscess can easily track behind the anal canal and infect the contralateral side, forming a "horseshoe abscess".
*   **Rectal Prolapse:** The ischioanal fat pad acts as a vital cushion-like support for the rectum. Severe loss of this fat in debilitating diseases (e.g., chronic diarrhea in malnourished children) can remove this support and lead to rectal prolapse.
*   **Ischioanal Hernia (Hiatus of Schwalbe):** A rare herniation of pelvic organs into the ischiorectal fossa through an occasional anatomical gap between the tendinous origin of the levator ani muscle and the obturator fascia.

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
