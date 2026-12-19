---
status: pending
tags: []
subject: Anatomy
topic: Perineal Ligaments
up: 755
---

# Round Ligament

### Round Ligament of the Uterus

The **round ligament of the uterus** is a paired, narrow, fibromuscular flat band that serves as one of the essential supports of the female reproductive tract. 

#### Gross Anatomy and Course
*   **Length:** Approximately 10 to 12 cm long.
*   **Origin:** Arises from the lateral angle (cornua) of the uterus, positioned anteroinferior to the utero-tubal junction.
*   **Course:** 
    1. Travels anterolaterally between the two layers of the broad ligament.
    2. Enters the deep inguinal ring, lying lateral to the inferior epigastric artery.
    3. Traverses the length of the [[inguinal canal]].
    4. Exits through the superficial inguinal ring.
*   **Termination:** After emerging from the superficial inguinal ring, the ligament breaks up into thin filaments and merges with the subcutaneous areolar tissue of the anterior third of the labium majus. *(Note: In some cadaveric studies, it has been observed to end just outside the superficial inguinal ring without extending to the caudal labium in about 50% of specimens).*

> [!warning] Diagram Alert
> Anterior view of the female pelvis showing the course of the round ligament from the uterine cornua, through the broad ligament and inguinal canal, terminating in the labium majus

#### Structure and Composition
*   **Proximal Part (near the uterus):** Contains a considerable amount of smooth muscle, along with skeletal muscle fibers, blood vessels, nerves, and lymphatic vessels.
*   **Distal Part:** The smooth muscle gradually diminishes, and the terminal portion becomes purely fibrous.
*   **Lymphatic Drainage:** The lymphatics traveling within the round ligament drain the uterine region around the utero-tubal junction directly into the [[superficial inguinal lymph nodes]].

#### Functions
*   **Maintenance of Uterine Position:** It keeps the fundus pulled forwards, maintaining the normal **angle of anteversion** of the uterus by counteracting the backward pull exerted by the uterosacral ligaments.

#### Embryological Basis
*   **Derivation:** The round ligament develops from the lower portion of the fetal **gubernaculum** (specifically, the segment that persists between the developing uterus and the labium majus). 
*   **Canal of Nuck:** During fetal life, the round ligament is accompanied through the inguinal canal by a tubular outpocketing of parietal peritoneum. If this peritoneal process persists after birth, it is termed the **canal of Nuck**. 

#### Summary of the Round Ligament
| Feature | Description |
| :--- | :--- |
| **Origin** | Lateral angle of the uterus (anteroinferior to the uterine tube) |
| **Insertion** | Subcutaneous tissue of the labium majus |
| **Length** | 10 to 12 cm |
| **Embryonic origin** | Gubernaculum (lower part) |
| **Primary Action** | Maintains uterine anteversion |
| **Lymphatic drainage** | Superficial inguinal lymph nodes |

#### Clinical Anatomy
*   **Canal of Nuck Hernia/Hydrocele:** A persistent canal of Nuck can act as a pathway for an indirect inguinal hernia in females or may accumulate fluid, forming a cyst or hydrocele of the canal of Nuck.
*   **Round Ligament Pain in Pregnancy:** As the uterus dramatically expands during pregnancy, the round ligaments undergo significant stretching and hypertrophy. This can cause sharp, spasmodic groin pain, a common and benign complaint during the second trimester.

#### Mnemonic for the Course of the Round Ligament
To remember the anatomical pathway of the round ligament from inside to outside:
**U**ncle **B**ob **D**rives **I**n **S**low **L**anes
*   **U**terus (Cornua)
*   **B**road ligament
*   **D**eep inguinal ring
*   **I**nguinal canal
*   **S**uperficial inguinal ring
*   **L**abium majus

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
