---
status: pending
tags: []
subject: Forensic Medicine
topic: Identification
up: 29
---

# x- Ray based Age Estimation from Orthopantomogram

### **Introduction to OPG in Forensics**

An **Orthopantomogram (OPG)** is a panoramic scanning dental X-ray of the upper and lower jaw. It provides a two-dimensional view of a half-circle from ear to ear. In forensic medicine, it is a non-invasive, accessible, and highly reliable tool for **age estimation**, particularly in children, adolescents, and young adults (up to 25 years).

### **Principle of Age Estimation via OPG**

Age estimation using OPG relies on two primary biological phenomena:
1.  **Eruption sequence:** The time at which the tooth penetrates the alveolar bone (visible on X-ray before it pierces the gum).
2.  **Mineralization (Calcification):** The degree of development of the tooth germ, from the first appearance of cusp tips to the closure of the root apex.

> **Note:** Mineralization is a more reliable indicator than eruption because eruption can be delayed by local factors (lack of space, infection, nutritional status), whereas calcification is genetically more stable.

### **Stages of Dental Development on OPG**

Radiological age estimation follows the progression of tooth formation. The most commonly used staging system is **Demirjian's Method** (dividing development into 8 stages, A to H).

**General Sequence of Calcification:**
1.  **Cusp Formation:** First sign of mineralization; radiopaque points appear.
2.  **Crown Completion:** The enamel of the crown is fully formed.
3.  **Root Formation:** The root length increases.
4.  **Apex Closure:** The apical foramen of the root closes.

> [!warning] Diagram Alert
> Flowchart showing stages of tooth development from Cusp calcification -> Crown completion -> Root formation -> Apical closure

### **Age Estimation Markers by Age Group**

#### **1. Intra-uterine and Neonatal Period**
*   **5th Month IU:** Calcification of deciduous (milk) teeth begins.
*   **At Birth:**
    *   Calcification of the **First Permanent Molar ($M_1$)** may be visible (radiopaque crypt).
    *   The **Neonatal Line** forms (though this is a histological finding, its position indicates metabolic disturbance at birth).

#### **2. Childhood (Mixed Dentition)**
*   **3 Years:** Roots of all deciduous teeth are complete; roots of permanent incisors and $M_1$ begin to form.
*   **6 Years:** Eruption of the **First Molar** (6-year molar).
*   **9-10 Years:** Calcification of the **Third Molar ($M_3$ or Wisdom Tooth)** typically begins. The crypt becomes visible on X-ray.

#### **3. Adolescence (12–18 Years)**
This is the most critical period for OPG analysis.
*   **12 Years:** Eruption of **Second Molar ($M_2$)**.
*   **14 Years:** Roots of all permanent teeth (except $M_3$) are complete.
*   **16-25 Years:** Eruption of **Third Molar ($M_3$)**.

#### **4. Adults (>25 Years)**
Once all permanent teeth have erupted and roots are closed, age estimation becomes difficult and less precise on OPG. We rely on **regressive changes** (part of Gustafson's Method criteria visible on X-ray):
*   **Secondary Dentin Deposition:** The pulp chamber and root canal become narrower with age (pulp recession).
*   **Periodontosis (Gum Recession):** Alveolar bone resorption and lowering of the gum line.
*   **Root Resorption:** Blunting of the root apex (older age).
*   **Root Transparency:** (Best seen in ground sections, not OPG).

### **Chronology of Permanent Tooth Eruption**

Use this table to estimate age based on which teeth are visible on the OPG.

| Tooth     | Tooth Name      | Eruption Age (Years) | Root Completion (Years) |
| :-------- | :-------------- | :------------------- | :---------------------- |
| **$M_1$** | First Molar     | 6–7                  | 9–10                    |
| **$I_1$** | Central Incisor | 6–8                  | 10                      |
| **$I_2$** | Lateral Incisor | 7–9                  | 11                      |
| **$P_1$** | First Premolar  | 9–11                 | 12–13                   |
| **$C$**   | Canine          | 11–12                | 13–15                   |
| **$P_2$** | Second Premolar | 10–12                | 12–14                   |
| **$M_2$** | Second Molar    | 12–14                | 14–16                   |
| **$M_3$** | Third Molar     | 17–25                | 18–25                   |

### **The Third Molar ($M_3$) and the "Age of 18"**

The **Third Molar** is the key medicolegal determinant for establishing if an individual is a major ($\ge 18 \text{ years}$).

*   **Crypt visible:** ~9–10 years.
*   **Crown calcification complete:** ~13–15 years.
*   **Root formation starts:** ~15 years.
*   **Eruption:** 17–21 years (highly variable).
*   **Root completion:** 21–25 years.

**Mnemonic for Eruption Sequence:**
**M**ama **I**s **I**n **P**ain, **P**apa **C**an **M**ake **M**edicine
*   **M**1 (6 yr)
*   **I**1 (7 yr)
*   **I**2 (8 yr)
*   **P**1 (9 yr)
*   **P**2 (10 yr)
*   **C** (11 yr)
*   **M**2 (12 yr)
*   **M**3 (17-21 yr)

### **Medicolegal Aspects**

1.  **Criminal Responsibility:** Establishing if a juvenile suspect is above or below the age of criminal responsibility (varies by country, e.g., 7, 12, or 18 years).
2.  **Consent:** Determining valid consent for sexual intercourse or marriage.
3.  **Identification:**
    *   **Mass Disasters:** OPGs are durable evidence. Comparing postmortem OPG with antemortem dental records is a primary method of identification.
    *   **Unknown Skeletal Remains:** Estimating age when only the skull/mandible is found.
4.  **Asylum/Immigration:** Estimating age in refugees lacking documentation.

### **Advantages vs. Disadvantages of OPG**

| Advantages | Disadvantages |
| :--- | :--- |
| **Non-invasive:** No need for extraction or dissection. | **Variability:** Dietary, nutritional, and genetic factors affect eruption. |
| **Comprehensive:** Shows all teeth, bone structure, and sinuses in one view. | **Third Molar Unreliability:** $M_3$ is often congenitally missing, impacted, or malformed. |
| **Storage:** Can be stored digitally or as film for court evidence. | **Adult Inaccuracy:** After 25 years, the precision drops significantly (+/- 5 to 7 years error). |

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
