---
status: pending
tags: []
subject: Anatomy
topic: Female Genitalia
up: 734
---

# Uterine Ligaments

### Classification of Uterine Ligaments
The ligaments of the uterus are anatomically and functionally divided into two major categories: **Peritoneal (False) Ligaments** and **Fibromuscular (True/Mechanical) Ligaments**. 

*   **False Ligaments:** Formed by mere peritoneal folds and do not provide significant mechanical support to the uterus.
*   **True Ligaments:** Formed by condensations of the pelvic fascia (endopelvic fascia) and fibromuscular tissue. They are the primary mechanical supports that hold the uterus in place and maintain its normal anteverted and anteflexed position.

---

### Peritoneal (False) Ligaments
These are peritoneal reflections from the uterus to the surrounding pelvic walls and organs.

#### 1. Anterior Ligament
*   Consists of the uterovesical fold of peritoneum.
*   Reflected from the anterior surface of the uterus (at the level of the anatomical internal os) onto the superior surface of the urinary bladder.
*   Forms the shallow **vesico-uterine pouch**.

#### 2. Posterior Ligament
*   Consists of the rectovaginal fold of peritoneum.
*   Reflected from the posterior surface of the uterus and the posterior vaginal fornix onto the anterior surface of the rectum.
*   Forms the deep **recto-uterine pouch (of Douglas)**, which is the most dependent part of the pelvic peritoneal cavity.

#### 3. Broad ligament of the Uterus
These are wide, double-layered folds of peritoneum extending from the lateral margins of the uterus to the lateral pelvic walls. 
*   **Subdivisions:**
    1.  **Mesosalpinx:** The upper part enclosing the uterine (Fallopian) tube.
    2.  **Mesovarium:** A short posterior fold that attaches the ovary to the back of the broad ligament.
    3.  **Mesometrium:** The largest, most inferior part extending from the pelvic floor to the proper ovarian ligament and the body of the uterus. 
    4.  **Suspensory ligament of the ovary (Infundibulopelvic ligament):** The lateral extension over the external iliac vessels containing the ovarian vessels and nerves.

> [!warning] Diagram Alert
> coronal section of the uterus and broad ligament showing its parts and contents

**Table: Contents of the Broad Ligament**
| Category | Structures |
| :--- | :--- |
| **Tubes & Ligaments** | Uterine tube, Round ligament of uterus, Ligament of the ovary |
| **Vessels** | Uterine artery and vein, Ovarian artery and vein |
| **Nerves** | Uterovaginal nerve plexus, Ovarian nerve plexus |
| **Embryological Remnants** | Epoophoron, Paroophoron |
| **Connective Tissue** | Parametrium (dense connective tissue), Lymph nodes and vessels |

*Mnemonic for Broad Ligament Contents:* **3 Tubes/Bands, 2 Vessels, 2 Remnants**
*   *3 Tubes/Bands:* Uterine tube, Round ligament, Ovarian ligament
*   *2 Vessels:* Uterine vessels, Ovarian vessels
*   *2 Remnants:* Epoophoron, Paroophoron

---

### Fibromuscular (True) Ligaments
These are the most critical structures for maintaining the anatomical position of the uterus and preventing its downward prolapse into the vagina.

#### 1. Cardinal ligament (of Mackenrodt)
*   **Synonyms:** Transverse cervical ligament, lateral cervical ligament, paracervical ligament, sustentaculum of Bonny.
*   **Structure:** Fan-shaped, dense condensations of endopelvic fascia located on each side of the cervix, above the levator ani muscle.
*   **Attachments:** Extends from the lateral aspects of the cervix and the upper vaginal fornices to the lateral pelvic walls.
*   **Significance:** It constitutes the **main ligamentous support** of the uterus. The lower parts of the ureters and the uterine vessels traverse through this ligament.

#### 2. [[Uterosacral ligament]]
*   **Structure:** Condensations of endopelvic fascia containing fibrous tissue and smooth muscle.
*   **Attachments:** Pass backwards from the posterolateral aspect of the cervix and body of the uterus, run on either side of the rectum, and attach to the periosteum of the anterior sacrum (S2, S3 vertebrae).
*   **Function:** They keep the cervix braced backwards against the forward pull of the round ligaments. This opposing force couple actively maintains the **anteverted** axis of the uterus.

#### 3. Pubocervical Ligaments
*   **Structure:** Two firm bands of connective tissue derived from the endopelvic fascia.
*   **Attachments:** Pass forwards from the anterior aspect of the cervix and upper vagina, diverge around the urethra, and attach to the posterior surface of the pubic bones. 

#### 4. Round ligament of uterus
*   **Structure:** Two flat fibromuscular bands, roughly 10 to 12 cm long.
*   **Course:** Begins at the superolateral angle of the uterus (cornu) anteroinferior to the uterine tube $\rightarrow$ runs forwards and laterally between the layers of the broad ligament $\rightarrow$ passes through the deep inguinal ring $\rightarrow$ traverses the inguinal canal $\rightarrow$ breaks into thin filaments and merges with the areolar tissue of the **labium majus**.
*   **Function:** Keeps the uterine fundus pulled forwards, maintaining the angle of anteversion against the backward pull of the uterosacral ligaments.

*Mnemonic for True Supports:* **P**lease **C**all **U**s **R**ight away!
*   **P**ubocervical ligaments
*   **C**ardinal ligaments
*   **U**terosacral ligaments
*   **R**ound ligaments

---

### Clinical Anatomy

*   **Uterine Prolapse (Procidentia):** Weakening, stretching, or tearing of the true fibromuscular ligaments (especially the transverse cervical/cardinal ligaments) and the pelvic floor (perineal body/levator ani) during repeated childbirths can cause the uterus to sag and descend through the vaginal canal.
*   **Ureteric Injury in Hysterectomy:** Within the base of the broad ligament (cardinal ligament), the uterine artery crosses *anterior and superior* to the ureter (approximately 1.5 to 2 cm lateral to the cervix). This relationship ("water under the bridge") makes the ureter highly vulnerable to accidental ligation when the uterine artery is clamped during a hysterectomy.
*   **Canal of Nuck:** During fetal life, the round ligament of the uterus is accompanied by a tubular process of peritoneum through the inguinal canal. If this process fails to obliterate after birth, it persists as the canal of Nuck, which can become a site for cysts or an indirect inguinal hernia in females.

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
