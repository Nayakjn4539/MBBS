---
status: pending
tags: []
subject: Pediatrics
topic: Growth
up: 11
---

# Growth in Children above 5 years

### General Growth Patterns

In children above 5 years of age, growth is characterized by a steady period of prepubertal growth followed by a marked acceleration during adolescence. The growth of different organ systems follows distinct trajectories:
*   **Somatic growth**: Experiences two periods of rapid acceleration—infancy and adolescence. It is usually complete by 18 years of age.
*   **Neural growth**: Reaches 90% of adult size by 3–6 years of age.
*   **Lymphoid growth**: Reaches its maximum peak during 6–8 years of age, often exceeding 100% of adult size before regressing.
*   **Genital growth**: Remains relatively dormant during early childhood and undergoes rapid maturation during puberty, reaching 90% completion by 13–15 years of age.

> [!warning] Diagram Alert
> Scammon's curves showing the differential growth patterns of somatic, neural, lymphoid, and genital tissues over time

---

### Velocity of Growth

A single measurement of height or weight provides a static assessment, whereas serial measurements determine the **growth velocity**, which is a highly reliable indicator of health.

#### Height Velocity
*   **Prepubertal Phase (4–9 years)**: A normal child gains about **6 cm/year** until 12 years of age (or the onset of puberty). The normal prepubertal height velocity ranges between **4–6 cm/year**.
*   **Pubertal Phase**: There is a marked acceleration in growth known as the **pubertal growth spurt**. The peak height velocity ranges from **8–12 cm/year**. 
    *   In girls, the height spurt occurs during *early puberty*.
    *   In boys, the height spurt occurs during *mid-to-late puberty*.

#### Weight Velocity
*   Between the ages of 3 and 7 years, a child gains approximately **2 kg/year**.
*   From 7 years until the onset of the pubertal growth spurt, the weight gain is approximately **3 kg/year**.

---

### Assessment of Growth

For children above 5 years of age, the most critical parameters for defining normal and abnormal growth and nutritional status are **height for age** and **Body Mass Index** (BMI) for age. 

#### Measurement Techniques
*   **Height**: Measured in a standing position using a **stadiometer** or a vertical measuring wall/rod. The child should stand barefoot with heels, buttocks, shoulders, and the back of the head touching the vertical board.
*   **Arm Span**: Measured from the tips of the middle fingers of outstretched arms. By 11 years of age, arm span equals height. After 11 years, arm span is slightly greater than height (usually by <1-2 cm).

#### Genetic Potential: Mid-Parental Height (MPH)
A child's final adult height is heavily influenced by genetics. The **mid-parental height** provides an estimate of the child's genetic height potential:
*   **Boys**: `(Mother's height in cm + Father's height in cm) / 2 + 6.5 cm`
*   **Girls**: `(Mother's height in cm + Father's height in cm) / 2 - 6.5 cm`

---

### Growth Charts and BMI Interpretation

Growth references are plotted on **growth charts** to compare a child's parameters against population norms. In India, the **Indian Academy of Pediatrics** (IAP) has provided updated growth reference charts (2015) for children aged 5 to 18 years.

#### Body Mass Index (BMI)
BMI (`Weight in kg / Height in m²`) is heavily dependent on age and gender in children. 
*   **Thinness**: BMI < 3rd centile (or < -1.88 SDS).
*   **Overweight**: BMI > 23rd adult equivalent centile (approx. 71st centile for boys, 75th centile for girls).
*   **[[Obesity]]**: BMI > 27th adult equivalent centile (approx. 90th centile for boys, 95th centile for girls).

*(Note: The 23rd and 27th adult equivalent centiles correspond to adult BMI cut-offs of 23 kg/m² and 27 kg/m² respectively).*

---

### Puberty and Sexual Development

**Puberty** marks the transition from childhood to sexual maturity, regulated by the **hypothalamic-pituitary-gonadal axis**. It is assessed clinically using the **Tanner's Sexual Maturity Rating** (SMR). SMR staging should be monitored in children above 7–8 years of age.

#### Puberty in Girls
*   **Normal Onset**: 8–13 years (average 11 years).
*   **First Sign**: **[[Thelarche]]** (breast bud development).
*   **Progression**: Followed by **[[pubarche]]** (appearance of pubic hair) within 6-12 months.
*   **[[Menarche]]**: Usually occurs about 2 to 2.5 years after thelarche (average age 12.6 years). 
*   *Growth Note*: Peak growth velocity occurs *before* menarche. Growth progressively declines after menarche, ceasing typically 18 months later due to epiphyseal fusion.

#### Puberty in Boys
*   **Normal Onset**: 9–14 years (average 12 years).
*   **First Sign**: **Testicular enlargement**. Puberty officially begins when testicular volume reaches **4 mL** (or length 2.5 cm), assessed using an **orchidometer**.
*   **Progression**: Followed by the appearance of pubic hair, penile enlargement, and deepening of the voice.
*   *Growth Note*: The adolescent growth spurt occurs later in the sequence of male puberty compared to females.

---

### Schedule for Growth Monitoring

Routine growth monitoring allows for the early identification of deviations, such as **[[short stature]]**, obesity, or delayed puberty.

| Age Group | Frequency | Parameters to Monitor |
| :--- | :--- | :--- |
| **6–8 years** | 6-monthly | Height, Weight (Calculate BMI yearly) |
| **9–18 years** | Yearly | Height, Weight, BMI, and SMR staging |

***Mnemonic***: 
To remember the key components of a >5 years growth assessment, think **H**ow **W**ell **B**oys and girls **P**rogress:
*   **H**eight (and Height Velocity)
*   **W**eight 
*   **B**MI (for Obesity/Thinness)
*   **P**uberty (SMR staging)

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
