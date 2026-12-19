---
status: pending
tags: []
subject: Pathology
topic: Peripheral Nerves And Skeletal Muscles
up: 1006
---

# Polymyositis

Polymyositis is a primarily autoimmune inflammatory disorder of the skeletal muscle. It clinically resembles [[Dermatomyositis]], but is distinctly characterized by the fact that the skin is completely spared and not involved. 

### Clinical Features
* Patients present with clinical signs that mimic Dermatomyositis, most notably presenting with proximal muscle weakness.
* There is a strict absence of [[Vitamin A#Cutaneous Lesions|cutaneous lesions]] or skin rashes, which is the primary clinical differentiator from Dermatomyositis.

### Immunopathology & Serology
* The pathogenesis is driven by a targeted, cell-mediated autoimmune response directed against the muscle fibers. 
* Laboratory workups frequently reveal the presence of **myositis-specific antibodies** in the patient's serum. These classically include:
  * **Anti-Jo-1 antibodies**: Autoantibodies directed against t-RNA histidyl synthetase.
  * **Anti-SRP antibodies**: Autoantibodies directed against the signal recognition protein.
  * **Anti-Mi-2 antibodies**.

### Histopathology (Muscle Biopsy)
* The definitive diagnosis is established via a muscle biopsy.
* **Pattern of Inflammation:** The hallmark finding is **endomysial inflammation**, meaning the inflammatory infiltrate surrounds individual muscle fibers deep within the muscle fascicle.
* **Cellular Infiltrate:** The inflammatory cells mediating the tissue damage are predominantly **CD8+ T cells**. 
* **Tissue Damage:** Microscopic examination reveals scattered necrotic muscle fibers interspersed with the inflammatory cells.

> [!warning] Diagram Alert
> Microscopic illustration comparing the deep endomysial CD8+ T cell infiltrate of polymyositis with the superficial perimysial CD4+ T cell infiltrate of dermatomyositis

### Comparative Pathology: Polymyositis vs. Dermatomyositis

| Feature | Polymyositis | Dermatomyositis |
| :--- | :--- | :--- |
| **Cutaneous Involvement** | Absent | Present |
| **Location of Inflammation** | Endomysial inflammation | Perimysial inflammation |
| **Primary Immune Cell** | CD8+ T cells | CD4+ T cells |
| **Associated Autoantibodies** | Anti-Jo-1, Anti-SRP, Anti-Mi-2 | Anti-Jo-1, Anti-SRP, Anti-Mi-2 |

### Mnemonics for Board Exams
*Use the **"Rule of 8"** to remember the inflammatory locations and T-cell types for the two major inflammatory myopathies:*
* **Polymyositis**: **1** word ("poly") $\rightarrow$ involves the inside layer (**Endomysium**) $\rightarrow$ mediated by **CD8+ T cells** ($1 \times 8 = 8$).
* **Dermatomyositis**: **2** words ("dermato" + "myositis") $\rightarrow$ involves the outside layer (**Perimysium**) $\rightarrow$ mediated by **CD4+ T cells** ($2 \times 4 = 8$).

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
