---
status: pending
tags: []
subject: Physiology
topic: Sex Differentiation And Development
up: 985
---

# SRY Gene

### **The SRY Gene in Sex Differentiation**

The **SRY gene** is a critical genetic marker located on the **Y chromosome** that acts as the primary determinant for establishing [[gonadal sex]] during embryonic development. ==The SRY gene is located specifically on the short arm (p) of the Y chromosome, precisely at the band Yp11 (specifically Yp11.2).==

#### **Mechanism of Male Gonadal Development**
*   When a **Y chromosome** is present in the genetic makeup (e.g., normal XY males), the **SRY gene** is actively present and expressed.
*   The presence of the **SRY gene** dictates the development and expression of the **Testis Determining Factor** (**TDF**) and the **H-Y antigen**.
*   The downstream effect of **TDF** and the **H-Y antigen** drives the primitive, undifferentiated gonads to differentiate into **male gonads** (testes).

#### **Absence of the SRY Gene (Female Gonadal Development)**
*   In individuals with two **X chromosomes** (normal XX females), the **Y chromosome** is not present. 
*   **In the absence of a Y chromosome, the SRY gene is inherently absent**.
*   Consequently, the **Testis Determining Factor** (**TDF**) and the **H-Y antigen** fail to develop.
*   Without the masculinizing influence of the **SRY gene** and its associated factors, the gonads automatically follow the default developmental pathway. Therefore, instead of male gonads, **[[ovaries]]** develop.

> [!warning] Diagram Alert
> flowchart showing the presence and absence of the sry gene and its subsequent effect on gonadal differentiation into testes or ovaries

### **Comparison of SRY Gene Status and Gonadal Differentiation**

| Genetic Composition | SRY Gene Status | Associated Factors | Gonadal Development |
| :--- | :--- | :--- | :--- |
| **XY** | Present | **TDF** and **H-Y antigen** develop | **Male gonads** (Testes) |
| **XX** | Absent | **TDF** and **H-Y antigen** do not develop | **Ovaries** |

### **Mnemonic**
To easily remember the function of the **SRY gene** and its associated cascade, remember:
**"SRY Creates The H-Y Guy"**
*   **S** = **S**RY gene (on the Y chromosome)
*   **T** = **T**DF (**Testis Determining Factor**)
*   **H-Y** = **H-Y antigen**
*   **Guy** = Develops into a male (**male gonads**)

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
