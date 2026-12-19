---
status: pending
tags: []
subject: Pathology
topic: Gastro-Intestinal Diseases
up: 604
---

# Whipple disease

### Aetiology & Pathogenesis
**Whipple disease** is a rare, systemic infectious condition caused by the Gram-positive bacterium **Tropheryma whipplei** (formerly *Tropheryma whippelii*). 

The pathophysiology is primarily driven by the accumulation of organism-laden macrophages:
* **Macrophage Infiltration:** The host immune system fails to fully clear the bacteria, leading to the massive accumulation of **foamy macrophages** (histiocytes) packed with partially destroyed organisms in their **macrophage lysosomes**. 
* **Site of Action:** These cells predominantly crowd the **lamina propria** of the **small bowel**.
* **Mechanism of Malabsorption:** The dense infiltrate of macrophages physically compresses the **lacteals** (intestinal lymphatic capillaries). This **lymphatic obstruction** prevents the transport of **[[chylomicrons]]** from the **[[Absorption of Carbohydrates|enterocytes]]** into the lymphatic system, resulting in severe **[[Bile Salts|fat malabsorption]]** and **[[Bile Salts\|steatorrhea]]**.

### Clinical Features
The disease typically affects older individuals and presents with both gastrointestinal and systemic manifestations due to the wide dissemination of the infected macrophages.

* **Gastrointestinal:** Profound weight loss, chronic diarrhea, and **steatorrhea** (bulky, frothy, foul-smelling stools).
* **Systemic/Extraintestinal:**
  * **Skin:** **Hyperpigmentation** of the skin. 
  * **Systemic triad Mnemonic: CAN**
    * **C** = **CNS involvement** (manifesting classically as **[[cerebellar ataxia]]**) & **Cardiac manifestations** (such as **[[pericarditis]]** and **[[Infective Endocarditis|endocarditis]]**).
    * **A** = **Arthralgia** (joint pain is often the first and most prominent presenting symptom).
    * **N** = **Nodes** (generalized **lymphadenopathy**).

### Histopathology & Diagnosis
Diagnosis is definitively made via endoscopic biopsy of the affected **small intestine** mucosa. 

* **Microscopy:** 
  * **Blunting of villi** (villous atrophy).
  * The **lamina propria** is expanded and densely packed with large **foamy macrophages**.
* **Special Stains:** 
  * The intracellular organisms within the macrophages are strongly **Periodic acid-Schiff** (**PAS**) positive. 
  * The staining is **diastase resistant**, which is a high-yield exam differentiator. 

> [!warning] Diagram Alert
> microscopic view of small bowel mucosa showing blunted villi and lamina propria distended with PAS-positive foamy macrophages compressing lacteals

### High-Yield Summary Table

| Feature | Characteristic |
| :--- | :--- |
| **Causative Organism** | *Tropheryma whipplei* (Gram-positive bacillus) |
| **Pathologic Hallmark** | *Foamy macrophages* distending the *lamina propria* |
| **Mechanism of Disease** | *Lymphatic obstruction* blocking *chylomicrons* transport |
| **Key Symptoms** | *Steatorrhea*, *arthralgia*, *CNS involvement*, *lymphadenopathy* |
| **Diagnostic Stain** | *PAS positive* and *diastase resistant* |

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
