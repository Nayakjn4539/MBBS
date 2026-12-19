---
status: pending
tags: []
subject: Physiology
topic: Pregnancy
up: 1066
---

# Placenta Functions

### [[Placenta Functions|Placenta]]

The placenta is a temporary membranous vascular organ that develops in females during pregnancy. It acts as the primary interface between the maternal and fetal circulations, facilitating life-sustaining functions for the developing fetus.

> [!warning] Diagram Alert
> Anatomical structure of the placenta showing the maternal sinuses, fetal chorionic villi, umbilical arteries, and umbilical vein

#### **Mnemonic for Placental Functions**
Remember **R E N I E** to recall the 5 major functions of the placenta:
*   **R**espiratory
*   **E**xcretory
*   **N**utritive
*   **I**mmunological
*   **E**ndocrine

---

### **1. Respiratory Function**
Because the fetal lungs are non-functioning during intrauterine life, the placenta acts as the respiratory organ for the fetus. 
*   **Mechanism:** Gas exchange occurs via simple diffusion driven by a pressure gradient. The $PO_2$ of maternal blood in the placenta is approximately $50$ mmHg, while fetal blood is around $30$ mmHg, allowing sufficient oxygen to cross over.
*   **Double Bohr Effect:** This is a crucial physiological mechanism that enhances oxygen transfer:
    1.  Fetal blood entering the placenta carries a large amount of $CO_2$.
    2.  This $CO_2$ diffuses into the maternal blood.
    3.  As $CO_2$ leaves, the fetal blood becomes more alkaline, shifting the oxygen dissociation curve to the left and *increasing* its affinity for $O_2$.
    4.  Simultaneously, the maternal blood receives the $CO_2$ and becomes more acidic, shifting its oxygen dissociation curve to the right, *releasing* more $O_2$.

> [!warning] Diagram Alert
> Flowchart illustrating the Double Bohr Effect mechanism between maternal and fetal blood in the placenta

### **2. Excretory Function**
The fetus produces metabolic end products that must be eliminated to prevent toxicity.
*   Waste products such as urea and [[Uric Acid Synthesis Inhibitors|uric acid]] diffuse from the fetal blood into the maternal blood across the placental barrier.
*   The maternal kidneys subsequently excrete these wastes.

### **3. Nutritive Function**
The placenta is responsible for delivering all essential substrates required for the rapid growth and development of the fetus.
*   Substances such as [[Normal maintenance fluid and electrolyte requirements|electrolytes]], [[glucose]], [[free fatty acids]] (FFAs), [[amino acids]], and essential [[Functional Organization Of The Human Body And Control Of Internal Environment\|hormones]] diffuse from the mother's blood into the fetal circulation.

### **4. Immunological Function**
The fetus contains paternally derived antigens that are foreign to the mother's body.
*   The placenta serves as an immune barrier, preventing the maternal immune system from attacking the fetus.
*   It accomplishes this, in part, by destroying maternal [[T lymphocytes]] that attempt to cross into the fetal compartment.

### **5. Endocrine Function**
The placenta serves as a massive endocrine gland, secreting a wide array of protein and steroid hormones necessary to maintain pregnancy, support fetal growth, and prepare the mother for [[parturition]] and [[Physiology of Lactation|lactation]].

#### **Major Placental Hormones and Their Actions**

| Hormone | Key Physiological Actions |
| :--- | :--- |
| **[[Human Chorionic Gonadotropin]] (hCG)** | • Peaks at $10-12$ weeks of gestation.<br>• Maintains the [[corpus luteum]] to ensure continued secretion of [[progesterone]] and [[estrogen]] until the placenta takes over.<br>• Stimulates the [[Leydig cells]] in male fetuses to secrete [[testosterone]], promoting male sex organ development.<br>• Basis for immunological and biological pregnancy tests. |
| **Estrogen** | • Promotes enlargement of the [[uterus]], breasts, and female external genitalia.<br>• Enhances growth of the duct system of the breasts.<br>• Relaxes pelvic ligaments to facilitate passage of the fetus during labor. |
| **Progesterone** | • Essential for the development of decidual cells in the endometrium for embryo nutrition.<br>• Decreases uterine contractions, preventing premature expulsion of the fetus.<br>• Prepares breasts for lactation by promoting alveolar/lobular growth. |
| **[[Human Chorionic Somatomammotropin]] (hCS)** <br>*(also known as Human Placental Lactogen)* | • Induces enlargement of mammary glands and prepares them for lactation.<br>• Promotes anabolism of proteins for fetal growth.<br>• Reduces peripheral utilization of glucose in the mother, ensuring a steady supply of glucose for the growing fetus.<br>• Mobilizes free fatty acids from maternal adipose tissue for alternative maternal energy. |
| **[[Relaxin]]** | • Relaxes the pubic symphysis and other pelvic joints, softening and dilating the cervix to facilitate delivery.<br>• Decreases uterine contractility. |

*Other hormones secreted by the placenta include Proopiomelanocortin (POMC), [[Prolactin]], [[Corticotropin-releasing hormone]] (CRH), [[Adrenocorticotropic hormone]] (ACTH), Beta-endorphin, and Dynorphin.*

---

### **The [[Fetoplacental Unit]]**
In later pregnancy (by the 12th week), the fetus and the placenta must interact collaboratively to synthesize essential steroid hormones, forming the **fetoplacental unit** for [[steroidogenesis]].
1.  **Placental Role:** The placenta synthesizes pregnenolone and progesterone from maternal [[cholesterol]].
2.  **Fetal Adrenal Role:** Some of this progesterone enters the fetal circulation and acts as a substrate for the fetal [[Adrenal Glands - Anatomy and Physiology|adrenal glands]] to form [[cortisol]] and corticosterone.
3.  **Estrogen Synthesis:** The fetal liver and fetal adrenals synthesize dehydroepiandrosterone sulfate (DHEAS) and 16-hydroxydehydroepiandrosterone sulfate (16-OHDHEAS). These precursors are transported back to the placenta to be converted into [[Cholesterol to steroid hormones|estradiol]] and estriol. Maternal urinary estriol excretion can be monitored as an index of fetal health and viability.

> [!warning] Diagram Alert
> Flowchart demonstrating the metabolic interactions and substrate exchange between the maternal blood, placenta, and fetal liver/adrenals in the Fetoplacental Unit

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
