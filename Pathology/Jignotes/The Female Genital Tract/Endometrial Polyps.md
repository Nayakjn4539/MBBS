---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 802
---

# Endometrial Polyps

#### **Definition**
An **endometrial polyp** is a localized, benign overgrowth of endometrial tissue. Pathologically, it is defined as a *hyperplastic protrusion* of the endometrium that projects outward into the uterine cavity. 

#### **Aetiopathogenesis and Risk Factors**
The exact pathogenesis often involves localized endometrial unresponsiveness to progesterone or localized estrogen excess. According to the provided texts, a highly significant clinical association exists with certain pharmacologic therapies:
*   **Tamoxifen Therapy:** The development of an endometrial polyp can frequently arise as a direct side effect of tamoxifen administration. 
*   **Mechanism of Action:** Tamoxifen is a selective estrogen receptor modulator (SERM). While it is therapeutically utilized for its *anti-estrogenic effects* on the breast (to treat hormone receptor-positive breast cancers), it paradoxically exhibits pro-estrogenic agonist activity on the endometrium. This prolonged, unopposed estrogenic stimulation drives endometrial cell proliferation, culminating in hyperplastic polypoid growths.

#### **Clinical Presentation**
While some polyps may remain asymptomatic and are discovered incidentally, symptomatic patients classically present with:
*   **Abnormal Uterine Bleeding**: This is the primary clinical hallmark. Patients most commonly experience irregular bleeding, intermenstrual bleeding (spotting between periods), or postmenopausal bleeding. 

#### **Morphological Summary**
*(Note: While the provided foundational texts establish the hyperplastic nature of the lesion, independent verification is recommended for full diagnostic histological criteria, which typically include the triad of irregularly shaped endometrial glands, specialized fibrotic stroma, and thick-walled coiled blood vessels).*

| Feature | Pathological Description |
| :--- | :--- |
| **Gross Appearance** | Exophytic, *hyperplastic protrusion* arising from the endometrium |
| **Clinical Hallmark** | *Abnormal uterine bleeding* |
| **Primary Drug Association** | *Tamoxifen* |
| **Pathophysiologic Mechanism** | Localized estrogenic stimulation (due to anti-estrogenic effects on the breast but pro-estrogenic effects on the endometrium) |

> [!warning] Diagram Alert
> Cross-sectional view of the uterus demonstrating a hyperplastic polypoid mass projecting from the endometrial lining into the uterine cavity, illustrating its sessile or pedunculated base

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
