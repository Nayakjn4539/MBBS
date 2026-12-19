---
status: pending
tags: []
subject: Anatomy
topic: Pelvic Bones
up: 679
---

# Sacrococcygeal Joint

The sacrococcygeal joint is an amphiarthrodial joint, specifically classified as a Secondary cartilaginous joint (symphysis), which connects the terminal end of the vertebral column. 

#### Articular Surfaces
The joint is formed by the articulation between two distinct bony surfaces:
*   **Apex of the [[Sacrum]]:** The oval articular facet located on the inferior aspect of the fifth sacral vertebral body (S5).
*   **Base of the [[Coccyx]]:** The corresponding oval articular facet on the superior aspect of the first coccygeal vertebral body (Co1).
*   *Note on Cornua:* Posterolateral to the central articulation, the two upward-projecting coccygeal cornua articulate with the downward-projecting sacral cornua. 

#### Fibrocartilaginous Union
A thin, fibrocartilaginous [[Intervertebral disc]] is interposed between the articular surfaces of the sacrum and the coccyx, firmly uniting the two bones.

#### Ligaments of the Sacrococcygeal Joint
The ligaments supporting this joint are direct homologues of the ligaments that bind the typical vertebrae higher up in the spinal column. 

| Sacrococcygeal Ligament | Homologous Vertebral Ligament | Description & Attachments |
| :--- | :--- | :--- |
| **Ventral sacrococcygeal ligament** | Anterior longitudinal ligament | Descends on the anterior (pelvic) surface of the sacrum and coccyx, connecting the bony segments. |
| **Deep posterior sacrococcygeal ligament** | Posterior longitudinal ligament | Lies deep to the superficial posterior ligament, directly covering the posterior aspects of the S5 and Co1 bodies within the sacral canal. |
| **Superficial posterior sacrococcygeal ligament** | Ligamenta flava, supraspinous, and interspinous ligaments | Roofs over the lower sacral canal. It extends from the margins of the sacral hiatus to the posterior surface of the coccyx. |
| **Lateral sacrococcygeal ligaments** | Intertransverse ligaments | Connect the inferolateral angles of the sacrum to the rudimentary transverse processes of the first coccygeal vertebra. |
| **Intercornual ligaments** | *(None)* | Short ligamentous bands that firmly attach the sacral cornua to the corresponding coccygeal cornua. |

> [!warning] Diagram Alert
> sagittal and posterior views of the sacrum and coccyx demonstrating the sacrococcygeal joint and its stabilizing ligaments

#### Movements and Age Changes
*   **Mobility:** Normally, the joint permits only slight passive movements (flexion and extension) of the coccyx. 
*   **Clinical/Obstetric Significance:** During pregnancy, hormonal changes cause relaxation of these ligaments. During childbirth, this allows the coccyx to extend (be pushed backward), increasing the anteroposterior diameter of the pelvic outlet to facilitate the passage of the fetus.
*   **Age Changes:** The joint frequently undergoes gradual synostosis (bony fusion) later in life, particularly in males, rendering the joint completely immobile.

**Mnemonic to remember the Sacrococcygeal Ligaments:**
*To remember the ligaments stabilizing this joint, use the phrase:* 
**V**ery **D**eep **S**acral **L**igaments **I**nterconnect
*   **V**entral sacrococcygeal ligament
*   **D**eep posterior sacrococcygeal ligament
*   **S**uperficial posterior sacrococcygeal ligament
*   **L**ateral sacrococcygeal ligaments
*   **I**ntercornual ligaments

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
