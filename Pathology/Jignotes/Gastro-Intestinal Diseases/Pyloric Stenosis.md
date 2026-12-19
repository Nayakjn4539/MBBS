---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 566
---

# Pyloric Stenosis

### Normal Anatomy and Physiology of the Pylorus
To understand pyloric stenosis, it is essential to first review the normal anatomy of the region.
*   **Location:** The stomach is anatomically divided into four parts: cardia, fundus, body, and the pyloric part.
*   **Subdivisions:** The pyloric part is further divided into the pyloric antrum and the pyloric canal. 
*   **Microscopy:** The region is lined by **mucus-secreting cells** and gastrin-secreting neuroendocrine cells (known as G cells).
*   **Function:** The pyloric sphincter is a muscular valve that completely demarcates the stomach from the [[Parts of GI System|duodenum]]. During normal digestion, ingested food is broken down mechanically and chemically to form a semi-digested liquid called chyme. Following the relaxation of the pyloric sphincter, this chyme safely passes into the duodenum.

### Classification of Pyloric Stenosis
Pyloric stenosis refers to the narrowing or obstruction of the pyloric sphincter, preventing the normal emptying of gastric contents. It is broadly classified into two major categories based on etiology:

| Feature | Infantile (Congenital) Pyloric Stenosis | Acquired Pyloric Stenosis |
| :--- | :--- | :--- |
| **Primary Defect** | Hypertrophy of the muscular layer | Cicatrisation and fibrous scar formation |
| **Layer Affected** | Circular layer of the muscularis | Full thickness (involving mucosa to muscularis due to deep ulcers) |
| **Underlying Cause** | Congenital/Developmental | Chronic [[peptic ulcer disease]] |

---

### 1. Infantile Pyloric Stenosis
This is the congenital or infantile form of the disease that presents early in life. 

*   **Pathology:** The hallmark of this condition is the pronounced **hypertrophy** of the smooth muscle in the pyloric region.
*   **Morphology:** Longitudinal and transverse sections of the affected stomach reveal a strikingly thickened and hypertrophied circular layer of the muscularis at the pyloric sphincter. This thick muscular ring physically narrows the pyloric canal, obstructing the gastric outlet.

> [!warning] Diagram Alert
> Longitudinal and transverse section of the stomach showing marked hypertrophy of the circular layer of the muscularis in the pyloric sphincter

### 2. Acquired Pyloric Stenosis
Acquired pyloric stenosis develops later in life, typically as a secondary complication of chronic inflammatory and destructive processes in the [[Right-Sided Heart Failure#Gastrointestinal Tract|gastrointestinal tract]].

*   **Etiology:** It most commonly occurs as a late complication of chronic [[peptic ulcers]]. 
*   **Pathogenesis:** While acute or subacute peptic ulcers usually heal without leaving a visible scar, the healing process of chronic, larger, and deeper ulcers involves significant tissue remodeling. The exuberant formation of a fibrous scar at or near the pylorus leads to tissue contraction and mechanical obstruction, directly resulting in pyloric stenosis. *(Note: If the healed ulcer is located slightly distally, it leads to duodenal stenosis instead)*.

> **Mnemonic for Complications of Chronic Peptic Ulcers:** 
> **H-O-P**
> *   **H**emorrhage (erosion of vessels)
> *   **O**bstruction (fibrous scarring leading to **pyloric stenosis**)
> *   **P**erforation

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
