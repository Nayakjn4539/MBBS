---
status: pending
tags: []
subject: Physiology
topic: Female Reproductive System
up: 1020
---

# Functional Anatomy of Female Reproductive Tract

### **Functional Organization of the Female Reproductive System**

The female reproductive system is functionally and anatomically divided into the internal genitalia, external genitalia, and accessory sex organs. These structures work in a highly coordinated manner to facilitate [[oogenesis]], copulation, [[fertilization]], fetal development, and [[Physiology of Lactation|lactation]].

> [!warning] Diagram Alert
> Schematic diagram of the female reproductive tract showing the ovaries, fallopian tubes, uterus, cervix, vagina, and supporting ligaments

---

### **1. Internal Genitalia**

#### **A. [[Ovaries]] (Female Gonads)**
The ovaries are paired, almond-shaped organs located in the pelvic cavity. 
*   **Functions:** 
    *   **Gametogenesis:** Sequential development of the ovarian follicle leading to the release of a mature ovum.
    *   **[[Steroidogenesis]]:** Secretion of [[estrogen]] (from [[granulosa cells]] and [[theca cells]]), [[progesterone]] (from the [[corpus luteum]]), [[inhibin]], and [[relaxin]].
*   **Functional Structures:**
    *   **Ovarian Follicles:** Range from primordial to mature Graafian follicles.
    *   **Corpus Luteum:** Formed from the ruptured follicle post-ovulation; essential for maintaining early pregnancy by secreting progesterone.
    *   **[[Corpus Albicans]]:** Degenerated fibrous remnant of the corpus luteum if fertilization does not occur.

#### **B. [[Fallopian Tubes]] (Uterine Tubes / Oviducts)**
Paired muscular tubes extending from the ovaries to the uterus.
*   **Anatomical Segments:**
    1.  **Infundibulum:** Funnel-shaped distal end containing finger-like projections called **fimbriae** that sweep the ovulated ovum into the tube.
    2.  **Ampulla:** The widest and longest portion; the most common site of fertilization.
    3.  **Isthmus:** The narrow, medial segment connecting to the uterus.
*   **Functions:** Captures the ovum, serves as the site for capacitation and [[acrosomal reaction]], and transports the zygote to the uterus via ciliary action and peristaltic contractions.

> **Mnemonic for Fallopian Tube Parts (Lateral to Medial):**
> **I** **A**m **I**n **U**tero 
> **I**nfundibulum â†’ **A**mpulla â†’ **I**sthmus â†’ **U**terine (Intramural) part

#### **C. [[Uterus]] (Womb)**
A thick-walled, pear-shaped muscular organ responsible for housing and nourishing the developing fetus.
*   **Anatomical Parts:**
    *   **Fundus:** Dome-shaped superior portion.
    *   **Corpus (Body):** The main central region where [[implantation]] of the [[blastocyst]] normally occurs.
    *   **Cervix:** The narrow inferior neck projecting into the vagina; secretes alkaline, elastic cervical mucus which undergoes changes during the [[menstrual cycle]] (e.g., [[spinnbarkeit]] formation).
*   **Histological Layers:**
    1.  **Perimetrium:** Outer serous layer.
    2.  **Myometrium:** Thick middle layer of smooth muscle; undergoes hypertrophy and hyperplasia during pregnancy and vigorous contractions during [[parturition]] (stimulated by [[oxytocin]] and [[prostaglandins]]).
    3.  **Endometrium:** Inner mucosal lining divided into two sublayers:
        *   *Stratum basale:* Deep basal 1/3rd layer supplied by basilar arteries; remains intact to regenerate the shed tissue.
        *   *Stratum functionale:* Superficial 2/3rd layer supplied by spiral arteries; undergoes cyclic proliferation, secretion, and shedding (bleeding) during the menstrual cycle.

#### **D. [[Vagina]]**
A fibromuscular canal extending from the cervix to the vaginal introitus (exterior).
*   **Functions:** Serves as the receptacle for sperm during copulation, acts as the birth canal during parturition, and provides a conduit for menstrual fluid.
*   **Characteristics:** Under the influence of estrogen, the vaginal epithelium undergoes cornification. The acidic environment protects against infections.

---

### **2. External Genitalia ([[Vulva]])**

The external female genitalia act as protective structures and play a role in sexual arousal.
*   **Mons Pubis:** Fatty tissue pad covering the pubic symphysis.
*   **Labia Majora:** Outer, hair-bearing skin folds (homologous to the male scrotum).
*   **Labia Minora:** Inner, hairless mucosal folds surrounding the vaginal and urethral openings.
*   **Clitoris:** Highly sensitive erectile tissue located at the anterior junction of the labia minora (homologous to the male glans penis).
*   **Vaginal Introitus:** The external opening of the vagina.

---

### **3. Accessory Sex Organs: Mammary Glands (Breasts)**

The breasts undergo cyclic changes and significant development during pregnancy to prepare for lactation.
*   **Structural Components:** Composed of a mass of fibrofatty tissue interspersed with a network of ducts and [[alveoli]].
*   **Ductal System:** Alveoli converge into sac-like glands, forming ducts that ultimately converge at the nipple.
*   **Myoepithelial cells:** Surround the alveoli and ducts; contract in response to oxytocin to cause milk ejection ([[galactokinesis]]).
*   **Functional Control:**
    *   *Estrogen* stimulates ductal growth and proliferation.
    *   *Progesterone* stimulates alveolar and lobular growth.
    *   *[[Prolactin]]* initiates and maintains milk synthesis ([[lactogenesis]] and [[galactopoiesis]]).

---

### **Summary of Functional Anatomy & Hormonal Targets**

| Organ/Structure | Primary Function | Key Hormonal Influences |
| :--- | :--- | :--- |
| **Ovaries** | Gametogenesis, synthesis of sex steroids | [[Follicle-Stimulating Hormone\|FSH]] (follicle growth), [[Luteinizing Hormone\|LH]] (ovulation, corpus luteum) |
| **Fallopian Tubes** | Transport of ovum/sperm, site of fertilization | Estrogen (increases ciliary activity) |
| **Uterine Endometrium** | Site for blastocyst implantation | Estrogen (proliferation), Progesterone (secretory changes) |
| **Uterine Myometrium** | Expulsion of fetus (parturition) | Oxytocin (contraction), Relaxin (decreases contractility during pregnancy) |
| **Cervix** | Sperm transport, retains fetus | Estrogen (thin/alkaline mucus), Progesterone (thick mucus) |
| **Mammary Glands** | Lactation (milk production and ejection) | Prolactin (synthesis), Oxytocin (ejection) |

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
