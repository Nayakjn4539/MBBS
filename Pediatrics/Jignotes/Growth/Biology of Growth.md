---
status: pending
tags: []
subject: Pediatrics
topic: Growth
up: 5
---

# Biology of Growth

#### **Laws of Growth**
Growth and development follow certain fundamental principles or laws, which ensure that the process is organized and predictable.
*   **Continuous and Orderly Process**: Growth is a continuous phenomenon from conception to maturity, but the rate of growth is not uniform. There are specific periods in a child’s life when the growth rate is steady, accelerates, or decelerates.
    *   **Prenatal period**: The fetus grows rapidly, especially in the first half of gestation.
    *   **Infancy**: Growth velocity is extremely high in the early postnatal period, particularly in the first few months.
    *   **Mid-childhood**: Growth is characterized by a slower but steady rate.
    *   **Adolescence**: A second phase of accelerated growth occurs, known as the pubertal growth spurt.
    *   **Post-adolescence**: Growth decelerates for some time and then ceases altogether once maturity is reached.
*   **Unique Pattern**: The growth pattern of every individual is unique and dictated by genetic potential and environmental influences.
*   **Directional Growth**: 
    *   **Cephalocaudal (Head to Toe)**: During fetal life, the growth of the head occurs before that of the neck, and the arms grow before the legs. In postnatal life, the growth of the head slows down, but the limbs continue to grow rapidly.
    *   **Distal to Proximal**: Distal body parts, such as the hands, increase in size before the proximal parts like the upper arms.
*   **Differential Tissue Growth**: Different tissues and organs of the body grow at different rates and peak at different times.

#### **Rates of Growth of Different Tissues**
The growth of various body systems does not follow a single trajectory. They are categorized into distinct patterns:

*   **Brain Growth (Neural Growth)**:
    *   The brain enlarges rapidly during the latter months of fetal life and the early months of postnatal life. 
    *   At birth, the head size is about 65–70% of the expected adult head size. 
    *   It reaches 90% of the adult head size by two years of age. 
    *   Overall neural growth is considered 90% complete by 3–6 years of age. 
    *   *Clinical Implication*: The fetal period and the first two years of life are a critical phase for brain development; subsequent periods are vital for acquiring neuromotor functions and cognitive abilities.
*   **Somatic Growth (General Growth)**:
    *   Represents the overall growth of the body (muscles, bones, respiratory, and digestive systems).
    *   Has two periods of rapid growth: infancy and adolescence. 
    *   It is generally complete by 18 years of age.
*   **Lymphoid Growth**:
    *   Lymphoid tissues (e.g., tonsils, adenoids, lymph nodes) grow very rapidly in early childhood.
    *   Their growth reaches a maximum during 6–8 years of age, often overshooting 100% of adult size, before gradually involuting and regressing during puberty.
*   **Genital Growth (Gonadal Growth)**:
    *   Growth of reproductive organs remains slow and negligible during early childhood.
    *   Experiences a rapid spurt during puberty under the influence of sex hormones.
    *   Genital growth is about 90% complete by 13–15 years of age.

> [!warning] Diagram Alert
> Scammon's growth curves showing the parabolic, distinct growth patterns of neural, somatic, lymphoid, and gonadal tissues over age from birth to 20 years

#### **Skeletal Growth and Maturation**
*   **Skeletal Growth** is a continuous process occurring throughout childhood and adolescence. It remains steady until the pubertal growth spurt, when it undergoes significant acceleration followed by a considerable slowdown.
*   **Skeletal Maturation**: The skeleton is considered mature once the epiphysis (growth plates at the ends of long bones) fuse to the diaphysis (the shaft of the bone). 
    *   This fusion typically occurs by about 18 years in girls and 20–22 years in boys.
    *   The degree of skeletal maturation closely correlates with the degree of sexual maturation.
    *   Conditions like obesity or overweight are associated with an advancement in skeletal maturation.

**Assessment of Bone Age**
*   Bone age estimation is a clinical tool used postnatally to assess skeletal maturity and differentiate various causes of short stature.
*   It is based on:
    1.  The number, shape, and size of **epiphyseal centers**.
    2.  The size, shape, and density of the ends of long bones.
*   **Radiographic Evaluation**: It is typically assessed via a radiograph of the left hand and wrist (for children 1-13 years). Other centers include the shoulder (3-12 months) and elbow/hip (12-14 years).
*   **Reference Standards**: Standard bone age atlases, such as those by **Greulich and Pyle** or **Tanner and Whitehouse**, or automated software like BoneXpert, are used for comparison. 

| Finding | Relationship | Common Causes |
| :--- | :--- | :--- |
| **Delayed Bone Age** | Chronological Age > Bone Age | Constitutional delay, Constitutional short stature, Rickets, Hypothyroidism, Malnutrition |
| **Advanced Bone Age** | Chronological Age < Bone Age | Obesity, [[Precocious puberty]], [[Congenital adrenal hyperplasia]], Hyperthyroidism |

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
