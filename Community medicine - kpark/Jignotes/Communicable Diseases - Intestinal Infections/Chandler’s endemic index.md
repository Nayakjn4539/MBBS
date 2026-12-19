---
status: pending
tags: []
subject: Community medicine - kpark
topic: Communicable Diseases - Intestinal Infections
up: 62.1
---

### **Chandler's Endemic Index**

**Definition:** 
Chandler’s Endemic Index (or simply Chandler’s Index) is defined as the *average number of hookworm eggs per gram of feces* for an entire community. 

**Associated Disease:** 
It is the standard epidemiological marker used specifically to assess the burden of **Hookworm infection** (*Ancylostoma duodenale* and *Necator americanus*).

**Diagnostic Technique Employed:** 
The egg count per gram of feces is estimated in the field or laboratory utilizing the **Kato-Katz technique**.

---

### **Uses of Chandler's Index**
*   **Endemicity Assessment:** To gauge the severity of hookworm infection as a public health issue in a specific geographical region.
*   **Comparison:** To compare the baseline worm loads and infection intensity across different population groups.
*   **Evaluation & Monitoring:** To assess the degree of reduction in egg output after implementing mass drug administration (mass deworming) in a community.

---

### **Interpretation of Chandler's Index**

| Average No. of Eggs/gram of Feces | Public Health Interpretation |
| :--- | :--- |
| **< 200** | Not of much significance |
| **200 – 250** | Potential danger |
| **250 – 300** | Minor public health problem |
| **> 300** | Important (Major) public health problem |

**Mnemonic to remember the interpretation limits:**
Think of the character *Chandler* from the TV show *Friends* looking at a stool sample and sarcastically asking: *"Could there BE any more eggs?"*
Just remember the acronym **N. P. M. I.** (**N**o **P**roblem, **M**ajorly **I**mportant!)
*   **< 200:** **N**ot significant
*   **200–250:** **P**otential danger
*   **250–300:** **M**inor problem
*   **> 300:** **I**mportant problem

---

### **Clinical & Public Health Relevance**
*   **Direct Link to Anemia:** Hookworms feed on human blood, causing chronic blood loss. An index of >300 strongly correlates with a high prevalence of severe **iron-deficiency anemia**, hypoproteinemia, and impaired cognitive development among children in that community.
*   **Targeting Interventions:** A high Chandler's Index justifies the immediate deployment of community-wide sanitation measures (like sanitary latrines), education on wearing protective footwear, and mass chemotherapy (using Albendazole or Mebendazole).

> [!warning] Diagram Alert
> Flowchart demonstrating the Kato-Katz technique steps leading to the microscopic egg count and the ultimate calculation of Chandler's Index in a community setting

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
