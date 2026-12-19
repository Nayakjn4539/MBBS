---
status: pending
tags: []
subject: Pediatrics
topic: Endocrine And Metabolic Disorders
up: 406
---

# Micropenis

### Definition and Core Concepts

Micropenis is clinically defined as a penis whose length in the fully stretched position is less than 2 Standard Deviations (SD) below the mean for the patient's age. In a male neonate, a stretched penile length of less than 2.5 cm constitutes a micropenis. It typically results from decreased androgen action during fetal life and is most commonly a manifestation of primary or secondary testicular failure.

> [!warning] Diagram Alert
> Method of measuring stretched penile length highlighting the depression of the suprapubic fat pad against the pubic ramus

### Etiology

The failure of adequate penile growth stems from defective androgen production, impaired hypothalamic-pituitary signaling, or a lack of tissue responsiveness to androgens. 

*Mnemonic for Etiology of Micropenis: **PATH***
*   **P**ituitary/Hypothalamic failure (Central)
*   **A**ndrogen insensitivity (Receptor defect)
*   **T**esticular failure (Peripheral)
*   **H**ormonal synthesis defects (Enzymatic)

| Category | Specific Disorders / Etiologies | Key Clinical Associations |
| :--- | :--- | :--- |
| **Hypogonadotropic hypogonadism (Central / Secondary)** | [[Kallmann syndrome]], [[Prader-Willi syndrome]], Septo-optic dysplasia, Congenital hypopituitarism. | Neonatal hypoglycemia, prolonged jaundice, midline facial defects, [[anosmia]] (in Kallmann). |
| **Hypergonadotropic hypogonadism (Peripheral / Primary)** | [[Klinefelter syndrome]] (47, XXY), Gonadal dysgenesis. | Small firm testes, [[tall stature]], [[gynecomastia]]. |
| **Testosterone biosynthetic defects** | 5-alpha-reductase deficiency, 17-beta-hydroxysteroid dehydrogenase deficiency. | Variable degrees of undermasculinization or spontaneous virilization at puberty. |
| **Inefficient Androgen Action** | Partial [[androgen insensitivity syndrome]]. | [[Hypospadias]], varying degrees of genital ambiguity. |

### Clinical Evaluation and Measurement Technique

Accurate measurement of the penis is critical to avoid false diagnoses, especially in children with varying body habitus.

1.  **Preparation:** The penile length must be measured in a fully stretched state by gently grasping the glans penis between the thumb and forefinger.
2.  **Technique:** A firm ruler or caliper is pressed firmly against the pubic ramus to completely depress the suprapubic fat pad.
3.  **Measurement Points:** The distance is measured along the dorsum of the penis from the pubic bone to the tip of the glans penis. 
4.  **Exclusions:** The length of the foreskin must be strictly excluded from the measurement.

*Clinical Pitfalls:* 
Penile size is frequently underestimated in boys with obesity because the penis is buried or concealed within a prominent suprapubic pad of fat. It can also be underestimated in cases of hypospadias due to the ventral curvature of the penis caused by chordee.

### Diagnostic Investigations

The biochemical evaluation of a child with micropenis depends heavily on the age at presentation, mapping the natural physiological surges of sex hormones.

*   **Window for Basal Testing:** Estimation of [[gonadotropins]] ([[Luteinizing hormone]] and [[Follicle-stimulating hormone]]) and testosterone levels is most accurate during the "mini-puberty" of infancy (occurring between 3 weeks to 8 months of age) or during clinical puberty.
*   **Need for Dynamic Testing:** Between the ages of 1 to 10 years, basal gonadotropin and testosterone levels are physiologically very low. In this age group, stimulation testing (such as the hCG stimulation test or GnRH stimulation test) is required for accurate diagnostic interpretation.
*   **Interpreting Results:** Low gonadotropins and low testosterone levels strongly indicate hypogonadotropic hypogonadism. 
*   **Additional Workup:** If a central defect is suspected, combined pituitary stimulation tests and a [[Magnetic Resonance Imaging#Magnetic Resonance Imaging|Magnetic Resonance Imaging]] (MRI scan) of the brain focused on the Adrenal Gland and [[pituitary gland]] are indicated.

### Management Principles

*   **Testosterone Trial:** To establish testosterone responsiveness and induce penile growth, a short course of testosterone is administered. A standard regimen is testosterone enanthate 25 mg given via intramuscular injection monthly for three doses.
*   **Surgical Facilitation:** Increasing the phallus size via testosterone therapy can be a crucial preparatory step to facilitate the surgical repair of associated anomalies, such as chordee and urethral reconstruction.
*   **Gender Assignment:** Existing clinical data advocate strongly for a male sex of rearing in all genetic males presenting with isolated micropenis, as well as those with 5-alpha-reductase deficiency or 17-beta-hydroxysteroid dehydrogenase deficiency.
*   **Underlying Disease Treatment:** If micropenis is a component of broader panhypopituitarism, replacement of other deficient hormones (e.g., [[growth hormone]], [[hydrocortisone]], [[thyroxine]]) must be instituted to prevent life-threatening crises like severe [[Hypoglycemia in neonate|hypoglycemia]].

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
