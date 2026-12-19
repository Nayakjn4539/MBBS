---
status: pending
tags: []
subject: Pathology
topic: Kidney
up: 730
---

# Angiomyolipoma

### **Angiomyolipoma of the Kidney**

Angiomyolipoma is a benign renal hamartoma composed of a variable mixture of mature, differentiated tissue elements. 

#### **Histological Composition**
The tumor is composed of three distinct tissue components:
*   **[[Blood vessels]]** (Angio)
*   **Smooth muscle** (Myo)
*   **Fat** / Adipose tissue (Lipoma)

#### **Clinical Associations**
*   **[[Tuberous sclerosis]]**: Angiomyolipoma is frequently associated with this condition. 
    *   Tuberous sclerosis is a multisystem disease characterized by skin lesions, CNS involvement, and renal involvement.
    *   When occurring in patients with tuberous sclerosis, angiomyolipomas are frequently *bilateral*. 

#### **Mnemonic**
To easily remember the histological components of the tumor, simply break down the name itself:
*   **ANGIO** = Blood vessels
*   **MYO** = Smooth muscle
*   **LIPOMA** = Fat

> [!warning] Diagram Alert
> Histopathological slide of an angiomyolipoma demonstrating the classic triad of mature adipose tissue, thick-walled blood vessels, and intersecting bundles of smooth muscle cells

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
