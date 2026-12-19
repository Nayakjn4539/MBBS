---
status: pending
tags: []
subject: Anatomy
topic: Perineum
up: 748
---

# Anal Triangle

### Orientation and Divisions of the Perineum
A transverse line joining the anterior parts of the ischial tuberosities divides the perineum into two distinct triangular areas. The anterior area is the urogenital triangle, and the posterior area is the anal triangle. 
*   **Orientation:** The anal triangle faces inferiorly and posteriorly at an angle of approximately 120° from the plane of the urogenital triangle.
*   **Contents:** It contains the termination of the anal canal in the median plane and an ischioanal fossa on each side.

### Fascia and Cutaneous Innervation
*   **Superficial Fascia:** This layer is thin and continuous with the subcutaneous fascia of the skin of the perineum, thighs, and buttocks. It contains a massive amount of fat that fills the ischioanal fossa.
*   **Deep Fascia:** Formed by the inferior fascia of the pelvic diaphragm (which lines the inferior surface of the levator ani) and the fascia covering the obturator internus muscle below the attachment of the levator ani.
*   **Cutaneous Innervation:** 
    *   **Inferior rectal nerve (S2–S4):** Supplies the skin around the anus and over the ischioanal fossa.
    *   **Perineal branch of S4:** Supplies the skin posterior to the anus.

### Ischioanal fossa (Ischiorectal Fossa)
The ischioanal fossa is a wedge-shaped, horseshoe-like space situated on each side of the anal canal, below the pelvic diaphragm. 
*   **Function:** It allows for the necessary distention and expansion of the rectum and anal canal during the passage of feces. 
*   **Dimensions:** Approximately 5 cm in length (anteroposteriorly), 2.5 cm in width (side-to-side), and 5 to 6.2 cm in depth (vertically).

#### Boundaries of the Ischioanal Fossa
| Aspect | Anatomical Structure |
| :--- | :--- |
| **Base** | Skin of the perineum. |
| **Apex** | The line where the obturator fascia meets the inferior fascia of the pelvic diaphragm (origin of levator ani). |
| **Anterior** | Posterior border of the perineal membrane. |
| **Posterior** | Sacrotuberous ligament and the inferior border of the gluteus maximus. |
| **Medial** | Levator ani and the external anal sphincter (covered by deep fascia). |
| **Lateral** | Ischial tuberosity and obturator internus (covered by obturator fascia). |

#### Recesses of the Ischioanal Fossa
These are narrow extensions of the fossa beyond its main boundaries:
1.  **Anterior recess:** Extends forwards above the perineal membrane, reaching almost up to the posterior surface of the pubis.
2.  **Posterior recess:** Extends deep to the sacrotuberous ligament.
3.  **Horseshoe recess:** Connects the two ischioanal fossae behind the anal canal.

#### Contents of the Ischioanal Fossa
> **Mnemonic:** To remember the contents of the Ischioanal Fossa, use **P**udendal **P**ad **I**s **P**acked **I**n **P**erineum!
> *   **P** - **P**udendal canal and its contents.
> *   **P** - **P**ad of fat (Ischioanal pad of fat).
> *   **I** - **I**nferior rectal nerve and vessels.
> *   **P** - **P**osterior scrotal or labial nerves and vessels.
> *   **I** - **I**nnervation from S4 (Perineal branch).
> *   **P** - **P**erforating cutaneous branches (S2, S3).

> [!warning] Diagram Alert
> coronal section of the pelvis showing boundaries and contents of the ischioanal fossa

### Major Structural Components of the Anal Triangle

#### [[Pudendal canal]] (Alcock's Canal)
*   **Location:** A fascial tunnel present in the lateral wall of the ischioanal fossa, just above the sacrotuberous ligament.
*   **Formation:** Formed by the splitting of the obturator fascia or between the obturator fascia and the lunate fascia.
*   **Contents:** It transmits the pudendal nerve and the internal pudendal vessels.

#### External anal sphincter
*   **Structure:** A band of striated (skeletal) muscle that surrounds the most inferior part of the anal canal. 
*   **Innervation:** Supplied by the inferior rectal nerve and the perineal branch of the fourth sacral nerve.
*   **Function:** It is under voluntary control and functions to keep the anus and anal canal closed.

#### Anococcygeal Ligament (Anococcygeal Body)
*   **Structure:** A fibrofatty mass permeated with muscle fibers derived from the levator ani and the external anal sphincter.
*   **Location/Function:** Extends from the anus to the tip of the coccyx, providing critical structural support to the rectum.

### Clinical Anatomy
*   **Ischioanal Abscess:** Infections in the ischioanal fossa can lead to abscess formation. Because of the horseshoe recess connecting the two sides, a unilateral abscess can easily spread to become a bilateral horseshoe-shaped abscess.
*   **Perianal Abscess:** The perianal space (subcutaneous tissue near the anal orifice) contains fat tightly bound in small loculi by complete septa. Thus, infections or abscesses in this specific space are extremely painful due to the rapid buildup of tension.
*   **Pudendal Nerve Block:** Anesthetic procedures for childbirth (e.g., forceps delivery) often target the pudendal nerve as it crosses the ischial spine. This provides profound anesthesia to the perineum.
*   **Loss of Ischioanal Fat:** The ischioanal pad of fat acts as a vital cushion for the rectum. Loss of this fat in severely debilitating diseases (like chronic diarrhea in children) can result in rectal prolapse.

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
