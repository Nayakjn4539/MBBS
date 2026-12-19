---
status: pending
tags: []
subject: Physiology
topic: Puberty
up: 1000
---

# Delayed Puberty

### Delayed Puberty: Diagnostic Criteria

The normal variation in the age at which adolescent changes occur is extremely wide. Therefore, puberty is strictly defined as pathologically delayed only when the following milestones are missed:
*   **In Females:** Failure of [[menarche]] (the first menstrual period) to occur by the age of 17.
*   **In Males:** Failure of testicular development to occur by the age of 20.

### Etiology and Classification of Delayed Puberty

Delayed or absent puberty can stem from defects at various levels of the Hypothalamo-Pituitary-Gonadal axis, or it can simply be a normal physiological variant.

| Category | Specific Condition | Pathophysiology & Features |
| :--- | :--- | :--- |
| **Hypothalamic Defect** | [[Kallmann syndrome]] (Hypogonadotropic hypogonadism) | Congenital failure of GnRH neurons to migrate from the nose to the [[Adrenal Gland\|hypothalamus]] via olfactory nerves. Leads to decreased circulating [[gonadotropins]], absent pubertal maturation, and is classically associated with [[anosmia]] (loss of smell) or hyposmia. |
| **Pituitary Defect** | Panhypopituitarism | Global failure of anterior pituitary hormones. Causes failure of sexual maturation associated with profound dwarfing and other endocrine abnormalities. Patients retain juvenile features well into adulthood. |
| **Primary Gonadal Defect** | Gonadal dysgenesis (e.g., [[Turner syndrome]]) | Chromosomal abnormality (45, XO pattern). The gonads are rudimentary or completely absent. Presents with short stature (dwarfing), webbed neck, no sexual maturation at puberty, and [[primary amenorrhea]]. |
| **Receptor Defect** | [[Testicular feminization syndrome]] | Genetic males (XY) whose tissues are completely insensitive to androgens. The fetus develops immature seminiferous tubules but appears externally female. Presents at pubertal age with primary amenorrhea and scanty pubic/axillary hair. |
| **Normal Variant** | Constitutional delay | Puberty is delayed despite the presence of normal gonads and an otherwise intact endocrine system. |

> [!warning] Diagram Alert
> Flowchart showing the Hypothalamo-Pituitary-Gonadal axis and pinpointing the exact sites of defects causing delayed puberty (Hypothalamus, Anterior Pituitary, and Gonads)

***

### Clinical Manifestations in Males: Eunuchoidism

When Leydig cell endocrine function is deficient dating from childhood, the resulting clinical picture in males is known as eunuchoidism. 

**Key Clinical Features:**
*   **Stature:** Individuals are characteristically tall. Because sex steroids are required for [[epiphyseal closure]], the epiphyses remain open and bone growth continues past the normal age of puberty.
*   **Body Configuration:** They possess narrow shoulders and small muscles, resembling an adult female body configuration.
*   **Genitalia & Voice:** The external genitalia remain small. Because the larynx does not undergo testosterone-dependent growth, the voice remains high-pitched.
*   **Hair Distribution:** Pubic hair and axillary hair are present due to normal adrenocortical androgen secretion, but it is sparse. The pubic hair follows the female pattern (*triangle with the base up*) rather than the normal male escutcheon (*triangle with the base down*).

### Clinical Manifestations in Females: Primary Amenorrhea

In females, delayed puberty primarily manifests as primary amenorrhea, defined as a condition where menstruation has never occurred.

**Key Clinical Features:**
*   **Ovarian Inactivity:** Primordial follicles remain completely inactive through the usual pubertal age limit (11-15 years).
*   **Hormonal Profile:** Before puberty, low levels of [[inhibin]] and gonadotropins lead to an absence of ovulation and menstruation. 
*   **Physical Signs:** Lack of secondary sexual characteristics (e.g., failure of breast development or *thelarche*). Depending on the cause, features like a webbed neck and short metacarpals may be visible if the delay is driven by Turner syndrome.

***

**Mnemonic to remember the major causes of Delayed Puberty:**
**"P-G-C-K"** (*Please Get Checking Kids*)
*   **P**anhypopituitarism
*   **G**onadal dysgenesis (e.g., Turner syndrome)
*   **C**onstitutional delay
*   **K**allmann syndrome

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
