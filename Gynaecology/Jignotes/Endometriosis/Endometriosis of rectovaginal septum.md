---
status: pending
tags: []
subject: Gynaecology
topic: Endometriosis
up: 110
---
### Endometriosis of the Rectovaginal Septum

**Endometriosis of the rectovaginal septum** represents a severe form of the disease, often classified under **Deep Infiltrating Endometriosis (DIE)**. It involves the infiltration of endometrial tissue into the septum located between the rectum and the vagina.

#### Definition and Classification
*   **Definition**: It is defined as the presence of endometrial glands and stroma infiltrating the rectovaginal septum.
*   **Classification**: It is considered a form of **Deep Infiltrating Endometriosis (DIE)**, which is defined by lesions penetrating deeper than **5 mm** under the peritoneal surface.
*   **Association**: It typically occurs in association with other forms of peritoneal or ovarian endometriosis and is often found with nodules in the cul-de-sac, rectosigmoid, and bladder area.

#### Pathogenesis
*   **Origin**: Anatomical, surgical, and pathological findings suggest that deep endometriotic lesions, including those in the rectovaginal septum, originate **intraperitoneally** rather than extraperitoneally.
*   **Mechanism**: The most accepted theory is the **retrograde menstruation theory**, where regurgitated endometrium implants and infiltrates deeply into the subperitoneal space.
*   **Relationship to nerves**: Deep infiltrating lesions in the rectovaginal septum often penetrate the nerve-rich areas of the posterior cul-de-sac, contributing to severe pain.

#### Clinical Features
The symptoms of rectovaginal endometriosis are often severe and debilitating.

**Symptoms**
*   **Deep Dyspareunia**: Pain deep in the pelvis during sexual intercourse is a hallmark symptom, caused by direct pressure on the involved pouch of Douglas (cul-de-sac) or uterosacral ligaments.
*   **Dyschezia**: Painful defecation, particularly during menstruation (cyclic dyschezia).
*   **Chronic Pelvic Pain**: Deep-seated pain in the pelvis, often radiating to the back or rectum.
*   **Rectal Bleeding**: Hematochezia (passage of blood per rectum) may occur cyclically if the disease infiltrates the bowel mucosa.
*   **Other**: Constipation, bloating, and early satiety if the bowel is significantly involved.

**Physical Signs**
*   **Tender Nodularity**: A painful swelling or nodule can be felt in the rectovaginal septum.
*   **Cul-de-sac Obliteration**: The pouch of Douglas may be obliterated due to fibrosis and adhesions.
*   **Vaginal Lesions**: Bluish or black-blue nodules may be visible in the **posterior vaginal fornix** during speculum examination, representing infiltration from the posterior vaginal wall.
*   **Uterosacral Induration**: Thickening and tenderness of the uterosacral ligaments are commonly palpable.

#### Diagnosis
Diagnosis relies on a combination of clinical suspicion, physical examination, and imaging.

**1. Clinical Examination**
*   **Rectovaginal Examination**: This is crucial for detecting deep infiltrating nodules in the rectovaginal septum.
*   **Timing**: Examination is best performed **during menstruation** when the lesions are largest and most tender, making them easier to palpate.

**2. Imaging Modalities**
*   **Transvaginal Ultrasound (TVS)**: Can detect deep endometriosis and ovarian endometriomas.
*   **Transrectal Ultrasound (TRUS)**: Useful for assessing the extent of rectal infiltration.
*   **Magnetic Resonance Imaging (MRI)**: Excellent for mapping the extent of deep infiltrating disease and involvement of adjacent structures like the bowel and ureters.
*   **Barium Enema / Colonoscopy**: May be used to rule out transmural rectosigmoidal involvement or stenosis.

**3. Laparoscopy (Gold Standard)**
*   Provides direct visualization of pelvic structures.
*   **Limitations**: Laparoscopy might miss deep disease buried under adhesions or located retroperitoneally if not carefully dissected. In such cases, palpation during surgery or preoperative imaging is vital.
*   **Biopsy**: Histological confirmation is recommended to exclude malignancy, especially in deeply infiltrating masses.

#### Management
Management is complex and often requires a multidisciplinary approach involving gynecologists, colorectal surgeons, and urologists.

**Medical Management**
*   **Goal**: Symptom relief (pain reduction).
*   **Efficacy**: Medical therapy (e.g., [[GnRH agonists]], progestins, oral contraceptives) may suppress symptoms but **does not** typically eradicate deep fibrotic nodules.
*   **Indications**: Generally reserved for patients who wish to avoid surgery or for symptom control before/after surgery.

**Surgical Management**
Surgery is the treatment of choice for symptomatic deep infiltrating endometriosis, especially when associated with significant pain or infertility.

*   **Objective**: Excision of all visible endometriotic lesions, including the rectovaginal nodule, and restoration of normal anatomy.
*   **Procedures**:
    *   **Dissection**: Careful dissection of the pararectal space to isolate the nodule.
    *   **Excision**: Removal of the nodule from the posterior vagina and anterior rectum.
    *   **Bowel Resection**: If the bowel is infiltrated, procedures may range from "shaving" the lesion to **discoid resection** or **segmental bowel resection** followed by reanastomosis.
    *   **Hysterectomy**: In severe cases where fertility is not desired, hysterectomy with excision of the rectovaginal nodule may be performed.

**Complications of Surgery**
*   Risk of rectovaginal fistula.
*   Ureteral injury (requires ureterolysis).
*   Bowel dysfunction.

---
### Summary Table: Clinical Features of Rectovaginal Endometriosis

| Feature | Description |
| :--- | :--- |
| **Primary Symptom** | Deep [[dyspareunia]] and cyclic dyschezia |
| **Physical Sign** | Tender nodule in the rectovaginal septum |
| **Vaginal Finding** | Bluish nodule in the posterior fornix |
| **Best Exam Time** | During menstruation |
| **Diagnostic Gold Standard** | Laparoscopy with histology |
| **Imaging of Choice** | [[Magnetic Resonance Imaging\|MRI]] or Transrectal Ultrasound |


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
