---
status: pending
tags: []
subject: Dermatology
topic: Aesthetic Procedures
up: 326
---

# Liposuction

### Liposuction Overview

Liposuction is a surgical procedure utilized for the removal of local areas of adipose tissue to improve overall body contour. 
*It is strictly a body-contouring procedure; it is not a treatment for obesity and should not be used as a weight loss mechanism.*

### Sites and Indications

Liposuction is widely used for both cosmetic contouring and the management of specific medical conditions. 

| Aesthetic Contouring Sites | Medical Indications |
| :--- | :--- |
| Abdomen | [[Gynecomastia]] |
| Thighs | Buffalo hump |
| Neck and jowls | [[Lipoma]] (via extraction or liposuction) |
| Knees and ankles | Lipodystrophy |
| Breasts | Axillary hyperhidrosis |
| | [[Fox-Fordyce disease]] (via liposuction-assisted curettage) |

**Mnemonic for Medical Indications of Liposuction:** **HALF-BAG**
* **H**yperhidrosis (axillary hyperhidrosis)
* **A**dipose contouring
* **L**ipoma
* **F**ox-Fordyce disease
* **B**uffalo hump
* **A**bnormal fat (lipodystrophy)
* **G**ynecomastia

### Technique: Tumescent Liposuction

The most common technique employed by dermatologists is tumescent liposuction, which avoids the need for general sedation. 

1. **Infiltration:** The targeted area is heavily infiltrated with dilute tumescent anesthesia. This solution typically consists of 0.05–0.1% [[lidocaine]]. The universally accepted total safe concentration limit for lidocaine during this procedure is 55 mg/kg.
2. **Aspiration:** The targeted fat is aspirated using specially designed cannulas that are attached to a vacuum. 
3. **Cannula Selection:** The physical characteristics of the cannula determine the volume and aggressiveness of fat aspiration. More aggressive cannulas are characterized by having a larger bore, a pointier tip, and multiple, larger holes placed near the tip.

> [!warning] Diagram Alert
> before and after pictures demonstrating abdominal body contouring via tumescent liposuction

### Benefits of Tumescent Anesthesia

Using tumescent anesthesia provides several critical physiological and surgical advantages:
* Allows the procedure to be performed comfortably entirely under local anesthesia.
* Provides excellent [[hemostasis]], minimizing intraoperative and postoperative bleeding.
* Induces hydrodissection of adipocytes, which mechanically separates fat cells and greatly facilitates aspiration.

### Safety Profile and Efficacy

* **Safety Record:** Office-based tumescent liposuction performed by dermatologic surgeons is highly safe and carries a lower complication rate compared to hospital-based procedures. 
* **General vs. Local Anesthesia:** The serious complications and mortalities historically associated with liposuction are strongly linked to the use of general anesthesia. There have been no reported deaths when patients were treated exclusively with tumescent anesthesia alone.
* **Alternative Modalities:** While heavily marketed, laser-assisted lipolysis has not been shown to be clinically superior to traditional tumescent liposuction.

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
