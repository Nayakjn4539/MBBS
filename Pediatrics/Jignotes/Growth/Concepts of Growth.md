---
status: pending
tags: []
subject: Pediatrics
topic: Growth
up: 4
---

# Concepts of Growth

### Definitions of Growth and Development

Growth is a fundamental characteristic that distinguishes a child from an adult, representing the quantitative aspect of physical change. It denotes a net increase in the physical size or mass of tissues in a living being. This physical increase is attributed to two main cellular processes:
*   **Cellular hyperplasia**: Multiplication or increase in the number of cells (the primary driver of growth in the early embryonic period).
*   **Cellular hypertrophy**: Increase in the intracellular substance and expansion of cell size (occurs prominently in the latter half of pregnancy and early childhood).

Conversely, Development represents the qualitative aspect of change. It refers to the maturation of physiological functions, specifically the maturation and myelination of the [[central nervous system]], which allows the child to acquire various new skills for optimal functioning. While growth and development represent different facets of dynamics, they proceed concurrently and are highly interdependent.

---

### Periods of Growth

The life of a growing child is strictly categorized into specific stages based on age and developmental milestones.

#### Table: Chronological Stages of Human Growth
| Stage | Age / Duration |
| :--- | :--- |
| **Prenatal period** | |
| Zygote / Ovum | 0 to 14 days of gestation (0–2 weeks) |
| Embryo | 14 days (3 weeks) to 8 weeks of gestation |
| Fetus | 9 weeks to birth |
| **Perinatal period** | 22 weeks of gestation to 7 days after birth |
| **Postnatal period** | |
| Newborn / Neonate | First 4 weeks after birth (0–28 days). *Early neonate: 0-7 days; Late neonate: 8-28 days* |
| Infant | Birth to < 12 months *(Post-neonate: 29 days to < 1 year)* |
| Toddler | 1 year to 36 months (1–3 years) |
| Preschool child | 37 to 72 months (3–6 years) |
| School-age child | 73 months to 12 years (6–12 years) |
| **Adolescence** | 10 to 19 years |
| Early Adolescence | 10 to 13 years |
| Middle Adolescence | 14 to 16 years |
| Late Adolescence | 17 to 19 years |

> **Mnemonic for Postnatal Growth Phases:**
> **N**ever **I**gnore **T**oddlers **P**laying **S**chool **A**ctivities
> (**N**ewborn, **I**nfant, **T**oddler, **P**reschool, **S**chool age, **A**dolescence)

---

### Biological Laws of Growth

The human growth trajectory is not random; it adheres to a set of universally recognized biological principles:

1.  **Continuous and Orderly Process:** Growth and development are continuous from conception until maturity. The sequence of milestone achievement remains the same across all children, even if the exact timing varies.
2.  **Variable Growth Velocity:** Growth is not linear. There are specific periods where the rate of growth is steady, accelerates, or decelerates:
    *   **Fetal phase:** Fastest growth occurs in the first half of gestation, slowing down just before birth.
    *   **Infancy:** High growth velocity, especially in the first few months postnatally.
    *   **Mid-childhood:** Slower, steady growth.
    *   **Puberty:** Second phase of massive acceleration (pubertal growth spurt) before eventually ceasing.
3.  **Unique Individual Patterns:** While the sequence is universal, the exact rate and pattern of growth for every individual is unique, heavily influenced by their genetic makeup.
4.  **Directional Progression:**
    *   *Cephalocaudal progression:* Growth and motor control occur from head to toe. For example, during fetal life, the head grows before the neck. Postnatally, a baby gains head control before trunk control (sitting) or leg control (standing).
    *   *Distal to proximal progression (for physical size):* Distal parts like hands increase in size before the upper arms.
5.  **Replacement of Mass Activity:** Initial disorganized, mass motor activity is gradually replaced by specific, purposeful actions as the nervous system matures.

---

### Differential Tissue Growth (Scammon Growth Curve)

Different tissues and organ systems in the human body grow at distinctly different rates, famously represented by the Scammon growth curves.

> [!warning] Diagram Alert
> Graph depicting the Scammon growth curves showing the four distinct trajectories (Brain/Neural, Somatic/General, Lymphoid, and Gonadal/Genital growth) plotted against age in years from birth to 20 years.

*   **Brain growth (Neural Growth):**
    *   *Pattern:* Rapid and early. The brain enlarges exponentially during the latter months of fetal life and the early postnatal months.
    *   *Milestones:* At birth, the head size is about 65–70% of the adult head size. It reaches 90% of the adult head size by 2 to 6 years of age. Therefore, the first two years of life form a highly critical phase for neurodevelopment.
*   **Somatic growth (General Growth):**
    *   *Pattern:* Follows an "S-shaped" or sigmoidal curve. 
    *   *Milestones:* It has two periods of rapid acceleration—during infancy and during adolescence. General growth is completed by approximately 18 years of age.
*   **Lymphoid growth:**
    *   *Pattern:* Surpasses adult size during childhood before shrinking.
    *   *Milestones:* Lymphoid tissue (like tonsils) grows rapidly and reaches its maximum mass (up to 200% of adult size) between the ages of 6 and 8 years to early adolescence. After puberty, it recedes back to 100% adult size.
*   **Gonadal growth (Genital Growth):**
    *   *Pattern:* Very slow during early childhood, followed by an extreme exponential spike.
    *   *Milestones:* Remains latent until the onset of the pubertal growth spurt. Under the influence of sex hormones, it accelerates massively, achieving 90% completion by 13–15 years of age.
*   **Skeletal growth:**
    *   *Pattern:* Continuous throughout childhood and adolescence, tracking closely with somatic and sexual maturation.
    *   *Milestones:* Matures completely when the epiphyseal plates (growth plates) fuse to the diaphysis (shaft) of long bones. This fusion occurs around 18 years of age in girls and 20–22 years of age in boys.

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
