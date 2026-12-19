---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb
up: 770
---

# Femoral Sheath

The femoral sheath is a funnel-shaped fascial sleeve enclosing the upper 3 to 4 cm of the femoral vessels as they pass behind the inguinal ligament to enter the femoral triangle of the thigh. 

#### Shape and Symmetry
*   The sheath is asymmetrical.
*   The **lateral wall** is vertical.
*   The **medial wall** is oblique, sloping downwards and laterally.

#### Formation
The sheath is formed by the downward continuation of the fascial lining of the abdominal cavity into the thigh.
*   **Anterior Wall:** Formed by the downward extension of the [[fascia transversalis]] (from the anterior abdominal wall).
*   **Posterior Wall:** Formed by the downward extension of the fascia iliaca (from the posterior abdominal wall).

> [!warning] Diagram Alert
> transverse section of the femoral sheath showing its three compartments and contents

#### Compartments and Contents
The interior of the femoral sheath is divided into three separate compartments by two anteroposterior fascial septa. 

| Compartment | Location | Contents |
| :--- | :--- | :--- |
| **Arterial (Lateral) Compartment** | Most lateral | [[femoral artery]] and the femoral branch of the genitofemoral nerve. |
| **Venous (Intermediate) Compartment** | Middle | [[femoral vein]]. |
| **Lymphatic (Medial) Compartment** | Most medial | Known as the **Femoral Canal**. Contains a lymph node of Cloquet or Rosenmüller, lymphatic vessels, and a small amount of areolar connective tissue. |

*Important Note:* The femoral nerve is **not** a content of the femoral sheath. It lies outside and lateral to the sheath, deep to the fascia iliaca.

**Mnemonic to remember the order of structures in the femoral triangle (Lateral to Medial):**
**NAVEL**
*   **N**erve (Femoral Nerve - *Outside the sheath*)
*   **A**rtery (Femoral Artery - *Lateral compartment*)
*   **V**ein (Femoral Vein - *Intermediate compartment*)
*   **E**mpty space (Femoral Canal - *Medial compartment*)
*   **L**ymphatics (Lymph node of Cloquet - *Inside the Femoral canal*)

#### The Femoral Canal and Femoral Ring
The **femoral canal** is the medial compartment of the femoral sheath. 
*   **Shape & Size:** It is conical in shape and short, measuring about 1.25 cm (0.5 inches) in length. It is wider above and tapers below.
*   **Function:** It provides dead space for the expansion of the femoral vein during increased venous return.
*   **Femoral Ring:** The wide, oval-shaped upper opening (base) of the femoral canal.

**Boundaries of the Femoral Ring:**
1.  **Anteriorly:** Inguinal ligament.
2.  **Posteriorly:** Pectineus muscle and its covering fascia.
3.  **Medially:** Concave margin of the lacunar ligament.
4.  **Laterally:** The fascial septum separating it from the femoral vein.

The femoral ring is closed by a condensation of extraperitoneal connective tissue called the **femoral septum**. The parietal peritoneum covering the upper surface of this septum presents a slight depression known as the *femoral fossa*.

> [!warning] Diagram Alert
> boundaries of the femoral ring and the course of a femoral hernia

#### Clinical Anatomy

*   **[[femoral hernia]]:** The femoral canal represents a potential area of weakness in the abdominal wall. Abdominal contents (like a loop of bowel) can protrude through the femoral ring into the femoral canal, forming a femoral hernia. 
    *   The hernia swelling typically appears *inferolateral* to the pubic tubercle.
    *   It is **never congenital**.
    *   It is **more common in females** because females possess a wider pelvis, a correspondingly larger femoral canal, and relatively smaller femoral vessels compared to males.
*   **Strangulation and the Abnormal Obturator Artery:** The narrow, rigid boundaries of the femoral ring make femoral hernias highly susceptible to strangulation. To relieve a strangulated hernia, a surgeon may need to enlarge the femoral ring by cutting the lacunar ligament (the medial boundary). If an **abnormal obturator artery** is present and courses along the free margin of the lacunar ligament (a dangerous position), it is at high risk of being inadvertently cut during this surgical release, leading to severe hemorrhage.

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
