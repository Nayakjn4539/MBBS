---
status: pending
tags: []
subject: Anatomy
topic: Abdomen
up: 577
---

# Inguinal Canal

**Definition and Location**
The inguinal canal is an oblique intermuscular passage situated in the lower part of the anterior abdominal wall. 
*   **Location:** Positioned just above the medial half of the [[Inguinal ligament]].
*   **Length:** Approximately 4 cm (1.5 inches) long.
*   **Direction:** Directed downwards, forwards, and medially.

**Openings of the Inguinal Canal**
The canal extends between two openings: the deep and superficial inguinal rings.
1.  **Deep Inguinal Ring (Inlet):** 
    *   An oval opening in the [[Fascia transversalis]].
    *   **Location:** Situated 1.2 to 1.25 cm above the mid-inguinal point.
    *   **Relations:** Lies immediately lateral to the stem of the inferior epigastric artery.
2.  **Superficial Inguinal Ring (Outlet):**
    *   A triangular gap in the aponeurosis of the external oblique muscle.
    *   **Location:** Situated immediately above and medial to the pubic tubercle. 
    *   **Margins:** The margins of the ring are formed by the medial and lateral crura, which are united by intercrural fibers.

> [!warning] Diagram Alert
> Anterior view of the inguinal region showing the superficial and deep inguinal rings, along with the boundaries of the inguinal canal

### Boundaries of the Inguinal Canal

The walls of the inguinal canal are formed by the muscles and aponeuroses of the anterolateral abdominal wall. 

| Wall | Composition |
| :--- | :--- |
| **Anterior Wall** | **Whole extent:** Skin, superficial fascia, and external oblique aponeurosis.<br>**Lateral 1/3:** Strengthened by the fleshy fibers of the internal oblique muscle. |
| **Posterior Wall** | **Whole extent:** Fascia transversalis, extraperitoneal tissue, and parietal peritoneum.<br>**Medial 2/3:** Strengthened by the [[Conjoint tendon]] and the reflected part of the inguinal ligament. |
| **Roof** | Formed by the arched fibers of the internal oblique and transversus abdominis muscles. |
| **Floor** | Formed by the grooved upper surface of the inguinal ligament.<br>**Medial end:** Formed by the lacunar ligament. |
**Boundaries (MALT Mnemonic):**
*   **Roof (M):** **M**uscles (Arching fibers of internal oblique and transversus abdominis).
*   **Anterior wall (A):** **A**poneurosis of external oblique (and internal oblique laterally).
*   **Floor (L):** **L**igaments (Inguinal ligament and lacunar ligament medially).
*   **Posterior wall (T):** **T**ransversalis fascia (and conjoined tendon medially).
### Contents of the Inguinal Canal

The contents differ slightly between males and females:
*   **Males:** [[Spermatic cord]] and the Ilioinguinal nerve.
*   **Females:** Round ligament of the uterus and the Ilioinguinal nerve.

**Contents of the Spermatic Cord**
To easily remember the contents of the spermatic cord, use the rule of **"3-3-3"**:
*   **3 Arteries:** Testicular artery, Artery to the ductus deferens, Cremasteric artery.
*   **3 Nerves:** Genital branch of the genitofemoral nerve, Ilioinguinal nerve, Autonomic nerves.
*   **3 Other things:** Ductus deferens, Pampiniform plexus of veins, Remains of the processus vaginalis.

### Defense Mechanisms of the Inguinal Canal
The presence of the inguinal canal creates a potential weakness in the lower anterior abdominal wall. However, this is physiologically compensated by several mechanisms:
*   **Obliquity of the canal (Flap-Valve Mechanism):** The deep and superficial rings do not lie opposite each other. When intra-abdominal pressure rises (e.g., during coughing), the anterior and posterior walls are pushed together, closing the canal like a flap valve.
*   **Shutter Mechanism:** The arched fibers of the internal oblique muscle contract and pull downwards toward the inguinal ligament, acting like a shutter to strengthen the roof and constrict the canal.

### Clinical Anatomy

**Inguinal Hernia**
An inguinal hernia is the protrusion of a peritoneal sac (often containing abdominal viscera like intestine or omentum) through the inguinal region. It is classified into two main types:

1.  **Indirect Inguinal Hernia:**
    *   Occurs through a preformed sac (patent processus vaginalis).
    *   The sac enters the deep inguinal ring **lateral** to the inferior epigastric vessels and passes through the entire inguinal canal, potentially emerging through the superficial ring into the scrotum.
    *   More prone to obstruction or strangulation due to the narrow neck of the sac.
2.  **Direct Inguinal Hernia:**
    *   Occurs due to an acquired weakness of the posterior wall of the inguinal canal.
    *   The sac pushes directly forward **medial** to the inferior epigastric vessels, bypassing the deep ring entirely. 
    *   It passes through a region known as Hesselbach's triangle.

**[[Hesselbach's triangle]] (Inguinal Triangle)**
A crucial anatomical region on the inner surface of the lower abdominal wall where direct inguinal hernias occur.
*   **Medial boundary:** Lateral border of the rectus abdominis muscle.
*   **Lateral boundary:** Inferior epigastric artery.
*   **Inferior boundary:** Inguinal ligament (or iliopubic tract).

> [!warning] Diagram Alert
> Internal view of the lower abdominal wall highlighting Hesselbach's triangle and the inferior epigastric vessels relative to the deep inguinal ring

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
