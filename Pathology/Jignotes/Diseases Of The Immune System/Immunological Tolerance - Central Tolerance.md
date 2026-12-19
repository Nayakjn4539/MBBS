---
status: pending
tags: []
subject: Pathology
topic: Diseases Of The Immune System
up: 164
---

# Immunological Tolerance - Central Tolerance

### **Immunological Tolerance: An Overview**
[[Immunological tolerance]] is defined as a state of unresponsiveness to a specific self-antigen, which allows an individual to live in harmony with their own cells and tissues. This lack of responsiveness to self-antigens is a fundamental property of a healthy immune system. 

When the immune system fails to recognize self-molecules as its own, a breakdown of this tolerance occurs, resulting in tissue damage and the development of [[autoimmune diseases]]. 

Immunological tolerance is broadly classified into two main types:
1. **Central tolerance**
2. **[[Immunological tolerance#Peripheral Tolerance|Peripheral tolerance]]**

> [!warning] Diagram Alert
> flowchart illustrating the divisions of immunological tolerance and the basic pathways preventing autoimmunity

---

### **Central Tolerance**
Central tolerance develops very early in the life cycle of an immune cell. It refers to the process by which self-reactive [[T lymphocytes]] and [[B lymphocytes]]—those bearing receptors capable of recognizing self-antigens—are deleted, killed, or altered during their maturation phase. 

This crucial selection process takes place exclusively within the central (or generative) lymphoid organs:
*   **[[Thymus]]** for T lymphocytes.
*   **Bone marrow** for B lymphocytes.

The primary objective of central tolerance is to ensure that potentially harmful self-reactive [[T cells]] and [[B cells]] do not reach maturity, thereby preventing them from entering the systemic circulation and attacking healthy host tissues.

#### **Mechanisms of Central Tolerance**

**1. T-Cell Tolerance (Occurs in the Thymus)**
*   As immature T lymphocytes develop in the thymus, they are exposed to various self-molecules.
*   If a T cell recognizes and binds strongly to a self-antigen, it initiates a targeted self-destruction pathway.
*   This process of eliminating dangerous, self-reactive clones is referred to as **clonal deletion** or **negative selection**.
*   The mechanism of cell death utilized in this process is **[[apoptosis]]**.

**2. B-Cell Tolerance (Occurs in the Bone Marrow)**
*   Immature B lymphocytes developing in the bone marrow undergo a similar screening process against self-antigens.
*   Self-reactive B cells that strongly bind to self-antigens can undergo **apoptosis** (negative selection).
*   Alternatively, self-reactive B lymphocytes possess a unique rescue mechanism: they can switch to expressing new antigen receptors that are no longer self-reactive (a process widely known as receptor editing).

> [!warning] Diagram Alert
> illustration comparing the maturation and negative selection of T cells in the thymus versus B cells in the bone marrow

### **Comparison of Central Tolerance in Lymphocytes**

| Feature | T lymphocytes | B lymphocytes |
| :--- | :--- | :--- |
| **Site of Maturation & Selection** | Thymus | Bone marrow |
| **Fate of Self-Reactive Cells** | Eliminated before reaching maturity | Eliminated or altered before reaching maturity |
| **Primary Tolerance Mechanisms** | Apoptosis (clonal deletion / negative selection) | Apoptosis, Switching to new antigen receptors |
| **Result of Mechanism Failure** | Survival of self-reactive T cells causing autoimmune diseases | Survival of self-reactive B cells producing autoantibodies |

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
