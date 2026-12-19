---
status: pending
tags: []
subject: Pathology
topic: The Female Genital Tract
up: 785
---

# Pelvic Inflammatory Disease

### **Pelvic Inflammatory Disease (PID) and [[Salpingitis]]**

**Pelvic Inflammatory Disease** (PID) encompasses a spectrum of inflammatory disorders of the female upper genital tract, with **salpingitis** (inflammation of the **[[fallopian tubes]]**) being a major defining component. 

#### **Aetiology and Causative Organisms**
Acute infections leading to **salpingitis** can be triggered by a diverse range of microorganisms. The most common causative agents include:
* **Bacterial Pathogens:**
  * Gram-positive cocci, particularly **gonococci**, **staphylococci**, **streptococci**, and **Streptococcus Pneumoniae**.
  * Other bacteria such as *[[Escherichia coli]]* and *[[Pseudomonas aeruginosa]]*.
  * Higher bacteria like *Actinomyces*.
* **Other Agents:** Less commonly, the inflammation can be caused by certain fungi (e.g., *Coccidioides immitis*), spirochetes, viruses, rickettsiae, and various parasites.

#### **Special Variant: Tuberculous Salpingitis**
* **Pathogenesis:** Occurs when *[[Mycobacterium tuberculosis]]* targets and infects the **fallopian tubes**.
* **Complications:** The caseating material from the infected tubes can spread directly into adjacent anatomical spaces. The most significant complication is the extension of this infection into the peritoneal cavity, resulting in severe **tuberculous peritonitis**.

*(Note: The provided material offers limited comprehensive details regarding the gross morphology, specific microscopic features, and long-term sequelae of PID; independent verification from other medical literature is advised for complete exam preparation).*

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
