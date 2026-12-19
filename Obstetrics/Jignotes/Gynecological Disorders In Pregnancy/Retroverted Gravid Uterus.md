---
status: pending
tags: []
subject: Obstetrics
topic: Gynecological Disorders In Pregnancy
up: 149
---

# Retroverted Gravid Uterus

A retroverted gravid uterus refers to a condition during pregnancy where the developing [[uterus]] tilts backward into the hollow of the sacrum rather than tilting forward (anteverted). While retroversion is a common anatomical variant in the non-pregnant state, it requires clinical attention if it persists and becomes symptomatic as the pregnancy advances.

#### Clinical Presentation and Complications
In most women, a retroverted gravid uterus spontaneously corrects itself and ascends into the abdomen around 12 to 14 weeks of gestation. However, if it fails to do so, it becomes incarcerated within the pelvis. 

According to the sources, the most significant clinical manifestation is:
*   **Retention of urine:** A retroverted gravid uterus is a prime gynecological cause of [[urinary retention]] during pregnancy. 

*(Note: The following pathophysiological mechanism is provided from general medical knowledge outside the provided sources to enhance understanding: As the retroverted uterus grows, the cervix is pushed upward and anteriorly behind the pubic symphysis. This severely stretches and compresses the [[female urethra]], leading to bladder outflow obstruction, paradoxical incontinence (overflow incontinence), and severe lower abdominal pain.)*

> [!warning] Diagram Alert
> Sagittal section of the female pelvis showing a retroverted gravid uterus incarcerated in the hollow of the sacrum, demonstrating the anterior displacement of the cervix and subsequent compression of the urethra against the pubic symphysis

#### Differential Diagnosis
When a pregnant patient presents with retention of urine, other gynecological pelvic masses that can cause similar obstructive symptoms must be ruled out. The sources identify the following conditions as primary differential diagnoses for urinary retention during pregnancy:
1.  Impacted uterine fibroid
2.  Impacted ovarian tumor

**Mnemonic to remember the causes of urinary retention in early pregnancy:** 
Think of the acronym **FOR**:
*   **F** - Fibroid (impacted)
*   **O** - Ovarian tumor (impacted)
*   **R** - Retroverted gravid uterus

#### Management Protocol
The immediate goal of management is to relieve the patient's symptoms and decompress the bladder, which subsequently allows the uterus the space it needs to spontaneously correct its position.

*   **Bladder Decompression:** The standard immediate treatment is to empty the [[urinary bladder]] using catheterization. 
*   **Instrument Selection:** A simple rubber catheter must be used for this procedure. 
*   **Contraindications:** A metal catheter is strictly avoided in obstetrics for this condition. The female urethra becomes extremely soft and highly vascular during pregnancy; using a rigid metal instrument carries a high risk of severe trauma and hemorrhage.

*(Note: Additional long-term management steps—such as placing the patient in the Sims' position or knee-chest position to encourage the uterus to fall forward, or in rare cases, manual reduction of the uterus under anesthesia—are part of standard clinical practice but are drawn from outside the provided text).*

#### Comparison of Catheterization Choices in Pregnancy

| Instrument | Usage in Retroverted Gravid Uterus | Clinical Rationale |
| :--- | :--- | :--- |
| **Simple rubber catheter** | Indicated (Treatment of choice) | Soft and pliable; safely drains the bladder without causing injury. |
| **Metal catheter** | Absolutely Contraindicated | High risk of inducing mechanical trauma to the soft, engorged, and highly vascular pregnant female urethra. |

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
