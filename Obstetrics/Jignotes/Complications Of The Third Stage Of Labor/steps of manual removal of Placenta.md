---
status: pending
tags: []
subject: Obstetrics
topic: Complications Of The Third Stage Of Labor
up: 201
---

# steps of manual removal of Placenta

### **Manual Removal of Placenta**

#### **Indications**
*   **Placenta adherens** with profuse bleeding and/or failure to respond to other methods.
*   **Trapped placenta** not responding to other conservative methods.
*   **Complicated [[retained placenta]]** associated with shock, hemorrhage, or sepsis.

#### **Pre-operative Preparations**
*   **Location:** Shift the patient to an equipped **operating theater**.
*   **Antibiotic Prophylaxis:** Administer broad-spectrum antibiotics (e.g., 1 g of **[[ampicillin]]** + 500 mg **[[metronidazole]]** IV just before the procedure, followed by oral **[[amoxicillin]]** 500 mg 6 hours later). In cases of delayed admission, intrauterine swabs should be taken for culture and sensitivity before broad-spectrum antibiotics are given.
*   **Anesthesia:** The procedure is generally performed under **general anesthesia** (preferably utilizing **[[halothane]]** to achieve adequate **uterine relaxation**).
*   **Position:** Place the patient in the **lithotomy position**.

#### **Steps of the Procedure**
1.  **Introduction of the Hand:** 
    *   Hold the **umbilical cord** with the left hand and keep it taut, which helps in guiding the right hand up to the placenta.
    *   Under strict aseptic precautions, introduce the right hand with fingers kept close together in a cone shape (**accoucheur’s hand**) and proceed along the stretched cord into the **uterine cavity** to reach the placenta.
2.  **Locating the Placenta and Fundal Support:**
    *   Once the placenta is located, place the left hand externally over the abdomen on the **uterine fundus**. This provides counter-pressure and supports the uterus.
3.  **Separation of the Placenta:**
    *   Upon reaching the placental margin, insinuate the fingers into the plane of cleavage between the placenta and the **uterine wall**.
    *   Ensure the back of the hand remains in contact with the uterine wall.
    *   Gradually separate the placenta using sideways, slicing movements of the fingers until the entire placenta is detached.
4.  **Extraction and Exploration:**
    *   When completely separated, the placenta is extracted by traction on the cord using the other hand, or removed by grasping it with the hand as it is withdrawn.
    *   *Crucial Step:* Keep the uterine hand inside the uterus to explore the cavity and ensure that nothing is left behind.
5.  **Promoting Uterine Contractions:**
    *   Administer an **oxytocic agent**. Start an **oxytocin infusion** (20 units in 500 mL normal saline at 40–60 drops/min) or give IV **methergin** 0.2 mg.
    *   Gradually withdraw the uterine hand while continuously massaging the uterus with the external hand to ensure it becomes hard and well-contracted. This minimizes the risk of **[[postpartum hemorrhage]]** and **[[Inversion of the Uterus#Uterine Inversion|uterine inversion]]**.
6.  **Inspection of the Genital Tract:**
    *   Carefully inspect the **cervicovaginal canal** to exclude any traumatic injuries or tears.
7.  **Examination of the Placenta:**
    *   Thoroughly examine the expelled placenta and fetal membranes for completeness, looking for any missing cotyledon or piece of membranes.

> [!warning] Diagram Alert
> sequence of manual removal of the placenta showing the insertion of the accoucheurs hand, the slicing movement to separate the placenta from the uterine wall, and the external hand providing fundal support

#### **Difficulties and Unforeseen Complications**
*   **Hour-glass contraction:** The placenta may be trapped by a localized contraction ring of circular muscles, often due to the administration of an oxytocic (especially ergometrine) or undue uterine irritability from premature attempts to express the placenta. 
    *   *Management:* Relax the ring by deepening the plane of anesthesia (halothane is useful) before introducing the cone-shaped hand, and preferably separate the placenta from above downwards to minimize bleeding.
*   **Morbidly adherent placenta:** Often diagnosed during the procedure when a clear plane of cleavage between the placenta and the uterine wall cannot be made out. 
    *   *Management:* The placenta should be removed gently in fragments using an **ovum forceps**. If no cleavage is possible, a diagnosis of total **placenta accreta** is certain, which may require an early decision for **[[hysterectomy]]** in parous women.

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
