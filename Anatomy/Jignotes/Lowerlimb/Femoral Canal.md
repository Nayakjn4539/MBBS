---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 771
---

# Femoral Canal

### Overview and Dimensions
The femoral canal represents the medial compartment of the [[femoral sheath]]. It is conical in shape, being wider above at its base and narrower below. The canal is relatively short, measuring approximately 1.5 cm in length, and is about 1.5 cm wide at its base. 

### The Femoral Ring
The base (or upper end) of the femoral canal is called the [[femoral ring]]. It is a site of potential weakness in the anterior abdominal wall. 

**Boundaries of the Femoral Ring**
| Direction | Boundary Structure |
| :--- | :--- |
| **Anteriorly** | [[inguinal ligament]] |
| **Posteriorly** | Pectineus muscle and its covering fascia |
| **Medially** | Concave margin of the lacunar ligament |
| **Laterally** | Septum separating the canal from the femoral vein |

*Important Structural Relations at the Ring:*
*   The inferior epigastric vessels are closely related to the junction of the anterior and lateral walls of the femoral ring.
*   The ring itself is closed off by a condensation of extraperitoneal connective tissue known as the *femoral septum*. 
*   The parietal peritoneum covering this septum from above features a slight depression known as the *femoral fossa*.

> [!warning] Diagram Alert
> boundaries of the femoral ring and compartments of the femoral sheath

### Contents of the Femoral Canal
The femoral canal acts primarily as a dedicated "dead space" that permits the necessary dilation of the adjacent femoral vein during periods of increased venous return. It contains the following structures:
1. **Lymph node of Cloquet or Rosenmüller:** A deep inguinal lymph node that drains the glans penis in males and the clitoris in females.
2. **Lymphatics:** Vessels draining into the deep inguinal lymph nodes.
3. **Areolar tissue:** A small amount of loose, fatty connective tissue.

### Clinical Anatomy

**Femoral Hernia**
Because the femoral canal is an area of potential weakness, abdominal contents (such as a loop of intestine or peritoneum) may protrude through the femoral ring, forming a [[femoral hernia]]. 
*   **Gender Predilection:** Femoral hernias are much more common in females. This is anatomically justified by the wider female pelvis, which creates a wider femoral canal, combined with the smaller relative size of the female femoral vessels.
*   **Presentation:** A femoral hernia presents as a swelling situated below and lateral to the pubic tubercle. Unlike certain types of inguinal hernias, a femoral hernia is never congenital.
*   **Surgical Risk:** If a femoral hernia becomes strangulated, a surgeon may need to enlarge the femoral ring to reduce the hernia by incising the lacunar ligament. During this maneuver, there is a critical risk of severing an *abnormal obturator artery*, which occasionally courses intimately related to the free margin of the lacunar ligament. 

**Mnemonic**
To remember the contents of the femoral triangle/sheath from lateral to medial, use the mnemonic **NAVEL**:
*   **N**erve (Femoral Nerve – *lies outside the femoral sheath*)
*   **A**rtery (Femoral Artery – *lateral compartment of the sheath*)
*   **V**ein (Femoral Vein – *intermediate compartment of the sheath*)
*   **E**mpty space / **L**ymphatics (Femoral Canal – *medial compartment of the sheath*)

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
