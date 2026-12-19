---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Blood Supply
up: 712
---

# Internal Pudendal Artery

The internal pudendal artery is the principal artery of the perineum and external genitalia. It exhibits a complex, winding course as it exits the pelvic cavity to supply the structures of the perineal region.

#### Origin
*   It is the smaller terminal branch of the anterior division of the **[[internal iliac artery]]** (the other being the inferior gluteal artery).
*   It is generally smaller in females than in males. 

#### Course and Relations
The course of the internal pudendal artery is traditionally divided into three parts based on its anatomical location:

**1. Pelvic Part**
*   Descends anterior to the piriformis muscle, the sacral plexus, and the inferior gluteal artery.
*   It exits the pelvic cavity by piercing the parietal pelvic fascia and passing through the lower part of the **greater sciatic foramen**, positioned strictly below the piriformis muscle.

**2. Gluteal Part**
*   Has a very brief course in the gluteal region.
*   Crosses the dorsal aspect of the tip of the ischial spine, lying deep to the gluteus maximus. 
*   *Key Relation:* It lies positioned between the pudendal nerve (which is medial) and the nerve to the obturator internus (which is lateral). 
*   It promptly leaves the gluteal region by passing through the lesser sciatic foramen to enter the perineum.

**3. Perineal Part (Pudendal Canal)**
*   Enters the lateral wall of the **ischioanal fossa**.
*   Travels downwards and forwards within the **[[pudendal canal]]** (Alcock's canal), a fascial tunnel formed by the splitting of the obturator internus fascia. 
*   It lies roughly 4 cm above the lower margin of the ischial tuberosity, accompanied by the internal pudendal veins and the pudendal nerve. 
*   It continues anteriorly into the deep perineal space where it terminates by dividing into its final branches for the external genitalia.

> [!warning] Diagram Alert
> Course of the internal pudendal artery from the pelvis through the sciatic foramina to the perineum

#### Branches and Distribution

The artery gives off several muscular branches in the pelvis and gluteal region, but its most clinically significant branches arise within the perineum. 

| Branch | Origin | Area of Supply |
| :--- | :--- | :--- |
| **Inferior Rectal Artery** (Inferior Anorectal) | Arises near the posterior end of the pudendal canal. | Pierces the medial wall of the canal to traverse the ischioanal fossa. Supplies the external anal sphincter, the anal canal (below the pectinate line), and the perianal skin. Anastomoses with superior and middle rectal arteries. |
| **Perineal Artery** | Arises near the anterior end of the pudendal canal. | Pierces the perineal membrane to enter the superficial perineal space. Supplies the transverse perinei, bulbospongiosus, and ischiocavernosus muscles. Terminates as **posterior scrotal** (or **posterior labial**) branches to the skin of the scrotum/labia majus. |
| **Artery of the Bulb** | Terminal branch in the deep perineal space. | Pierces the perineal membrane. Supplies the bulb of the penis and posterior urethra (or the bulb of the vestibule and vagina in females). |
| **Urethral Artery** | Terminal branch in the deep perineal space. | Pierces the perineal membrane. Supplies the anterior urethra and the corpus spongiosum. |
| **Deep Artery of the Penis / Clitoris** | Terminal branch in the deep perineal space. | Pierces the perineal membrane to enter the crus. Runs centrally within the corpus cavernosum to supply the erectile tissue. |
| **Dorsal Artery of the Penis / Clitoris** | Terminal branch in the deep perineal space. | Runs between the perineal membrane and the pubic symphysis to reach the dorsum of the penis/clitoris. Supplies the skin, superficial fascia, glans, and prepuce. |

#### Clinical Anatomy

*   **Erectile Dysfunction:** The internal pudendal artery is the primary source of blood for the erectile tissues via its deep and dorsal terminal branches. Vascular disease (e.g., atherosclerosis) in the aorta, internal iliac, or internal pudendal arteries can severely restrict blood flow, serving as a primary cause of vasculogenic erectile dysfunction.
*   **Ischioanal Fossa Surgery:** During perineal excisions of the rectum or incision and drainage of ischioanal abscesses, the inferior rectal (anorectal) branches are encountered. If severed, they tend to retract laterally into the fat of the ischioanal fossa, leading to troublesome and concealed bleeding. 
*   **Pudendal Nerve Block:** When administering a pudendal nerve block for vaginal delivery or minor perineal procedures, the ischial spine is palpated transvaginally. The internal pudendal artery lies immediately adjacent to the nerve here, so aspiration before injection is critical to avoid intravascular injection of the local anesthetic.

#### Mnemonic for the Branches of the Internal Pudendal Artery
To remember the sequence of branches given off in the perineum: 
**"I Prefer Bringing Up Deep Doctors"**
*   **I**nferior Rectal Artery
*   **P**erineal Artery
*   **B**ulb (Artery of the Bulb)
*   **U**rethral Artery
*   **D**eep Artery (of Penis/Clitoris)
*   **D**orsal Artery (of Penis/Clitoris)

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
