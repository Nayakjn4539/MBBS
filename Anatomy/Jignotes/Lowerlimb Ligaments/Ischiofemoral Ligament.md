---
status: pending
tags: []
subject: Anatomy
topic: Lowerlimb Ligaments
up: 812
---

# Ischiofemoral Ligament

**Overview & Location**
The ischiofemoral ligament is one of the major ligaments that reinforce and stabilize the [[hip joint]]. Functionally and structurally, it serves to thicken the posterior aspect of the articular fibrous capsule. 

**Anatomical Attachments**
*   **Proximal Attachment (Origin):** The ligament arises from the posterior portion of the [[ischium]], specifically locating its origin posteroinferior to the acetabulum.
*   **Distal Attachment (Insertion):** It attaches distally to the greater trochanter of the femur, anchoring itself deep to the iliofemoral ligament.

**Course and Fiber Arrangement**
The fibers of the ischiofemoral ligament exhibit a highly distinct morphological pattern that supports the posterior capsule:
*   **Central Fibers:** The central part of the ligament spirals superolaterally from its origin on the ischium. It courses directly posterior to the femoral neck to reach its distal insertion.
*   **Blending Fibers:** Certain fibers of this ligament do not reach the greater trochanter but instead blend directly with the zona orbicularis (the circular collar of fibers surrounding the neck of the femur).
*   **Inferior Fibers:** The most inferior fibers of the ischiofemoral ligament embrace the posterior circumference of the femoral neck.

**Summary Table of the Ischiofemoral Ligament**

| Feature | Description |
| :--- | :--- |
| **Joint Supported** | Hip Joint (reinforces the posterior aspect of the capsule) |
| **Proximal Origin** | Ischium (posteroinferior to the acetabular margin) |
| **Distal Insertion** | Greater trochanter (deep to the iliofemoral ligament) |
| **Fiber Course** | Spirals superolaterally behind the femoral neck |
| **Related Structures** | Fibers blend with the zona orbicularis and embrace the posterior femoral neck |

> [!warning] Diagram Alert
> posterior view of the hip joint showing the spiraling fibers of the ischiofemoral ligament extending from the ischium to the greater trochanter and blending with the zona orbicularis

**Mnemonic**
To remember the attachments and course of the Ischiofemoral ligament:
**I**schium to **T**rochanter via a **S**piral **C**ourse 
*Think: "**IT'S C**omplex!*"
*   **I**schiofemoral = **I**schium to **T**rochanter 
*   **S**pirals behind the **C**ollum (neck of the femur).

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
