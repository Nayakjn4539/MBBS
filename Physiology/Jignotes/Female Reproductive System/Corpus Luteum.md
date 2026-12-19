---
status: pending
tags: []
subject: Physiology
topic: Female Reproductive System
up: 1026
---

# Corpus Luteum

### Formation of the Corpus Luteum

The corpus luteum is a temporary, lipid-rich endocrine structure in the ovary that develops from the remnants of the [[Graafian follicle]] immediately following [[ovulation]].

**Stages of Development:**
1.  **Corpus hemorrhagicum:** After ovulation, the ruptured follicle fills with blood, forming the corpus hemorrhagicum. During this rupture, minor bleeding into the abdominal cavity may cause lower abdominal pain, a clinical sign known as Mittelschmerz.
2.  **Luteinization:** Under the influence of [[Luteinizing hormone]] ([[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]) from the anterior pituitary, the cavity fills with lipid-rich, yellow luteal cells. 

> [!warning] Diagram Alert
> Flowchart illustrating the transformation of a primordial follicle into a mature Graafian follicle, ovulation, formation of the corpus hemorrhagicum, corpus luteum, and eventually corpus albicans

---

### Secretory Functions of the Corpus Luteum

The primary role of the corpus luteum is the secretion of hormones vital for preparing and maintaining the endometrium for the potential implantation of a fertilized ovum. 

> **Mnemonic for Corpus Luteum Secretions:**
> Remember **PIER** to recall the hormones secreted by the yellow body:
> *   **P** - [[Progesterone]] (Major hormone, maintains the secretory phase of the endometrium)
> *   **I** - [[Inhibin]] (Suppresses [[Follicle-Stimulating Hormone|FSH]] release)
> *   **E** - [[Estrogen]] (Assists in endometrial proliferation and maintenance)
> *   **R** - [[Relaxin]] (Relaxes pelvic joints and decreases uterine contractility)

*   **Progesterone & Estrogen:** Secreted abundantly to thicken the endometrial glands and increase endometrial vascularity (coiled spiral arteries), shifting the [[uterus]] into the secretory phase of the [[menstrual cycle]].
*   **Inhibin:** Exerts negative feedback on the anterior pituitary to suppress the secretion of Follicle-stimulating hormone (FSH), preventing the development of new follicles during the luteal phase.
*   **Relaxin:** Decreases uterine contractility to facilitate a calm environment for implantation and softens the cervix.

---

### Fate of the Corpus Luteum 

The survival and function of the corpus luteum strictly depend on whether fertilization of the ovum occurs.

| Clinical Scenario | Subsequent Structural Changes | Functional Lifespan | Primary Tropic Hormone |
| :--- | :--- | :--- | :--- |
| **No Fertilization** | Undergoes luteal regression (luteolysis) to form the white, fibrous [[Corpus albicans]]. | Degenerates in 24-28 days. | Maintained by basal Luteinizing hormone (LH). |
| **Fertilization** | Enlarges to become the Corpus luteum of pregnancy. | Maintained until the placenta takes over endocrine function by 10-12 weeks. | Maintained by [[Human chorionic gonadotropin]] (hCG) secreted by the syncytiotrophoblast. |

#### 1. In the Absence of Fertilization (Menstruation)
*   If the ovum is not fertilized, the corpus luteum degenerates into the corpus albicans. 
*   This luteal regression causes a sharp decline in circulating estrogen and progesterone levels. 
*   The hormone withdrawal leads to the release of [[prostaglandins]] (specifically PGF2 alpha), which cause severe vasoconstriction of the spiral arteries, ischemia, and subsequent necrosis of the stratum functionale of the endometrium, resulting in menstrual bleeding.

#### 2. In the Event of Fertilization (Pregnancy)
*   If fertilization occurs, the developing embryo implants and its syncytiotrophoblast begins to secrete Human chorionic gonadotropin (hCG).
*   hCG rescues the corpus luteum from degeneration, stimulating it to continuously produce estrogen and progesterone.
*   This endocrine support is absolutely critical to maintain the pregnancy until the placenta is fully mature and capable of producing sufficient steroid hormones on its own (around 10-12 weeks of gestation).

---

### Applied Physiology / Clinical Significance

*   **Luteal Phase Defect (Luteal Deficiency):** A condition characterized by inadequate secretion of progesterone by the corpus luteum. Because the endometrium is not properly prepared or maintained, this can lead to recurrent early miscarriages or infertility. 
*   **Mittelschmerz:** The minor abdominal bleeding and pain accompanying follicular rupture and the formation of the corpus hemorrhagicum can mimic other acute abdominal conditions (like appendicitis) and serves as a clinical indicator of ovulation.
*   **Pregnancy Tests:** The fundamental basis of immunological and enzyme-linked pregnancy tests (like [[Enzyme-Linked Immunosorbent Assay|ELISA]]) relies on detecting the hCG hormone, the very hormone responsible for sustaining the corpus luteum.

---

```dataviewjs
const current = dv.current();

// 1. TEMPLATE PROTECTION
if (current.file.folder.toLowerCase().includes("template")) {
    dv.paragraph("❄️ *Template View: Navigation disabled.*");
} else {
    const upValue = parseFloat(current.up);

    // 2. CHECK FOR VALID NUMBER
    if (!isNaN(upValue)) {
        
        // 3. GET SUBJECT FOLDER
        const subjectFolder = current.file.folder.split("/")[0];

        // 4. FETCH AND SORT NOTES
        const series = dv.pages(`"${subjectFolder}"`)
            .where(p => p.up !== undefined && !isNaN(parseFloat(p.up)))
            .sort(p => parseFloat(p.up), 'asc');

        // 5. FIND NEIGHBORS
        const currentIndex = series.findIndex(p => p.file.path === current.file.path);

        const prevPage = currentIndex > 0 ? series[currentIndex - 1] : null;
        const nextPage = currentIndex < series.length - 1 ? series[currentIndex + 1] : null;

        // 6. RENDER CLICKABLE LINKS (Pure Markdown)
        let nav = "---\n**";
        
        if (prevPage) {
            nav += `← [[${prevPage.file.path}|${prevPage.up}. ${prevPage.file.name}]]`;
        } else {
            nav += `⏺ Start of Subject`;
        }

        // Add spacing and a divider between the links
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
