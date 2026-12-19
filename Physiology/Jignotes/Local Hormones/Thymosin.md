---
status: pending
tags: []
subject: Physiology
topic: Local Hormones
up: 979
---

# Thymosin

**Classification:** Local hormone

#### **Source and Secretion**
*   **Site of Production:** Thymosin is secreted by the thymus gland, a primary lymphoid organ located in the superior mediastinum. 
*   **Cellular Origin:** It is produced by the [[Simple diffusion|epithelial cells]] (including thymic nurse cells) of the [[thymus]].
*   **Developmental Variation:** The thymus weighs 10–15 grams at birth, grows to 30–40 grams by puberty, and subsequently undergoes atrophy (replaced by fat) in adults. Despite this, it continues to produce [[T lymphocytes]] and secrete hormones throughout life.

#### **Mechanism as a Local Hormone**
*   By definition, a local hormone is a chemical secreted from an endocrine tissue that is primarily involved in the control of local tissue functions where it is secreted. 
*   Thymosin acts primarily via [[paracrine signaling]] within the thymic microenvironment to influence the neighboring precursor cells without needing to travel extensively through the systemic circulation.

#### **Physiological Functions**
*   **T Cell Maturation:** The primary function of thymosin is to stimulate the development, differentiation, and maturation of T lymphocytes (also referred to as thymocytes).
*   **Cellular Immunity:** By ensuring a steady supply of mature, functional T lymphocytes, thymosin is critical for the development and maintenance of [[cellular immunity]] (cell-mediated immune responses).
*   **Immune Tolerance:** It assists in the local processing of [[lymphocytes]] within the thymic cortex and thymic medulla, where thymic nurse cells help destroy lymphocytes that react against self-antigens, thereby preventing autoimmune responses.

> [!warning] Diagram Alert
> Flowchart depicting the secretion of thymosin from thymic epithelial cells and its paracrine action on the maturation and differentiation of T lymphocytes within the thymus

#### **Mnemonic**
Remember the **3 T's** of Cellular Immunity:
**T**hymosin from the **T**hymus trains **T**-cells!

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
