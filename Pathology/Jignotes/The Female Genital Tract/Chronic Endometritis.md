---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 801
---

# Chronic Endometritis

**Chronic endometritis** is a prolonged inflammatory condition affecting the **endometrium** (the inner lining of the uterus). 

#### **Etiology (Causes)**
The inflammation is typically secondary to an underlying condition, procedure, or infection. Common causes include:
*   **Retained products of conception**: Often following a delivery or abortion.
*   **[[Pelvic inflammatory disease]]** (PID): Frequently chronic and often caused by infections such as ***[[Chlamydia Trachomatis|Chlamydia]]***.
*   **Intrauterine device** (IUD): The presence of this foreign body can incite a chronic inflammatory response.
*   **[[Tuberculosis]]** (TB): Can cause **tuberculous endometritis**, which is almost always associated with **tuberculous salpingitis** (inflammation of the fallopian tubes).

> **Mnemonic for Causes of Chronic Endometritis:** 
> Remember **TRIP** 
> **T** - **Tuberculosis**
> **R** - **Retained products of conception**
> **I** - **Intrauterine device** (IUD)
> **P** - **Pelvic inflammatory disease**

#### **Clinical Presentation**
Patients with **chronic endometritis** commonly present with the following symptoms:
*   **Abnormal uterine bleeding**
*   Pelvic pain
*   **Infertility** 

#### **Histopathology (Microscopic Features)**
Accurate pathological diagnosis relies heavily on specific microscopic findings.

*   **Key Diagnostic Feature**: The presence of **plasma cells** in the stroma is *absolutely necessary* to establish a diagnosis of **chronic endometritis**. This is a crucial distinction because normal **endometrium** already contains **[[lymphocytes]]**.
*   **Cellular Infiltrate**: The inflammatory infiltrate characteristically consists of **plasma cells** alongside **lymphocytes** and **[[macrophages]]**.
*   **Special Variant (Tuberculous Endometritis)**: If the underlying cause is TB, the biopsy will classically demonstrate small **non-caseating granulomas**. 

> [!warning] Diagram Alert
> microscopic view of endometrial stroma highlighting the characteristic plasma cells with their eccentric nuclei and perinuclear clearing, alongside normal endometrial glands

#### **Summary of Pathological Findings**

| Feature | Description | Diagnostic Significance |
| :--- | :--- | :--- |
| **Plasma cells** | Found infiltrating the endometrial stroma | **Essential for diagnosis** (differentiates from normal physiologic state) |
| **Lymphocytes** and **Macrophages** | Accompanying chronic inflammatory cells | Non-specific; normally present in the **endometrium** |
| **Non-caseating granulomas** | Small granulomatous lesions | Highly indicative of **tuberculous endometritis** |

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
