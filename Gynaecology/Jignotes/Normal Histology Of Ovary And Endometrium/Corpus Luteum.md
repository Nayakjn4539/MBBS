---
status: pending
tags: []
subject: Gynaecology
topic: Normal Histology Of Ovary And Endometrium
up: 18
---

### **The Corpus Luteum**

The **Corpus Luteum** (Latin for "Yellow Body") is a transient, dynamic endocrine gland formed within the **ovary** after ovulation. It plays a critical role in the regulation of the menstrual cycle and the maintenance of early **pregnancy**.

> [!warning] Diagram Alert
> Histology of the Corpus Luteum showing folded granulosa lutein layer, peripheral theca lutein layer, and central blood clot/fibrin

### **1. Formation and Development (Luteinization)**

Following the rupture of the **[[Graafian follicle]]** and the release of the oocyte (ovulation), the remaining follicular structure undergoes a dramatic transformation known as **luteinization**.

*   **Collapse:** The follicular wall collapses and becomes folded.
*   **Vascularization:** Capillaries from the theca interna invade the avascular granulosa layer.
*   **Hemorrhage:** There is often a small amount of bleeding into the central cavity, initially forming the **Corpus Hemorrhicum**.
*   **Pigmentation:** The cells accumulate lipids and a yellow pigment (carotene), giving the structure its characteristic yellowish-orange color on cut section.

### **2. Microscopic Structure (Histology)**

The histology of the corpus luteum is characterized by the transformation of follicular cells into **lutein cells**. This process is driven primarily by **[[Luteinizing Hormone#Luteinizing Hormone|Luteinizing Hormone]]** (LH).

#### **A. Granulosa Lutein Cells**
These are derived from the **[[granulosa cells]]** of the follicle.
*   **Location:** They constitute the majority of the gland and occupy the central region.
*   **Appearance:** They are large (hypertrophied), polyhedral cells with a pale, eosinophilic cytoplasm.
*   **Content:** The cytoplasm is rich in lipid droplets (for steroid synthesis), smooth endoplasmic reticulum, and mitochondria.
*   **Function:** They are the primary source of **[[progesterone]]**.

#### **B. Theca Lutein Cells**
These are derived from the **theca interna** layer.
*   **Location:** They are situated peripherally (along the outer border) and in the septa that penetrate the granulosa layer.
*   **Appearance:** They are smaller and stain more darkly compared to granulosa lutein cells.
*   **Function:** They secrete **[[androgens]]** and **[[estrogen]]** (specifically 17-beta estradiol).

#### **C. Vascular Stroma**
*   A rich network of capillaries surrounds the individual lutein cells, making the corpus luteum one of the most highly vascularized organs in the body to facilitate hormone transport.

### **3. Comparison of Lutein Cells**

| Feature | Granulosa Lutein Cells | Theca Lutein Cells |
| :--- | :--- | :--- |
| **Origin** | Granulosa layer of follicle | Theca Interna layer |
| **Size** | Large (Hypertrophied) | Small |
| **Location** | Central/Bulk of the gland | Peripheral/Septa |
| **Staining** | Pale/Foamy (Lipid-rich) | Darker |
| **Primary Product** | **Progesterone** | **Estrogen** / Androgens |

### **4. Functions of the Corpus Luteum**

The primary function is the production of steroid hormones to prepare the **endometrium** for implantation.

1.  **Progesterone Secretion:**
    *   This is the dominant hormone of the luteal phase.
    *   It induces secretory changes in the endometrium (making it receptive).
    *   It suppresses uterine contractions to maintain pregnancy.
2.  **Estrogen Secretion:** Produced in smaller amounts to support the endometrium.
3.  **Inhibin A Secretion:** Suppresses **[[Follicle-Stimulating Hormone|FSH]]** secretion from the pituitary to prevent new follicle recruitment during the luteal phase.

### **5. Fate of the Corpus Luteum**

The lifespan of the corpus luteum depends on whether fertilization occurs.

#### **A. In the Absence of Fertilization (Corpus Luteum of Menstruation)**
*   **Lifespan:** It has a fixed lifespan of approximately 12-14 days.
*   **Luteolysis:** In the absence of **beta-hCG**, LH levels fall, causing the gland to degenerate.
*   **Hormone Drop:** Progesterone and estrogen levels plummet, leading to the shedding of the endometrium (**[[menstruation]]**).
*   **Scar Formation:** The degenerated cells are replaced by fibrous connective tissue, forming a white scar called the **[[Corpus Albicans]]**.

#### **B. In the Presence of Fertilization (Corpus Luteum of Pregnancy)**
*   **Rescue:** The **syncytiotrophoblast** of the implanting embryo secretes **hCG** (human chorionic gonadotropin).
*   **Maintenance:** hCG is structurally similar to LH and maintains the corpus luteum.
*   **Duration:** It continues to function and grow for the first 8-10 weeks of pregnancy until the **placenta** takes over progesterone production.

### **6. Clinical Correlates**

*   **Corpus Luteum Cyst**:
    *   Sometimes the corpus luteum does not regress or fills excessively with fluid/blood.
    *   **Features:** Usually 3-10 cm in size. Grossly pink/hemorrhagic; cut section is yellowish-orange.
    *   **Symptoms:** Dull unilateral pelvic pain, delayed menses. Rupture can cause hemoperitoneum, mimicking a ruptured **[[ectopic pregnancy]]**.
*   **Luteal Phase Defect:** Inadequate progesterone production leads to implantation failure or early miscarriage.
*   **Effect of OCPs:** In women taking hormonal contraceptives, ovarian function remains quiescent with no evidence of a corpus luteum (due to anovulation).

---
### **Mnemonic for Cell Types**

**"G**ranulosa is **G**rand (Large) and produces **P**rogesterone."
**"T**heca is **T**iny (Small) and produces **E**strogen."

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
